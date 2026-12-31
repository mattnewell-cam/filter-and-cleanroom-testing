// Lid for the open (rotor) face of a laptop blower.
// Bought as a Sunon MG75090V1-C060-S9A (Dell Alienware 17 R3/R4/R5 CPU fan); what arrived is
// labelled WTXHYXING "HAIYEXING", DC 5V 0.5A, Dell P/N 0W0J86.
//
// The fan (three photos, 24-25 Nov 2026, and measurements):
//  - flat metal base plate with the motor and three kidney inlets round the hub;
//  - curved scroll wall, 10 mm tall, flush with the base-plate edge, from the tongue round to
//    ~42 mm short of the far corner along the back edge;
//  - straight back wall, 6 mm tall, the last ~42 mm of the back edge to the far corner;
//  - screw boss at the corner between the two open edges, 6 mm tall;
//  - screw bosses at the tongue and on a tab outside the scroll (near the wires), 10 mm;
//  - the other two edges are open: the outlet.
// The lid sits on the 10 mm scroll wall. A 4 mm rib underneath extends the 6 mm back wall up to
// the lid, and a 4 mm pad sits on the 6 mm corner boss, so the lid is level and the back edge
// is sealed. A 9.4 mm skirt closes the shorter open edge (tongue to corner boss, ~50 mm), so the
// only outlet is the longer one (back wall to corner boss, ~70 mm), 10 mm tall. The skirt sits
// 0.5 mm inside the metal edge on the base plate (10 mm fan minus ~0.4 mm plate) and stops
// ~3 mm short of the tongue and the boss so it can't prop the lid up: tape those two gaps.
//
// Outline: read by hand off the BASE-side photo (one flat plane, no wall-height parallax, no
// wires across the edge), levelled (photo rotated `rot`), mirrored to the open side, scaled
// to the measured 88 x 88 mm (gives 0.0831 mm/px both ways). The scroll wall is flush with the
// metal edge: on the base photo the table pattern starts within ~0.8 mm of the metal. The
// open-side photo was taken from ~8 cm, so its wall tops are magnified by up to ~15% and it
// is only used for where the 6 mm back wall starts. The metal has a step at the corner boss,
// but the boss's plastic fills it (base photo), so the lid covers that corner square.
// Tab hole: visible on the base photo (+-0.5 mm). The tongue and corner-boss screw holes
// could only be placed to +-2-3 mm, so the lid has no holes there.
//
// Inlet hole: 44 mm on the rotor axis, a second inlet beside the base plate's three kidney
// openings (~48 mm). The blades are open on both faces, so the fan can draw from both; with the
// fan blowing into the filter the inlets take room air and need no sealing. Hub ~27 mm, ring
// joining the blade tops ~54 mm, so the lid still covers the outer blade tops. hole_d = 0 for a
// solid lid.
//
// Modelled in use orientation (open side of the fan facing up, lid bottom at z=0 on the scroll
// wall top); `print` flips it so the flat face is on the bed and the rib, pad and skirt point up.
// No supports. Tape round the scroll wall and along the back wall; an M2 screw through the
// tab hole is optional.

print = true;

width  = 88;    // mm, straight edge to outside of the curve
height = 88;    // mm, back wall to outlet edge
margin = 1.0;   // mm added all round
t      = 1.6;   // plate
drop   = 4;     // 10 mm scroll wall minus 6 mm back wall / corner boss
hole_d = 44;    // mm; 0 = solid lid
screw_d = 3.2;
skirt_h = 9.4;  // 10 mm fan minus the base plate
skirt_t = 2;
skirt_x = [-15, 32];  // tongue end (~-19) to corner boss (~33), less clearance

rot = 2.3;      // deg, photo rotation measured from the top and bottom edges
hub_px = [865, 856];

// Base-side photo, clockwise from the top-left corner. x right, y down.
pts_px = [
    [220, 332],                                   // far corner: open edge / back wall
    [860, 309],                                   // straight back edge ends, curve begins
    [950, 327], [1012, 342], [1067, 381], [1100, 406], [1142, 443], [1183, 493],
    [1217, 543], [1262, 627], [1297, 750], [1301, 850], [1300, 950], [1295, 1050],
    [1285, 1150], [1265, 1200], [1212, 1250], [1190, 1290], [1150, 1340],
    [1112, 1356],                                 // outlet edge at the tongue
    [274, 1384]                                   // corner: open edge / open edge (boss)
];

// Level (y up, hub at origin), then mirror x for the open side.
function lv(p) = let(x = p[0] - hub_px[0], y = hub_px[1] - p[1])
    [-(x * cos(rot) + y * sin(rot)), -x * sin(rot) + y * cos(rot)];
L = [for (p = pts_px) lv(p)];
// Scale: 88 mm over the metal plate's extent (before the boss corner was squared off).
sx = width  / 1059.37;   // px, levelled x extent of the plate
sy = height / 1058.97;   // px, levelled y extent of the plate
pts = [for (p = L) [p[0] * sx, p[1] * sy]];
far_corner = pts[0];

// Features, mm, open-side view, hub at origin.
rib_x0   = far_corner[0] - 41;   // back wall is ~42 mm long; stop short of the 10 mm scroll
rib_w    = 4;                    // wall ~2.3 mm, the rest is tolerance into the duct
tab_c    = [-32.4, 29.6];        // tab outside the scroll, near the wires (10 mm); base photo
tab_r    = 3.5;

echo(mm_per_px = [sx, sy], far_corner = far_corner, rib_from_x = rib_x0);

$fn = 96;

module outline() { offset(r = margin) polygon(pts); }

module lid() {
    difference() {
        union() {
            // plate
            linear_extrude(t) union() {
                outline();
                hull() {   // tab, joined to the plate towards the hub
                    translate(tab_c) circle(r = tab_r);
                    translate(tab_c * (1 - 6 / norm(tab_c))) circle(r = tab_r);
                }
            }
            // rib on top of the 6 mm back wall
            translate([0, 0, -drop]) linear_extrude(drop) intersection() {
                outline();
                translate([rib_x0, far_corner[1] - rib_w]) square([60, 10]);
            }
            // pad on the 6 mm corner boss
            translate([0, 0, -drop]) linear_extrude(drop) intersection() {
                outline();
                polygon([[35.5, -50], [60, -50], [60, -34], [46, -27], [35.5, -27]]);
            }
            // skirt closing the shorter open edge, 0.5 mm inside the metal edge
            translate([0, 0, -skirt_h]) linear_extrude(skirt_h) intersection() {
                difference() {
                    offset(delta = -0.5) polygon(pts);
                    offset(delta = -0.5 - skirt_t) polygon(pts);
                }
                translate([skirt_x[0], -60]) square([skirt_x[1] - skirt_x[0], 25]);
            }
        }
        if (hole_d > 0) translate([0, 0, -drop - 1]) cylinder(d = hole_d, h = t + drop + 2);
        translate([tab_c[0], tab_c[1], -1]) cylinder(d = screw_d, h = t + 2);
    }
}

if (print) translate([0, 0, t]) rotate([180, 0, 0]) lid();
else lid();
