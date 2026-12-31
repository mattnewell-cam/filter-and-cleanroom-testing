// Wind-driven infiltration into a positively pressurised room or house, from
// NOAA ISD-lite hourly airport wind and temperature. See README.md for the model
// and the sources of every parameter.
//
//	go run . [-years 2019-2023]
//
// Outputs go to out/.
package main

import (
	"bufio"
	"compress/gzip"
	"flag"
	"fmt"
	"math"
	"os"
	"path/filepath"
	"runtime"
	"sort"
	"strconv"
	"strings"
	"sync"
)

// ---------------------------------------------------------------- parameters

// Shelter class: mean wall Cp at 0,45,90,135,180 deg, ceiling/attic Cp, rms Cp'
// at 0,45,90,135,180 deg (all referenced to the mean dynamic pressure of the
// undisturbed wind at building height), and the terrain used to bring the
// airport wind to building height.
type Shelter struct {
	Name     string
	CpWall   [5]float64
	CpRoof   float64
	RmsWall  [5]float64
	RmsRoof  float64
	A, Delta float64 // terrain exponent and boundary-layer thickness (ASHRAE)
}

var shelters = map[string]Shelter{}

const (
	rho      = 1.2   // kg/m3
	g        = 9.81  // m/s2
	aMet     = 0.14  // airport terrain exponent (ASHRAE)
	deltaMet = 270.0 // m
	hMet     = 10.0  // anemometer height, m
)

type Scenario struct {
	Name    string
	Shelter string
	Mode    string  // "room" or "house"
	Phi     float64 // room: fraction of room leakage that is exterior
	RH      float64 // room: house-air concentration / outdoor
	N       float64 // flow exponent
	H       float64 // building height for wind, m
	Hs      float64 // room: half vertical spacing of exterior leaks, m
	ZRel    float64 // room: room mid-height minus house neutral plane, m
	Stack   bool
	RmsMul  float64 // multiplier on rms Cp'
}

var pms = []float64{1, 2, 3, 4, 5, 7, 10, 15, 20, 25, 30, 40, 50, 75, 100}

// ---------------------------------------------------------------- data

type Station struct {
	Rank           int
	ICAO, ID, Name string
	Pop            float64
	// histogram over (speed bin, dir bin, dT bin)
	hist  map[[3]int]float64
	hours float64
	meanU float64
}

const (
	dU   = 0.5
	nDir = 36
	dT   = 5
	tOff = 10 // dT bin offset: bin = floor(dT/dT)+tOff
)

func indoorT(tout float64) float64 {
	switch {
	case tout < 21:
		return 21
	case tout > 24:
		return 24
	}
	return tout
}

func loadStations(dir string, years []int) []*Station {
	pop := map[string]float64{}
	f, _ := os.Open(filepath.Join(dir, "pops.tsv"))
	sc := bufio.NewScanner(f)
	for sc.Scan() {
		p := strings.Split(sc.Text(), "\t")
		v, _ := strconv.ParseFloat(p[1], 64)
		pop[p[0]] = v
	}
	f.Close()

	var out []*Station
	f, err := os.Open(filepath.Join(dir, "stations.tsv"))
	if err != nil {
		panic(err)
	}
	sc = bufio.NewScanner(f)
	for sc.Scan() {
		p := strings.Split(sc.Text(), "\t")
		r, _ := strconv.Atoi(p[0])
		s := &Station{Rank: r, ICAO: p[1], ID: p[2], Name: p[3], Pop: pop[p[1]], hist: map[[3]int]float64{}}
		var sumU float64
		for _, y := range years {
			fn := filepath.Join(dir, "isd", fmt.Sprintf("%s-%d.gz", s.ID, y))
			gf, err := os.Open(fn)
			if err != nil {
				fmt.Fprintln(os.Stderr, "missing", fn)
				continue
			}
			gz, _ := gzip.NewReader(gf)
			ls := bufio.NewScanner(gz)
			for ls.Scan() {
				fl := strings.Fields(ls.Text())
				if len(fl) < 9 {
					continue
				}
				t, _ := strconv.Atoi(fl[4])
				if monthSet != nil {
					mo, _ := strconv.Atoi(fl[1])
					if !monthSet[mo] {
						continue
					}
				}
				wd, _ := strconv.Atoi(fl[7])
				ws, _ := strconv.Atoi(fl[8])
				if ws == -9999 || t == -9999 {
					continue
				}
				u := float64(ws) / 10
				tout := float64(t) / 10
				dtv := indoorT(tout) - tout
				ub := int(u/dU + 0.5)
				db := -1
				if wd != -9999 && wd != 999 && !(wd == 0 && ws == 0) {
					db = int(math.Round(float64(wd)/10)) % nDir
				}
				tb := int(math.Floor(dtv/dT)) + tOff
				s.hist[[3]int{ub, db, tb}]++
				s.hours++
				sumU += u
			}
			gz.Close()
			gf.Close()
		}
		s.meanU = sumU / s.hours
		out = append(out, s)
	}
	return out
}

// ---------------------------------------------------------------- physics

func fpow(x, n float64) float64 { // signed power law flow
	if x >= 0 {
		return math.Pow(x, n)
	}
	return -math.Pow(-x, n)
}

// periodic linear interpolation of a 0..180 symmetric table at angle th (deg)
func interp5(tab [5]float64, th float64) float64 {
	th = math.Mod(math.Abs(th), 360)
	if th > 180 {
		th = 360 - th
	}
	i := int(th / 45)
	if i >= 4 {
		return tab[4]
	}
	fr := (th - float64(i)*45) / 45
	return tab[i]*(1-fr) + tab[i+1]*fr
}

// wind speed at height h from 10 m airport wind
func siteFactor(sh Shelter, h float64) float64 {
	return math.Pow(deltaMet/hMet, aMet) * math.Pow(h/sh.Delta, sh.A)
}

// House leaks: 4 walls x (low, high) + ceiling + floor.
type leak struct {
	frac float64
	wall int     // 0..3 facade index, -1 ceiling, -2 floor
	z    float64 // height of leak, m
}

func houseLeaks(H float64) []leak {
	// walls 60%, ceiling 25%, floor 15% of total leakage
	var L []leak
	for w := 0; w < 4; w++ {
		L = append(L, leak{0.15 / 2, w, 0.25 * H}, leak{0.15 / 2, w, 0.75 * H})
	}
	L = append(L, leak{0.25, -1, H}, leak{0.15, -2, 0})
	return L
}

// mean and rms (Pa) of the outdoor pressure at a house leak, relative to the
// outdoor static pressure at the same height. wdir: wind direction minus
// facade-0 azimuth (deg, direction the wind comes FROM).
func leakPressure(sh Shelter, lk leak, wdir, q float64) (mu, sd float64) {
	switch lk.wall {
	case -1:
		return sh.CpRoof * q, sh.RmsRoof * q
	case -2:
		return 0, 0 // floor/crawlspace: no direct wind loading
	}
	th := wdir - float64(lk.wall)*90
	return interp5(sh.CpWall, th) * q, interp5(sh.RmsWall, th) * q
}

// solve house pressure (relative to outdoor static at z=0) given total supply
// fraction qs (0 for unpressurised; in units of Ctot*Pm^n) and stack gradient s
// (Pa/m, indoor-minus-outdoor rises with height).
func solveHouse(L []leak, mu []float64, s, n, qs float64) float64 {
	bal := func(ph float64) float64 {
		var sum float64
		for i, lk := range L {
			sum += lk.frac * fpow(ph+s*lk.z-mu[i], n)
		}
		return sum - qs
	}
	lo, hi := -400.0, 400.0
	for it := 0; it < 42; it++ {
		m := 0.5 * (lo + hi)
		if bal(m) > 0 {
			hi = m
		} else {
			lo = m
		}
	}
	return 0.5 * (lo + hi)
}

// linearised weights of each leak in setting house pressure
func houseWeights(L []leak, mu []float64, ph, s, n float64) []float64 {
	w := make([]float64, len(L))
	var tot float64
	for i, lk := range L {
		d := math.Abs(ph+s*lk.z-mu[i]) + 0.05
		w[i] = lk.frac * n * math.Pow(d, n-1)
		tot += w[i]
	}
	for i := range w {
		w[i] /= tot
	}
	return w
}

// ---------------------------------------------------------------- room table
// Room balance, all pressures divided by Pm:
//   1 = phi/2 [f(d-x-y) + f(d-x+y)] + (1-phi) f(d)
// x = (facade - house)/Pm, y = s*hs/Pm, d = (room - house)/Pm.
// Inflow/Qs = phi/2 [m(x+y-d) + m(x-y-d)] + rh (1-phi) m(-d), m(v)=max(v,0)^n

type roomTable struct {
	x0, dx float64
	nx     int
	dy     float64
	ny     int
	v      []float64
	xlo    []float64 // per y row: inflow is zero for xlo < x < xhi
	xhi    []float64
	fn     *fanNorm // nil: constant supply flow
}

func roomInflow(x, y, phi, rh, n float64) float64 {
	bal := func(d float64) float64 {
		return phi/2*(fpow(d-x-y, n)+fpow(d-x+y, n)) + (1-phi)*fpow(d, n) - 1
	}
	lo, hi := -2000.0, 2000.0
	for it := 0; it < 70; it++ {
		m := 0.5 * (lo + hi)
		if bal(m) > 0 {
			hi = m
		} else {
			lo = m
		}
	}
	d := 0.5 * (lo + hi)
	mp := func(v float64) float64 {
		if v > 0 {
			return math.Pow(v, n)
		}
		return 0
	}
	return phi/2*(mp(x+y-d)+mp(x-y-d)) + rh*(1-phi)*mp(-d)
}

func newRoomTable(phi, rh, n float64) *roomTable {
	t := &roomTable{x0: -math.Asinh(1000), dx: 0.002, dy: 0.05, ny: 61}
	t.nx = int(-2*t.x0/t.dx) + 1
	t.v = make([]float64, t.nx*t.ny)
	for j := 0; j < t.ny; j++ {
		y := float64(j) * t.dy
		for i := 0; i < t.nx; i++ {
			t.v[j*t.nx+i] = roomInflow(math.Sinh(t.x0+float64(i)*t.dx), y, phi, rh, n)
		}
	}
	// safe band per row, shrunk by one cell for interpolation and by the next row
	t.xlo = make([]float64, t.ny)
	t.xhi = make([]float64, t.ny)
	i0 := int(-t.x0 / t.dx)
	for j := 0; j < t.ny; j++ {
		lo, hi := i0, i0
		for lo > 0 && t.v[j*t.nx+lo-1] == 0 {
			lo--
		}
		for hi < t.nx-1 && t.v[j*t.nx+hi+1] == 0 {
			hi++
		}
		t.xlo[j] = math.Sinh(t.x0 + float64(lo+1)*t.dx)
		t.xhi[j] = math.Sinh(t.x0 + float64(hi-1)*t.dx)
	}
	for j := 0; j < t.ny-1; j++ {
		t.xlo[j] = math.Max(t.xlo[j], t.xlo[j+1])
		t.xhi[j] = math.Min(t.xhi[j], t.xhi[j+1])
	}
	return t
}

// true if inflow is zero for every x in [a,b] at this y
func (t *roomTable) safe(a, b, y float64) bool {
	j := int(math.Abs(y) / t.dy)
	if j >= t.ny-1 {
		return false
	}
	return a > t.xlo[j] && b < t.xhi[j]
}

func (t *roomTable) at(x, y float64, phi, rh, n float64) float64 {
	fx := (math.Asinh(x) - t.x0) / t.dx
	fy := math.Abs(y) / t.dy
	if fx < 0 || fx >= float64(t.nx-1) || fy >= float64(t.ny-1) {
		if t.fn != nil {
			return roomInflowFan(x, math.Abs(y), phi, rh, n, t.fn)
		}
		return roomInflow(x, math.Abs(y), phi, rh, n)
	}
	i, j := int(fx), int(fy)
	a, b := fx-float64(i), fy-float64(j)
	v00 := t.v[j*t.nx+i]
	v10 := t.v[j*t.nx+i+1]
	v01 := t.v[(j+1)*t.nx+i]
	v11 := t.v[(j+1)*t.nx+i+1]
	return (v00*(1-a)+v10*a)*(1-b) + (v01*(1-a)+v11*a)*b
}

// Gaussian quadrature nodes on [-6,6]
var gz, gw []float64

func init() {
	const k = 97
	var tot float64
	for i := 0; i < k; i++ {
		z := -6 + 12*float64(i)/float64(k-1)
		w := math.Exp(-z * z / 2)
		gz = append(gz, z)
		gw = append(gw, w)
		tot += w
	}
	for i := range gw {
		gw[i] /= tot
	}
}

// table of H(m) = E[max(m+Z,0)^n] on m in [-7, 60]
var hTab []float64
var hN float64

const hM0, hDM = -7.0, 0.005

func buildH(n float64) {
	hN = n
	k := int((60-hM0)/hDM) + 1
	hTab = make([]float64, k)
	const nq = 801
	for i := 0; i < k; i++ {
		m := hM0 + float64(i)*hDM
		var e, tot float64
		for j := 0; j < nq; j++ {
			z := -8 + 16*float64(j)/float64(nq-1)
			w := math.Exp(-z * z / 2)
			tot += w
			if m+z > 0 {
				e += w * math.Pow(m+z, n)
			}
		}
		hTab[i] = e / tot
	}
}

// E[max(mu + sd Z, 0)^n] = sd^n H(mu/sd)
func expPos(mu, sd, n float64) float64 {
	if sd > 1e-9 && n == hN {
		m := mu / sd
		if m <= hM0 {
			return 0
		}
		f := (m - hM0) / hDM
		i := int(f)
		if i < len(hTab)-1 {
			a := f - float64(i)
			return math.Pow(sd, n) * (hTab[i]*(1-a) + hTab[i+1]*a)
		}
	}
	return expPosQ(mu, sd, n)
}

func expPosQ(mu, sd, n float64) float64 {
	if sd < 1e-9 {
		if mu > 0 {
			return math.Pow(mu, n)
		}
		return 0
	}
	if mu+6*sd <= 0 {
		return 0
	}
	var e float64
	for i, z := range gz {
		v := mu + sd*z
		if v > 0 {
			e += gw[i] * math.Pow(v, n)
		}
	}
	return e
}

// ---------------------------------------------------------------- evaluation

type binRec struct {
	u, w, dtv float64
	dir       int
}

func bins(s *Station, collapseDir bool) []binRec {
	var b []binRec
	if collapseDir {
		// orientation-averaged house results do not depend on wind direction
		m := map[[2]int]float64{}
		for k, c := range s.hist {
			m[[2]int{k[0], k[2]}] += c
		}
		for k, c := range m {
			b = append(b, binRec{float64(k[0]) * dU, c / s.hours, (float64(k[1]-tOff) + 0.5) * dT, 0})
		}
		return b
	}
	for k, c := range s.hist {
		b = append(b, binRec{float64(k[0]) * dU, c / s.hours, (float64(k[2]-tOff) + 0.5) * dT, k[1]})
	}
	return b
}

// windDirs returns (direction deg, weight) pairs for a bin: variable/calm
// directions spread over all sectors.
func windDirs(d int) ([]float64, []float64) {
	if d >= 0 {
		return []float64{float64(d) * 10}, []float64{1}
	}
	var a, w []float64
	for i := 0; i < 8; i++ {
		a = append(a, float64(i)*45)
		w = append(w, 1.0/8)
	}
	return a, w
}

// inflow fraction (time-averaged inflow / supply) for each Pm, for facade
// azimuths 0,45,...,315 (room mode) or house rotations 0..315 (house mode).
func evaluate(s *Station, sc Scenario, rt *roomTable) [][]float64 {
	sh := shelters[sc.Shelter]
	fac := siteFactor(sh, sc.H)
	L := houseLeaks(sc.H)
	nOr, dAz := 8, 45.0
	if sc.Mode == "house" {
		nOr, dAz = 4, 22.5 // square house repeats every 90 deg
	}
	res := make([][]float64, nOr)
	for o := range res {
		res[o] = make([]float64, len(pms))
	}
	mu := make([]float64, len(L))
	sd := make([]float64, len(L))
	cache := map[[3]int][2]float64{}
	for _, b := range bins(s, sc.Mode == "house") {
		uh := b.u * fac
		q := 0.5 * rho * uh * uh
		sgrad := 0.0
		if sc.Stack {
			ti := 294.0
			sgrad = rho * g * b.dtv / ti
		}
		dirs, dw := windDirs(b.dir)
		for di, wd := range dirs {
			for o := 0; o < nOr; o++ {
				az := float64(o) * dAz // azimuth of facade 0 (direction it faces)
				rel := wd - az
				for i, lk := range L {
					m, sdev := leakPressure(sh, lk, rel, q)
					mu[i], sd[i] = m, sdev*sc.RmsMul
				}
				wgt := b.w * dw[di]
				if sc.Mode == "room" {
					// room on facade 0. House pressure and the sd of
					// (facade0 - house) from secant slopes over +-2 sd (checked
					// against Monte Carlo in check.go), cached per condition.
					relI := int(math.Round(math.Mod(math.Mod(rel, 360)+360, 360)/5)) % 72
					key := [3]int{int(math.Round(b.u / dU)), int(math.Floor(b.dtv / dT)), relI}
					hc, ok := cache[key]
					if !ok {
						hc[0], hc[1] = secantSigma(L, mu, sd, sgrad, sc.N, 2)
						cache[key] = hc
					}
					ph, sdD := hc[0], hc[1]
					// house interior at the room's height, relative to outdoor:
					// ph + s*z. Room mid-height = house mid-height + ZRel.
					muD := mu[0] - (ph + sgrad*(0.5*sc.H+sc.ZRel))
					for p, pm := range pms {
						y := sgrad * sc.Hs / pm
						if rt.safe((muD-6*sdD)/pm, (muD+6*sdD)/pm, y) {
							continue
						}
						var e float64
						for k, z := range gz {
							e += gw[k] * rt.at((muD+sdD*z)/pm, y, sc.Phi, sc.RH, sc.N)
						}
						res[o][p] += wgt * e
					}
				} else {
					for p, pm := range pms {
						qs := math.Pow(pm, sc.N)
						ph := solveHouse(L, mu, sgrad, sc.N, qs)
						w := houseWeights(L, mu, ph, sgrad, sc.N)
						var inf float64
						for i, lk := range L {
							// fluctuation of leak i relative to house: own facade minus weighted house
							var v2 float64
							for j := range L {
								same := (L[j].wall == lk.wall && lk.wall >= 0) || i == j
								if same {
									continue
								}
								v2 += math.Pow(w[j]*sd[j], 2)
							}
							wself := 0.0
							for j := range L {
								if (L[j].wall == lk.wall && lk.wall >= 0) || i == j {
									wself += w[j]
								}
							}
							v2 += math.Pow((1-wself)*sd[i], 2)
							dmean := mu[i] - (ph + sgrad*lk.z)
							inf += lk.frac * expPos(dmean, math.Sqrt(v2), sc.N)
						}
						res[o][p] += wgt * inf / qs
					}
				}
			}
		}
	}
	return res
}

// Pm (Pa) at which inflow fraction falls to target, log-log interpolation.
func pmFor(fr []float64, target float64) float64 {
	for i := range pms {
		if fr[i] <= target {
			if i == 0 {
				return pms[0]
			}
			x0, x1 := math.Log(pms[i-1]), math.Log(pms[i])
			y0, y1 := math.Log(fr[i-1]+1e-30), math.Log(fr[i]+1e-30)
			t := (math.Log(target) - y0) / (y1 - y0)
			return math.Exp(x0 + t*(x1-x0))
		}
	}
	return math.Inf(1)
}

func wpct(vals, wts []float64, p float64) float64 {
	idx := make([]int, len(vals))
	for i := range idx {
		idx[i] = i
	}
	sort.Slice(idx, func(a, b int) bool { return vals[idx[a]] < vals[idx[b]] })
	var tot float64
	for _, w := range wts {
		tot += w
	}
	var c float64
	for _, i := range idx {
		c += wts[i]
		if c >= p*tot {
			return vals[i]
		}
	}
	return vals[idx[len(idx)-1]]
}

func main() {
	yrs := flag.String("years", "2019-2023", "year range")
	only := flag.String("only", "", "comma list of scenario names to run")
	check := flag.Bool("check", false, "run the Monte Carlo check and exit")
	months := flag.String("months", "", "comma list of months to keep, e.g. 3,4,5")
	outDir := flag.String("out", "out", "output directory")
	export := flag.String("export", "", "write the calculator's JSON table to this path and exit")
	flag.Parse()
	var y0, y1 int
	fmt.Sscanf(*yrs, "%d-%d", &y0, &y1)
	var years []int
	for y := y0; y <= y1; y++ {
		years = append(years, y)
	}
	loadParams("params.tsv")
	buildH(0.65)
	if *check {
		mcCheck()
		return
	}
	if *export != "" {
		regions := map[string]string{}
		b, _ := os.ReadFile("data/regions.tsv")
		for _, l := range strings.Split(strings.ReplaceAll(string(b), "\r", ""), "\n") {
			if p := strings.Split(l, "\t"); len(p) == 2 {
				regions[p[0]] = p[1]
			}
		}
		runExport(years, regions, *export)
		return
	}
	if *months != "" {
		monthSet = map[int]bool{}
		for _, m := range strings.Split(*months, ",") {
			v, _ := strconv.Atoi(m)
			monthSet[v] = true
		}
	}
	st := loadStations("data", years)
	os.MkdirAll(*outDir, 0o755)

	// station summary
	sf, _ := os.Create(filepath.Join(*outDir, "stations.csv"))
	fmt.Fprintln(sf, "rank,icao,name,pop,hours,mean_u10")
	for _, s := range st {
		fmt.Fprintf(sf, "%d,%s,%s,%.0f,%.0f,%.2f\n", s.Rank, s.ICAO, s.Name, s.Pop, s.hours, s.meanU)
	}
	sf.Close()

	want := map[string]bool{}
	for _, n := range strings.Split(*only, ",") {
		if n != "" {
			want[n] = true
		}
	}
	summ, _ := os.Create(filepath.Join(*outDir, "summary.csv"))
	fmt.Fprintln(summ, "scenario,metric,p10,p50,p90,max_station")
	tables := map[[3]float64]*roomTable{}
	for _, sc := range scenarios {
		if len(want) > 0 && !want[sc.Name] {
			continue
		}
		var rt *roomTable
		if sc.Mode == "room" {
			key := [3]float64{sc.Phi, sc.RH, sc.N}
			if tables[key] == nil {
				tables[key] = newRoomTable(sc.Phi, sc.RH, sc.N)
			}
			rt = tables[key]
		}
		of, _ := os.Create(filepath.Join(*outDir, sc.Name+".csv"))
		hdr := "icao,name,pop,orient"
		for _, pm := range pms {
			hdr += fmt.Sprintf(",PF_%gPa", pm)
		}
		fmt.Fprintln(of, hdr+",Pm_for_PF100,Pm_for_PF1000")
		var avg1000, worst1000, avg100, pops []float64
		var maxName string
		var maxV float64
		// population-weighted mean inflow fraction across stations (orientation avg)
		pwFr := make([]float64, len(pms))
		var popTot float64
		all := make([][][]float64, len(st))
		var wg sync.WaitGroup
		sem := make(chan struct{}, runtime.NumCPU())
		for i := range st {
			wg.Add(1)
			go func(i int) {
				defer wg.Done()
				sem <- struct{}{}
				all[i] = evaluate(st[i], sc, rt)
				<-sem
			}(i)
		}
		wg.Wait()
		for si, s := range st {
			res := all[si]
			avg := make([]float64, len(pms))
			for o := range res {
				for p := range pms {
					avg[p] += res[o][p] / float64(len(res))
				}
			}
			worst := 0.0
			for o := range res {
				az := o * 45
				if sc.Mode == "house" {
					az = int(float64(o) * 22.5)
				}
				line := fmt.Sprintf("%s,%s,%.0f,%d", s.ICAO, s.Name, s.Pop, az)
				for p := range pms {
					line += fmt.Sprintf(",%.4g", 1/res[o][p])
				}
				v := pmFor(res[o], 1e-3)
				if v > worst {
					worst = v
				}
				fmt.Fprintf(of, "%s,%.3g,%.3g\n", line, pmFor(res[o], 1e-2), v)
			}
			line := fmt.Sprintf("%s,%s,%.0f,avg", s.ICAO, s.Name, s.Pop)
			for p := range pms {
				line += fmt.Sprintf(",%.4g", 1/avg[p])
				pwFr[p] += s.Pop * avg[p]
			}
			popTot += s.Pop
			a := pmFor(avg, 1e-3)
			fmt.Fprintf(of, "%s,%.3g,%.3g\n", line, pmFor(avg, 1e-2), a)
			avg1000 = append(avg1000, a)
			avg100 = append(avg100, pmFor(avg, 1e-2))
			worst1000 = append(worst1000, worst)
			pops = append(pops, s.Pop)
			if a > maxV {
				maxV, maxName = a, s.Name
			}
		}
		of.Close()
		for _, m := range []struct {
			n string
			v []float64
		}{{"Pm_PF1000_avgorient", avg1000}, {"Pm_PF1000_worstorient", worst1000}, {"Pm_PF100_avgorient", avg100}} {
			fmt.Fprintf(summ, "%s,%s,%.3g,%.3g,%.3g,%s\n", sc.Name, m.n, wpct(m.v, pops, 0.1), wpct(m.v, pops, 0.5), wpct(m.v, pops, 0.9), maxName)
		}
		line := sc.Name + ",popweighted_PF"
		for p, pm := range pms {
			line += fmt.Sprintf(",%gPa:%.4g", pm, popTot/pwFr[p])
		}
		fmt.Fprintln(summ, line)
		fmt.Printf("%-28s PF1000 Pm (pop-wt p10/p50/p90, avg orient): %.3g / %.3g / %.3g Pa; worst orient p50 %.3g\n",
			sc.Name, wpct(avg1000, pops, 0.1), wpct(avg1000, pops, 0.5), wpct(avg1000, pops, 0.9), wpct(worst1000, pops, 0.5))
	}
	summ.Close()
}

// secantSigma: sd of (facade0 - house) using secant slopes of house pressure
// over +-k sd of each facade group's fluctuation (walls 0..3, ceiling).
func secantSigma(L []leak, mu, sd []float64, s, n, k float64) (ph, sdD float64) {
	ph = solveHouse(L, mu, s, n, 0)
	p := make([]float64, len(mu))
	var v2 float64
	for grp := -1; grp < 4; grp++ {
		var sg float64
		for i, lk := range L {
			if lk.wall == grp {
				sg = sd[i]
			}
		}
		if sg == 0 {
			continue
		}
		shift := func(sign float64) float64 {
			copy(p, mu)
			for i, lk := range L {
				if lk.wall == grp {
					p[i] += sign * k * sd[i]
				}
			}
			return solveHouse(L, p, s, n, 0)
		}
		w := (shift(1) - shift(-1)) / (2 * k * sg)
		if grp == 0 {
			v2 += math.Pow((1-w)*sg, 2)
		} else {
			v2 += math.Pow(w*sg, 2)
		}
	}
	return ph, math.Sqrt(v2)
}
