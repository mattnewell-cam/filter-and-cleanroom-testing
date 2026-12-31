// Core spacer for the inside of a blanket roll: 40 mm OD lattice tube, 400 mm long, printed
// as 2 identical sections of 200 mm (the 5M prints 220 mm max), taped together end to end.
// Wall: 1.2 mm, cut into a square grid: 6 vertical struts around and horizontal rings, with
// ~10 mm solid bands at each end for tape. Print upright; the rings print as ~20 mm bridges.
// Holes taper with radius so the vertical struts stay ~1.2 mm wide through the wall.
// History (19-20 Nov 2026): a 10-around honeycomb sliced to 3 h 47 min for 4 sections and a
// 6-around one to 3 h 9 min, mostly travel/retract/wipe between the strut pieces on each layer.
// A square grid crosses only the 6 vertical struts on most layers.
$fn = 120;

od = 40; wall = 1.2; L = 200;
n_cols = 6;             // holes around
strut = 1.2;            // vertical strut width at the outside surface
ring = 1.5;             // horizontal ring height
band = 10;              // solid band at each end, for tape
n_rows = 6;

ro = od/2; ri = ro - wall;
p = PI*od/n_cols;
W = p - strut;                                   // hole width at the outside
H = (L - 2*band - (n_rows - 1)*ring)/n_rows;     // hole height
echo(hole_w = W, hole_h = H);

// local x = tangential, y = vertical, z = radial -> world
module hole(a, z) {
    r1 = ri - 1; r2 = ro + 1;
    rotate([0, 0, a]) translate([0, 0, z])
        multmatrix([[0,0,1,0],[1,0,0,0],[0,1,0,0],[0,0,0,1]])
            translate([0, 0, r1]) linear_extrude(r2 - r1, scale = [r2/r1, 1], slices = 1, segments = 0)
                scale([r1/ro, 1]) translate([-W/2, 0]) square([W, H]);
}

difference() {
    difference() { cylinder(r = ro, h = L); translate([0,0,-1]) cylinder(r = ri, h = L + 2); }
    for (j = [0:n_rows - 1], i = [0:n_cols - 1]) hole(i*360/n_cols, band + j*(H + ring));
}
