// Plain rings, 20 mm high, 1.2 mm wall, outer diameters 30/50/80/120 mm.
// Printed upright, nested concentrically on one plate. No overhangs, no supports.
h = 20;
wall = 1.2;
ods = [30, 50, 80, 120];
$fn = 256;
for (od = ods)
  difference() {
    cylinder(h = h, d = od);
    translate([0, 0, -1]) cylinder(h = h + 2, d = od - 2 * wall);
  }
