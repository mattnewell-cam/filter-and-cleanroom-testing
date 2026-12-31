// Small test of the clamp joint from blower_clamp_adapter.scad, same wall/gap/fit values,
// at a smaller diameter and minimal height. Two rings side by side:
//   left  = adapter side: shoulder ring (ID = active_d) with a socket on top
//   right = cap side: collar ring (OD = socket OD, flush) with the tube on top
// The sheet goes over the socket; the cap tube pushes in, pinning it on the shoulder,
// between tube and socket wall (sheet_gap per side), and between collar and rim.
// Print both as placed, no supports.
$fn = 120;

active_d     = 30;
socket_wall  = 2;
shoulder_t   = 1.6;
socket_depth = 5;
sheet_gap    = 0.6;   // same as the full part
socket_id    = active_d + 2*2;     // shoulder 2 mm wide, as on the full part
socket_od    = socket_id + 2*socket_wall;
cap_tube_od  = socket_id - 2*sheet_gap;
collar_t     = 1.6;

module ring(od, id, h) { difference() { cylinder(d = od, h = h); translate([0,0,-1]) cylinder(d = id, h = h + 2); } }

// adapter side
ring(socket_od, active_d, shoulder_t);
translate([0, 0, shoulder_t]) ring(socket_od, socket_id, socket_depth);

// cap side
translate([socket_od + 8, 0, 0]) {
    ring(socket_od, active_d, collar_t);
    translate([0, 0, collar_t]) ring(cap_tube_od, active_d, socket_depth);
}
