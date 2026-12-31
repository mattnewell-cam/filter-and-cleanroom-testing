// Blower outlet -> filter clamp -> sampling outlet. Two parts:
//   part = "adapter": spigot into the blower outlet, 12 mm taping collar flush with the
//                     blower's outside, 45 deg cone, then a stepped socket.
//   part = "cap":     tube that slots into the socket, pinning the filter sheet against the
//                     socket's shoulder (axially) and the socket wall (radially), then a cone
//                     down to a small outlet where the particle counter samples mixed air.
//                     Above the tube the cap steps out to a collar the same diameter as the
//                     adapter's outside, so the joint is flush and tapes flat.
// Active filter diameter = shoulder ID (74 mm, 43 cm2).
// Print both small-end-down: every slope is <= 45 deg from vertical, so no supports.
part = "adapter";   // "adapter" | "cap" | "both"
$fn = 160;

// Small blower outlet, from spigot_fit_test (see its header for the history). The port's
// walls are uneven, so the collar is offset towards +y (marked by a notch on the collar).
spigot_w = 36.6; spigot_h = 24.6;       // spigot outside
outlet_od_w = 40.1;                     // outlet outside, long axis
wall_pos_y = 3.2; wall_neg_y = 1.5;     // port wall on each long side (+y is notched)
outlet_od_h = spigot_h + wall_pos_y + wall_neg_y;
collar_off_y = (wall_pos_y - wall_neg_y) / 2;
// Second batch of small blowers (17 Nov 2026) have a slightly shorter, rounder port:
// 35.6 long was loose, 36.6 too tight, so blower_clamp_adapter_small.stl is exported with
// -D spigot_w=36.3 -D corner_r=2. That batch also uses -D active_d=60 (28.3 cm2, 68 mm OD) so
// 4 adapters + 4 caps fit on one plate; blower_clamp_cap_60.stl is the matching cap.
// blower_clamp_adapter_small_thick.stl (24 Dec 2026): same fan and 60 mm face for thick stacks (about 5
// meltblown layers, or meltblown + PTFE). -D shoulder_w=3.4 -D sheet_gap=2 on top of the small batch's
// options: 2 mm per side instead of 0.6, and the existing 60 mm cap still fits (its tube is 62.8 OD).
// The socket is 2.8 mm wider outside than the cap's collar, so the taped joint has a 1.4 mm step.
spigot_wall = 1.2;
spigot_len  = 6;
corner_r    = 0.5;
collar_len  = 15;

// Clamp
active_d    = 74;   // shoulder ID = open filter face
shoulder_w  = 2;    // width of the ring the sheet is pinned against
socket_id   = active_d + 2*shoulder_w;
socket_wall = 2;
socket_depth = 8;
shoulder_t  = 2;
sheet_gap   = 0.6;  // radial gap per side between cap tube and socket wall, for the sheet

trans_wall  = 2;

// Optional port for a 6 mm OD / 4 mm ID tube (standard pneumatic size), upstream of the filter.
// The tube pushes in from outside, square to the cone, into a sleeve inside the cone (so no
// supports), and stops on a ledge with a 4 mm hole. Tapered bore grips the tube.
tap        = false;
tap_mouth  = 6.5;   // bore at the outside
tap_end    = 5.6;   // bore at the ledge: under 6 so it squeezes the tube
tap_depth  = 11;    // tube insertion depth
tap_ledge  = 1.5;   // ledge thickness
tap_hole   = 4;
tap_od     = 10.5;  // sleeve outside
tap_frac   = 0.42;  // height up the cone

// Cap
outlet_tube_id  = 25;
outlet_tube_len = 15;
cap_wall        = 2;

// ---- derived
sp_w = spigot_w;
sp_h = spigot_h;
socket_od = socket_id + 2*socket_wall;
trans_len = ceil((socket_od - outlet_od_h) / 2);   // 45 deg on the short axis
z_trans = spigot_len + collar_len;
z_cyl   = z_trans + trans_len;
z_sock  = z_cyl + shoulder_t;
z_top   = z_sock + socket_depth;

cap_tube_od = socket_id - 2*sheet_gap;
cap_cone_len = ceil((socket_od - outlet_tube_id - 2*cap_wall) / 2);   // 45 deg outside
cap_collar_len = 10;   // flush with the adapter's outside, for taping

module rrect(w, h, r, t) {
    linear_extrude(t) offset(r) square([w - 2*r, h - 2*r], center = true);
}
module disc(d, t = 0.01) { cylinder(d = d, h = t); }

// Frame on the -y side of the cone: origin on the outside surface, +z square to it, going in.
cone_y0  = outlet_od_h/2 - collar_off_y;      // outside of the cone at its foot, -y side
cone_ang = atan((socket_od/2 - cone_y0) / trans_len);   // from vertical
module tap_frame() {
    translate([0, -(cone_y0 + tap_frac*(socket_od/2 - cone_y0)), z_trans + tap_frac*trans_len])
        rotate([cone_ang, 0, 0]) rotate([-90, 0, 0]) children();
}
module adapter() {
    difference() {
        union() {
            adapter_body();
            if (tap) tap_frame() translate([0, 0, 0.8]) cylinder(d = tap_od, h = tap_depth + tap_ledge - 0.8);
        }
        if (tap) tap_frame() {
            translate([0, 0, -3]) cylinder(d = tap_mouth, h = 3.01);
            cylinder(d1 = tap_mouth, d2 = tap_end, h = tap_depth);
            cylinder(d = tap_hole, h = tap_depth + tap_ledge + 1);
        }
    }
}

module adapter_body() {
    difference() {
        union() {
            rrect(sp_w, sp_h, corner_r, spigot_len);
            translate([0, collar_off_y, spigot_len]) rrect(outlet_od_w, outlet_od_h, corner_r, collar_len);
            hull() {
                translate([0, collar_off_y, z_trans]) rrect(outlet_od_w, outlet_od_h, corner_r, 0.01);
                translate([0, 0, z_cyl - 0.01]) disc(socket_od);
            }
            translate([0, 0, z_cyl]) cylinder(d = socket_od, h = z_top - z_cyl);
        }
        // spigot + collar bore
        translate([0, 0, -1])
            rrect(sp_w - 2*spigot_wall, sp_h - 2*spigot_wall, 0.01, z_trans + 1.01);
        // cone bore
        hull() {
            translate([0, collar_off_y, z_trans]) rrect(outlet_od_w - 2*trans_wall, outlet_od_h - 2*trans_wall, 0.01, 0.01);
            translate([0, 0, z_cyl - 0.01]) disc(active_d, 0.02);
        }
        // orientation notch on the +y face of the collar
        translate([-1, collar_off_y + outlet_od_h/2 - 0.6, spigot_len - 0.01]) cube([2, 1, collar_len + 0.02]);
        // shoulder bore and socket
        translate([0, 0, z_cyl - 0.01]) cylinder(d = active_d, h = shoulder_t + 0.02);
        translate([0, 0, z_sock]) cylinder(d = socket_id, h = socket_depth + 1);
    }
}

module cap() {
    // outlet tube at z = 0, cone out to the adapter's outside diameter, a collar flush with
    // the adapter's outside (so the joint tapes flat), then the clamp tube on top.
    z_cone   = outlet_tube_len;
    z_collar = z_cone + cap_cone_len;
    z_tube   = z_collar + cap_collar_len;
    difference() {
        union() {
            cylinder(d = outlet_tube_id + 2*cap_wall, h = z_cone);
            hull() {
                translate([0, 0, z_cone]) disc(outlet_tube_id + 2*cap_wall);
                translate([0, 0, z_collar - 0.01]) disc(socket_od);
            }
            translate([0, 0, z_collar]) cylinder(d = socket_od, h = cap_collar_len);
            translate([0, 0, z_tube]) cylinder(d = cap_tube_od, h = socket_depth);
        }
        translate([0, 0, -1]) cylinder(d = outlet_tube_id, h = z_cone + 1.01);
        hull() {
            translate([0, 0, z_cone]) disc(outlet_tube_id);
            translate([0, 0, z_collar - 0.01]) disc(active_d, 0.02);
        }
        translate([0, 0, z_collar - 0.01]) cylinder(d = active_d, h = cap_collar_len + socket_depth + 1);
    }
}

if (part == "adapter") adapter();
else if (part == "cap") cap();
else { adapter(); translate([socket_od + 10, 0, 0]) cap(); }
