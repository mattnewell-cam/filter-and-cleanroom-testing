package main

import (
	"fmt"
	"math"
	"math/rand"
)

// mcCheck compares the linearised-Gaussian inflow used in evaluate() with a
// full Monte Carlo solve (independent Gaussian fluctuation per facade, house
// and room pressures re-solved for every sample), for a few fixed conditions.
func mcCheck() {
	rng := rand.New(rand.NewSource(1))
	sh := shelters["suburban"]
	L := houseLeaks(6)
	n := 0.65
	rt := newRoomTable(0.5, 1, n)
	fmt.Println("mode  q(Pa)  rel  Pm   linearised   montecarlo")
	for _, q := range []float64{5, 15, 40} {
		for _, rel := range []float64{0, 45, 90, 180} {
			mu := make([]float64, len(L))
			sd := make([]float64, len(L))
			for i, lk := range L {
				mu[i], sd[i] = leakPressure(sh, lk, rel, q)
			}
			for _, pm := range []float64{3, 10} {
				// --- room, linearised (as in evaluate)
				ph := solveHouse(L, mu, 0, n, 0)
				w := houseWeights(L, mu, ph, 0, n)
				wf := w[0] + w[1]
				v2 := math.Pow((1-wf)*sd[0], 2)
				for i := 2; i < len(L); i++ {
					v2 += math.Pow(w[i]*sd[i], 2)
				}
				sdD := math.Sqrt(v2)
				muD := mu[0] - ph
				var lin float64
				for k, z := range gz {
					lin += gw[k] * rt.at((muD+sdD*z)/pm, 0, 0.5, 1, n)
				}
				// --- room, Monte Carlo
				const N = 20000
				var mc float64
				p := make([]float64, len(L))
				for s := 0; s < N; s++ {
					zw := [4]float64{rng.NormFloat64(), rng.NormFloat64(), rng.NormFloat64(), rng.NormFloat64()}
					zr := rng.NormFloat64()
					for i, lk := range L {
						z := zr
						if lk.wall >= 0 {
							z = zw[lk.wall]
						}
						p[i] = mu[i] + sd[i]*z
					}
					phs := solveHouse(L, p, 0, n, 0)
					mc += roomInflow((p[0]-phs)/pm, 0, 0.5, 1, n)
				}
				mc /= N
				var sec [2]float64
				for ki, kk := range []float64{1, 2} {
					ph2, sd2 := secantSigma(L, mu, sd, 0, n, kk)
					for k, z := range gz {
						sec[ki] += gw[k] * rt.at((mu[0]-ph2+sd2*z)/pm, 0, 0.5, 1, n)
					}
				}
				fmt.Printf("room  %5.0f %4.0f %4.0f  %10.3g  %10.3g  secant1 %10.3g secant2 %10.3g\n", q, rel, pm, lin, mc, sec[0], sec[1])

				// --- house, linearised
				qs := math.Pow(pm, n)
				phh := solveHouse(L, mu, 0, n, qs)
				wh := houseWeights(L, mu, phh, 0, n)
				var hl float64
				for i, lk := range L {
					var v2, wself float64
					for j := range L {
						if (L[j].wall == lk.wall && lk.wall >= 0) || i == j {
							wself += wh[j]
						} else {
							v2 += math.Pow(wh[j]*sd[j], 2)
						}
					}
					v2 += math.Pow((1-wself)*sd[i], 2)
					hl += lk.frac * expPos(mu[i]-phh, math.Sqrt(v2), n)
				}
				hl /= qs
				// --- house, Monte Carlo
				var hm float64
				for s := 0; s < N; s++ {
					zw := [4]float64{rng.NormFloat64(), rng.NormFloat64(), rng.NormFloat64(), rng.NormFloat64()}
					zr := rng.NormFloat64()
					for i, lk := range L {
						z := zr
						if lk.wall >= 0 {
							z = zw[lk.wall]
						}
						p[i] = mu[i] + sd[i]*z
					}
					phs := solveHouse(L, p, 0, n, qs)
					var in float64
					for i, lk := range L {
						if d := p[i] - phs; d > 0 {
							in += lk.frac * math.Pow(d, n)
						}
					}
					hm += in / qs
				}
				hm /= N
				fmt.Printf("house %5.0f %4.0f %4.0f  %10.3g  %10.3g\n", q, rel, pm, hl, hm)
			}
		}
	}
}
