package main

// Parameter values and their sources are listed in README.md.
//
// Mean wall Cp at wind angles 0,45,90,135,180 deg: AIVC TN44 Tables 3.5, low-rise
// 1:1 plan, referenced to wind speed at building height.
// rms Cp' at the same angles, referenced to mean building-height dynamic pressure:
// windward and leeward from An & Jung 2023 (TTU model, suburban terrain); the
// sheltered classes are scaled down (see README).
// Terrain (a, delta): ASHRAE Fundamentals ch.24 Table 1.

func loadParams(string) {
	// open country, no neighbours (rural)
	shelters["exposed"] = Shelter{
		CpWall:  [5]float64{0.7, 0.35, -0.5, -0.4, -0.2},
		CpRoof:  -0.6,
		RmsWall: [5]float64{0.4, 0.35, 0.3, 0.25, 0.2},
		RmsRoof: 0.35,
		A:       0.14, Delta: 270,
	}
	// suburban terrain, house with no close neighbours
	shelters["subiso"] = Shelter{
		CpWall:  [5]float64{0.7, 0.35, -0.5, -0.4, -0.2},
		CpRoof:  -0.6,
		RmsWall: [5]float64{0.5, 0.45, 0.35, 0.25, 0.2},
		RmsRoof: 0.4,
		A:       0.22, Delta: 370,
	}
	// suburban terrain, neighbours about half building height (TN44 semi-sheltered)
	shelters["suburban"] = Shelter{
		CpWall:  [5]float64{0.4, 0.1, -0.3, -0.35, -0.2},
		CpRoof:  -0.5,
		RmsWall: [5]float64{0.35, 0.3, 0.25, 0.2, 0.2},
		RmsRoof: 0.3,
		A:       0.22, Delta: 370,
	}
	// suburban terrain, neighbours at building height (TN44 sheltered)
	shelters["sheltered"] = Shelter{
		CpWall:  [5]float64{0.2, 0.05, -0.25, -0.3, -0.25},
		CpRoof:  -0.4,
		RmsWall: [5]float64{0.25, 0.2, 0.2, 0.2, 0.2},
		RmsRoof: 0.25,
		A:       0.22, Delta: 370,
	}
}

func room(name, sh string, phi float64) Scenario {
	return Scenario{Name: name, Shelter: sh, Mode: "room", Phi: phi, RH: 1, N: 0.65, H: 6, Hs: 1, ZRel: 0, Stack: true, RmsMul: 1}
}

func house(name, sh string) Scenario {
	return Scenario{Name: name, Shelter: sh, Mode: "house", N: 0.65, H: 6, Stack: true, RmsMul: 1}
}

var monthSet map[int]bool

var scenarios = func() []Scenario {
	s := []Scenario{
		room("room_sub", "suburban", 0.5),
		room("room_sub_phi25", "suburban", 0.25),
		room("room_sub_phi75", "suburban", 0.75),
		room("room_subiso", "subiso", 0.5),
		room("room_exposed", "exposed", 0.5),
		room("room_sheltered", "sheltered", 0.5),
	}
	x := room("room_sub_nostack", "suburban", 0.5)
	x.Stack = false
	s = append(s, x)
	x = room("room_sub_ground", "suburban", 0.5)
	x.ZRel = -1.8 // ground-floor room of a 2-storey house
	s = append(s, x)
	x = room("room_sub_upper", "suburban", 0.5)
	x.ZRel = 1.2 // upper-floor room
	s = append(s, x)
	x = room("room_sub_rms2x", "suburban", 0.5)
	x.RmsMul = 2
	s = append(s, x)
	x = room("room_sub_rmshalf", "suburban", 0.5)
	x.RmsMul = 0.5
	s = append(s, x)
	s = append(s,
		house("house_sub", "suburban"),
		house("house_subiso", "subiso"),
		house("house_exposed", "exposed"),
		house("house_sheltered", "sheltered"),
	)
	return s
}()
