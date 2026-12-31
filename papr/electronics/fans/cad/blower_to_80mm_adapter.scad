// Blower outlet (35 x 24 mm inside, 38 x 29 mm outside) to 80 mm cylinder with a string groove near the lip.
// Spigot plugs into the outlet; collar sits flush with the outlet's outside so the joint can be taped.
// Print lip-down: the transition is at most 45 deg from vertical, so no supports.
$fn = 160;

// Spigot: slides INTO the blower outlet.
outlet_w  = 35;     // outlet inside width
outlet_h  = 24;     // outlet inside height
clearance = 0.2;    // per side
spigot_wall = 1.2;
spigot_len  = 6;
corner_r    = 0.5;

// Collar: butts against the outlet face, flush with the blower's outside so it can be taped.
outlet_od_w = 38;   // outlet outside width
outlet_od_h = 29;   // outlet outside height
collar_len  = 5;

// Transition: 45 deg on the short axis ((80 - 29) / 2 = 25.5 mm).
trans_len  = 26;
trans_wall = 2;     // horizontal wall thickness of the cone

// Cylinder
cyl_od   = 80;
cyl_wall = 3;       // thick enough to take the groove
cyl_len  = 8;       // 2 mm lip, 3 mm groove, 3 mm below

// Groove: semicircular, cut into the outside of the cylinder.
groove_d     = 3;
groove_edge_from_lip = 2;   // gap between lip and nearest edge of groove

lip_r = 1;          // fillet radius on inner and outer edges of the open lip

sp_w = outlet_w - 2*clearance;
sp_h = outlet_h - 2*clearance;
cyl_id = cyl_od - 2*cyl_wall;
z_collar = spigot_len;
z_trans = spigot_len + collar_len;
z_cyl   = z_trans + trans_len;
z_top   = z_cyl + cyl_len;
groove_z = z_top - groove_edge_from_lip - groove_d/2;

module rrect(w, h, r, t) {
    linear_extrude(t)
        offset(r) square([w - 2*r, h - 2*r], center = true);
}

module slab_circle(d, t) { cylinder(d = d, h = t); }

difference() {
    union() {
        // spigot
        rrect(sp_w, sp_h, corner_r, spigot_len);
        // collar
        translate([0, 0, z_collar]) rrect(outlet_od_w, outlet_od_h, corner_r, collar_len);
        // transition outer
        hull() {
            translate([0, 0, z_trans]) rrect(outlet_od_w, outlet_od_h, corner_r, 0.01);
            translate([0, 0, z_cyl - 0.01]) slab_circle(cyl_od, 0.01);
        }
        // cylinder
        translate([0, 0, z_cyl]) cylinder(d = cyl_od, h = cyl_len);
    }
    // spigot + collar bore
    translate([0, 0, -1])
        rrect(sp_w - 2*spigot_wall, sp_h - 2*spigot_wall, max(corner_r - spigot_wall, 0.01), z_trans + 1.01);
    // transition bore: thin cone, parallel to the outside
    hull() {
        translate([0, 0, z_trans]) rrect(outlet_od_w - 2*trans_wall, outlet_od_h - 2*trans_wall, 0.01, 0.01);
        translate([0, 0, z_cyl - 0.01]) slab_circle(cyl_od - 2*trans_wall, 0.02);
    }
    // cylinder bore
    translate([0, 0, z_cyl - 0.01]) cylinder(d = cyl_id, h = cyl_len + 1);
    // string groove
    translate([0, 0, groove_z])
        rotate_extrude() translate([cyl_od/2, 0]) circle(d = groove_d, $fn = 48);
    // lip fillets (outer and inner edge)
    rotate_extrude() {
        difference() {
            translate([cyl_od/2 - lip_r, z_top - lip_r]) square([lip_r + 1, lip_r + 1]);
            translate([cyl_od/2 - lip_r, z_top - lip_r]) circle(r = lip_r, $fn = 32);
        }
        difference() {
            translate([cyl_id/2 - 1, z_top - lip_r]) square([lip_r + 1, lip_r + 1]);
            translate([cyl_id/2 + lip_r, z_top - lip_r]) circle(r = lip_r, $fn = 32);
        }
    }
}
