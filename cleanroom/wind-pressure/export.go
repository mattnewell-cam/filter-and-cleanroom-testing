package main

import (
	"encoding/json"
	"fmt"
	"math"
	"os"
	"runtime"
	"strings"
	"sync"
)

// Export for the calculator page: time-averaged infiltration fraction
// f = <Q_in>/Q_supply on a grid of overpressure, for every station x season x
// shelter class x exterior-leak share (room) x facade orientation, plus the
// whole-house case. Stored as log10(f), floored at -12.

var exportPms = []float64{1, 1.5, 2, 2.5, 3, 4, 5, 6, 7, 8, 10, 12, 15, 20, 25, 30, 40, 50, 75, 100}
var exportPhis = []float64{0.01, 0.02, 0.05, 0.1, 0.15, 0.2, 0.3, 0.4, 0.5, 0.7, 0.9, 0.95, 0.99}
var exportShelters = []string{"exposed", "subiso", "suburban", "sheltered"}
var exportSeasons = []struct{ Name, Months string }{
	{"year", ""}, {"winter", "12,1,2"}, {"spring", "3,4,5"}, {"summer", "6,7,8"}, {"autumn", "9,10,11"},
}

// room inflow for several fans and leak shares in one pass over the weather bins.
// tabs[c][k][p]: table for fan c, leak share k, overpressure p (nil = fan cannot
// hold that overpressure). Returns res[c][k][orient][p], NaN where tabs is nil.
func evaluateRoomMulti(s *Station, sc Scenario, tabs [][][]*roomTable, phis []float64) [][][][]float64 {
	sh := shelters[sc.Shelter]
	fac := siteFactor(sh, sc.H)
	L := houseLeaks(sc.H)
	const nOr = 8
	res := make([][][][]float64, len(tabs))
	for c := range res {
		res[c] = make([][][]float64, len(phis))
		for k := range res[c] {
			res[c][k] = make([][]float64, nOr)
			for o := range res[c][k] {
				res[c][k][o] = make([]float64, len(pms))
				for p := range pms {
					if tabs[c][k][p] == nil {
						res[c][k][o][p] = math.NaN()
					}
				}
			}
		}
	}
	mu := make([]float64, len(L))
	sd := make([]float64, len(L))
	cache := map[[3]int][2]float64{}
	for _, b := range bins(s, false) {
		uh := b.u * fac
		q := 0.5 * rho * uh * uh
		sgrad := 0.0
		if sc.Stack {
			sgrad = rho * g * b.dtv / 294.0
		}
		dirs, dw := windDirs(b.dir)
		for di, wd := range dirs {
			for o := 0; o < nOr; o++ {
				rel := wd - float64(o)*45
				for i, lk := range L {
					m, sdev := leakPressure(sh, lk, rel, q)
					mu[i], sd[i] = m, sdev*sc.RmsMul
				}
				wgt := b.w * dw[di]
				relI := int(math.Round(math.Mod(math.Mod(rel, 360)+360, 360)/5)) % 72
				key := [3]int{int(math.Round(b.u / dU)), int(math.Floor(b.dtv / dT)), relI}
				hc, ok := cache[key]
				if !ok {
					hc[0], hc[1] = secantSigma(L, mu, sd, sgrad, sc.N, 2)
					cache[key] = hc
				}
				ph, sdD := hc[0], hc[1]
				muD := mu[0] - (ph + sgrad*(0.5*sc.H+sc.ZRel))
				for p, pm := range pms {
					y := sgrad * sc.Hs / pm
					for c := range tabs {
						for k := range phis {
							rt := tabs[c][k][p]
							if rt == nil || rt.safe((muD-6*sdD)/pm, (muD+6*sdD)/pm, y) {
								continue
							}
							// quadrature points whose x lies in the zero-inflow band contribute nothing
							zlo, zhi := math.Inf(1), math.Inf(-1)
							if row := int(math.Abs(y) / rt.dy); row < rt.ny-1 && sdD > 0 {
								zlo = (rt.xlo[row]*pm - muD) / sdD
								zhi = (rt.xhi[row]*pm - muD) / sdD
							}
							var e float64
							for j, z := range gz {
								if z > zlo && z < zhi {
									continue
								}
								e += gw[j] * rt.at((muD+sdD*z)/pm, y, phis[k], sc.RH, sc.N)
							}
							res[c][k][o][p] += wgt * e
						}
					}
				}
			}
		}
	}
	return res
}

func l10(f float64) float64 {
	if math.IsNaN(f) {
		return -99 // fan cannot hold this overpressure
	}
	if f < 1e-12 {
		return -12
	}
	return math.Round(math.Log10(f)*1000) / 1000
}

type exportStation struct {
	ICAO, Name, Region string
	Pop                float64
	MeanU10            float64
}

func runExport(years []int, regions map[string]string, path string) {
	pms = exportPms
	// tables[c][k][p]. Constant flow: one table per leak share, shared over overpressure.
	// Fan curves: one per leak share and overpressure, rows sized to the largest
	// stack term y = s*hs/Pm (s up to ~2.3 Pa/m).
	tabs := make([][][]*roomTable, len(exportFans))
	var twg sync.WaitGroup
	tsem := make(chan struct{}, runtime.NumCPU())
	for c, fc := range exportFans {
		tabs[c] = make([][]*roomTable, len(exportPhis))
		for k := range exportPhis {
			tabs[c][k] = make([]*roomTable, len(pms))
		}
		for k, phi := range exportPhis {
			if fc.K == 0 {
				twg.Add(1)
				go func(c, k int, phi float64) {
					defer twg.Done()
					tsem <- struct{}{}
					defer func() { <-tsem }()
					t := newRoomTableFan(phi, 1, 0.65, fanNorm{konst: true, ok: true}, 61)
					for p := range pms {
						tabs[c][k][p] = t
					}
				}(c, k, phi)
				continue
			}
			for p, pm := range pms {
				fn := normFan(fc, pm)
				if !fn.ok {
					continue
				}
				ny := int(2.4/pm/0.05) + 3
				twg.Add(1)
				go func(c, k, p int, phi float64, fn fanNorm, ny int) {
					defer twg.Done()
					tsem <- struct{}{}
					defer func() { <-tsem }()
					tabs[c][k][p] = newRoomTableFan(phi, 1, 0.65, fn, ny)
				}(c, k, p, phi, fn, ny)
			}
		}
	}
	twg.Wait()
	fmt.Println("tables built")
	// room[season][shelter][station][fan][phi][orient][pm], house[season][shelter][station][pm]
	room := map[string]map[string][][][][][]float64{}
	houseOut := map[string]map[string][][]float64{}
	var sts []exportStation
	// load every season's weather first, then run all season x shelter x station
	// jobs through one worker pool
	stBySeason := map[string][]*Station{}
	for _, se := range exportSeasons {
		if os.Getenv("EXPORT_QUICK") != "" && se.Name != "year" {
			continue
		}
		monthSet = nil
		if se.Months != "" {
			monthSet = map[int]bool{}
			for _, m := range strings.Split(se.Months, ",") {
				var v int
				fmt.Sscan(m, &v)
				monthSet[v] = true
			}
		}
		st := loadStations("data", years)
		stBySeason[se.Name] = st
		if sts == nil {
			for _, s := range st {
				sts = append(sts, exportStation{s.ICAO, s.Name, regions[s.ICAO], s.Pop, math.Round(s.meanU*100) / 100})
			}
		}
		room[se.Name] = map[string][][][][][]float64{}
		houseOut[se.Name] = map[string][][]float64{}
		for _, shn := range exportShelters {
			room[se.Name][shn] = make([][][][][]float64, len(st))
			houseOut[se.Name][shn] = make([][]float64, len(st))
		}
	}
	var wg sync.WaitGroup
	var mu sync.Mutex
	sem := make(chan struct{}, runtime.NumCPU())
	done := 0

	for se, st := range stBySeason {
		for _, shn := range exportShelters {
			if os.Getenv("EXPORT_QUICK") != "" && shn != "suburban" {
				continue
			}
			for i := range st {

				wg.Add(1)
				go func(se, shn string, s *Station, i int) {
					defer wg.Done()
					sem <- struct{}{}
					defer func() { <-sem }()
					r := evaluateRoomMulti(s, room0(shn), tabs, exportPhis)
					out := make([][][][]float64, len(r))
					for c := range r {
						out[c] = make([][][]float64, len(r[c]))
						for k := range r[c] {
							out[c][k] = make([][]float64, len(r[c][k]))
							for o := range r[c][k] {
								out[c][k][o] = make([]float64, len(pms))
								for p := range pms {
									out[c][k][o][p] = l10(r[c][k][o][p])
								}
							}
						}
					}
					h := evaluate(s, house("h", shn), nil)
					hv := make([]float64, len(pms))
					for p := range pms {
						var a float64
						for o := range h {
							a += h[o][p] / float64(len(h))
						}
						hv[p] = l10(a)
					}
					mu.Lock()
					room[se][shn][i] = out
					houseOut[se][shn][i] = hv
					done++
					if done%60 == 0 {
						fmt.Println("done", done, "jobs")
					}
					mu.Unlock()
				}(se, shn, st[i], i)
			}
		}
	}
	wg.Wait()
	out := map[string]interface{}{
		"pms": exportPms, "phis": exportPhis, "shelters": exportShelters,
		"seasons":  []string{"year", "winter", "spring", "summer", "autumn"},
		"orient":   []string{"N", "NE", "E", "SE", "S", "SW", "W", "NW"},
		"stations": sts, "room": room, "house": houseOut,
		"fans": exportFans,
	}
	f, _ := os.Create(path)
	json.NewEncoder(f).Encode(out)
	f.Close()
}

func room0(sh string) Scenario { return room("r", sh, 0.5) }
