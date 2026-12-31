package main

import "math"

// Fan curves for the room model.
//
// The fan draws outdoor air through the room's outside wall, so it pushes
// against w = room - outside-wall pressure. Its curve is
//     P_fan = P0 (1 - Q/Q0)^k      k = 1 centrifugal (straight line), k = 2 axial (sagging)
// and it pushes through a filter whose drop is linear in flow. Sizing rule: at the
// calm operating point the fan delivers half its maximum pressure, P_tot = P0/2, so
// Q/Q0 = 1 - 0.5^(1/k) and the filter takes P_tot - Pm.
//
// Normalised by the calm overpressure Pm and calm flow Qc (u = Q/Qc, w in units of Pm):
//     pi0 (1 - q u)^k = phif u + w,   pi0 = P0/Pm,  phif = filter drop / Pm.
// Past free delivery (fan pressure 0) the fan freewheels and only the filter resists.

type fanCfg struct {
	Name string
	K    float64 // 0 = constant flow
	P0   float64 // maximum (shut-off) pressure, Pa
}

var exportFans = []fanCfg{
	{"constant", 0, 0},
	{"centrifugal", 1, 300},
	{"axial", 2, 40},
}

type fanNorm struct {
	konst           bool
	ok              bool // false: this fan cannot hold Pm at its operating point
	pi0, phif, q, k float64
}

func normFan(fc fanCfg, pm float64) fanNorm {
	if fc.K == 0 {
		return fanNorm{konst: true, ok: true}
	}
	ptot := fc.P0 / 2
	if pm >= 0.95*ptot {
		return fanNorm{ok: false}
	}
	return fanNorm{ok: true, pi0: fc.P0 / pm, phif: ptot/pm - 1, q: 1 - math.Pow(0.5, 1/fc.K), k: fc.K}
}

// supply flow / calm flow when the fan pushes against w (in units of Pm)
func (f *fanNorm) u(w float64) float64 {
	if f.konst {
		return 1
	}
	if w >= f.pi0 {
		return 0
	}
	if w <= -f.phif/f.q { // beyond free delivery: freewheeling, filter only
		if f.phif <= 0 {
			return 1 / f.q
		}
		return -w / f.phif
	}
	if f.k == 1 {
		return (f.pi0 - w) / (f.pi0*f.q + f.phif)
	}
	a := f.pi0 * f.q * f.q
	b := 2*f.pi0*f.q + f.phif
	c := f.pi0 - w
	disc := b*b - 4*a*c
	if disc < 0 {
		disc = 0
	}
	return (b - math.Sqrt(disc)) / (2 * a)
}

// Room balance with a fan curve, all pressures over Pm:
//
//	u(d - x) = phi/2 [f(d-x-y) + f(d-x+y)] + (1-phi) f(d)
//
// x = (wall - house)/Pm, y = s*hs/Pm, d = (room - house)/Pm. Returns inflow / calm supply.
func roomInflowFan(x, y, phi, rh, n float64, fn *fanNorm) float64 {
	bal := func(d float64) float64 {
		return phi/2*(fpow(d-x-y, n)+fpow(d-x+y, n)) + (1-phi)*fpow(d, n) - fn.u(d-x)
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

// table over x (asinh grid) and ny rows of y, for one leak share and fan
func newRoomTableFan(phi, rh, n float64, fn fanNorm, ny int) *roomTable {
	t := &roomTable{x0: -math.Asinh(1000), dx: 0.002, dy: 0.05, ny: ny}
	if !fn.konst {
		t.fn = &fn
	}
	t.nx = int(-2*t.x0/t.dx) + 1
	t.v = make([]float64, t.nx*t.ny)
	for j := 0; j < t.ny; j++ {
		y := float64(j) * t.dy
		for i := 0; i < t.nx; i++ {
			x := math.Sinh(t.x0 + float64(i)*t.dx)
			if t.fn != nil {
				t.v[j*t.nx+i] = roomInflowFan(x, y, phi, rh, n, t.fn)
			} else {
				t.v[j*t.nx+i] = roomInflow(x, y, phi, rh, n)
			}
		}
	}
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
