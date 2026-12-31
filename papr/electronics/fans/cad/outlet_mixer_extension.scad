// 100 mm extension for the blower_clamp cap's sampling outlet (25 mm ID, 29 mm OD, 15 mm long),
// with twisted baffles so the particle counter samples mixed air.
// Air path: cap tube -> socket -> 2 twisted vanes (opposite hands, set 90 deg apart) -> clear tube.
// Each vane splits the stream and turns it 180 deg; the second splits it again across the first cut.
// Outlet end is the same 25/29 mm tube as the cap, so the counter fits as before.
// Print outlet end down (z = 0), no supports: vanes are ~47 deg from vertical at the wall,
// and the lowest vane's bottom edge rises at 45 deg from the wall to the centre.
part = "full";       // "full" | "section"
$fn = 128;

bore      = 25;
tube_od   = 29;
len_added = 100;     // length beyond the end of the cap's tube
vane_len  = 36;      // per vane, 180 deg of twist
vane_t    = 1.2;
clear_len = len_added - 2*vane_len;   // open tube at the outlet
// Socket: slides over the cap's tube until its end seats on the cap's 45 deg cone, so tape has no
// gap to cross. Six ribs inside crush as it goes on, which grips the tube and stops it tilting.
// (v1 was a plain 29.5 bore, 13 long: it tilted about 2 deg and left a 2 mm groove at the cone.)
sock_id   = tube_od + 0.4;
rib_id    = tube_od - 0.2;   // circle the rib tips touch
rib_r     = 1.5;
cap_tube_len = 15;
sock_len  = cap_tube_len + 0.3;   // depth at the bore; the 0.3 makes it seat on the cone first
sock_od   = sock_id + 4;
sock_top  = sock_len + (sock_od - tube_od)/2;   // outer edge, up the cone
flare     = (sock_od - tube_od) / 2;

module vane(hand) {
    linear_extrude(vane_len, twist = 180*hand, slices = 72)
        square([bore + 1, vane_t], center = true);
}
module shell() {
    difference() {
        union() {
            cylinder(d = tube_od, h = len_added);
            translate([0, 0, len_added - flare]) cylinder(d1 = tube_od, d2 = sock_od, h = flare);
            translate([0, 0, len_added]) cylinder(d = sock_od, h = sock_top);
        }
        translate([0, 0, -1]) cylinder(d = bore, h = len_added + 2);
        difference() {
            translate([0, 0, len_added]) cylinder(d = sock_id, h = sock_top + 1);
            // ribs, with a lead-in over the last 3 mm
            for (a = [0:60:300]) rotate(a) translate([rib_id/2 + rib_r, 0, len_added - 0.01]) {
                cylinder(r = rib_r, h = sock_len - 3);
                translate([0, 0, sock_len - 3.01]) cylinder(r1 = rib_r, r2 = rib_r - 0.4, h = 3);
            }
        }
        // end face matches the cap's cone
        translate([0, 0, len_added + sock_len])
            cylinder(d1 = tube_od, d2 = tube_od + 20, h = 10);
    }
}
module vanes() {
    intersection() {
        cylinder(d = bore + 1, h = len_added);
        union() {
            difference() {
                translate([0, 0, clear_len]) vane(1);
                translate([0, 0, clear_len - 0.01]) cylinder(d1 = bore, d2 = 0, h = bore/2);
            }
            translate([0, 0, clear_len + vane_len]) rotate(90) vane(-1);
        }
    }
}
module full() { shell(); vanes(); }

if (part == "section") difference() { full(); translate([-50, -100, -1]) cube([100, 100, 200]); }
else full();
