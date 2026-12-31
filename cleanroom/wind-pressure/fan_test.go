package main

import (
	"math"
	"testing"
)

// calm operating point gives u = 1; constant-flow fan table matches the old one
func TestFan(t *testing.T) {
	for _, fc := range exportFans[1:] {
		for _, pm := range []float64{1, 5, 10, 15} {
			fn := normFan(fc, pm)
			if !fn.ok {
				continue
			}
			if u := fn.u(1); math.Abs(u-1) > 1e-9 {
				t.Errorf("%s at %g Pa: u(1) = %g", fc.Name, pm, u)
			}
			// continuity at free delivery
			w0 := -fn.phif / fn.q
			if a, b := fn.u(w0+1e-9), fn.u(w0-1e-9); math.Abs(a-b) > 1e-6 {
				t.Errorf("%s at %g Pa: jump at free delivery %g vs %g", fc.Name, pm, a, b)
			}
			t.Logf("%-11s Pm %4g: filter %.1f Pa, slope s = %.2f, u(0)=%.3f u(2)=%.3f", fc.Name, pm, fn.phif*pm,
				-1/((fn.u(1.001)-fn.u(0.999))/0.002), fn.u(0), fn.u(2))
		}
	}
	for _, x := range []float64{-3, 0, 1, 2.5, 4, 10} {
		a := roomInflow(x, 0.3, 0.5, 1, 0.65)
		b := roomInflowFan(x, 0.3, 0.5, 1, 0.65, &fanNorm{konst: true, ok: true})
		if math.Abs(a-b) > 1e-9 {
			t.Errorf("const fan mismatch at x=%g: %g vs %g", x, a, b)
		}
	}
}
