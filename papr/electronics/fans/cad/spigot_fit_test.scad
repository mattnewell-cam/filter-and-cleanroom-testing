// Fit-test coupon for the small blower outlet: spigot on a thin flange the size of the
// outlet's outside (centred on the hole), so it checks both the spigot fit and whether
// the adapter's collar will sit flush.
// History: 34.6 x 23.6 loose; 35.6 x 24.6 "a tiny bit small" lengthways, right widthways.
// Outside measured off the 35.6 x 24.6 coupon's flange overhang: ~40.1 x 29.6, walls uneven
// (long sides ~3 and ~2 mm, short sides ~2 and ~1.5 mm), so a centred flange is within ~0.5 mm.
// Print flange-down, no supports.
$fn = 64;

spigot_w = 36.6;
spigot_h = 24.6;
spigot_len  = 5;
spigot_wall = 1.2;
corner_r    = 0.5;
// v3: v2's centred flange was ~1 mm short on one long side and ~0.5 mm over on the other,
// so the flange is 0.5 mm taller and shifted 0.75 mm towards the notched (+y) side.
flange_w = 40.1;
// v4: port walls on the long sides measured ~3.2 mm (+y, notched) and ~1.5 mm (-y).
// v4 confirmed a good fit, 16 Nov 2026.
wall_pos_y = 3.2;
wall_neg_y = 1.5;
flange_h = spigot_h + wall_pos_y + wall_neg_y;
flange_off_y = (wall_pos_y - wall_neg_y) / 2;
flange_t = 1.2;
notch_w = 2; notch_d = 0.8;   // marks the +y side: goes where the port's wall is thicker

module rrect(w, h, r, t) {
    linear_extrude(t) offset(r) square([w - 2*r, h - 2*r], center = true);
}

difference() {
    union() {
        difference() {
            translate([0, flange_off_y, 0]) rrect(flange_w, flange_h, corner_r, flange_t);
            translate([-notch_w/2, flange_off_y + flange_h/2 - notch_d, -1]) cube([notch_w, notch_d + 1, flange_t + 2]);
        }
        rrect(spigot_w, spigot_h, corner_r, flange_t + spigot_len);
    }
    translate([0, 0, -1]) rrect(spigot_w - 2*spigot_wall, spigot_h - 2*spigot_wall, 0.01, flange_t + spigot_len + 2);
}
