"""Test coupons cut from the rev C (tall) case: small prints that check fits before the full parts."""
import cadquery as cq, os, zipfile
from cadquery import Solid, Vector as V
B = os.path.join(os.path.dirname(os.path.abspath(__file__)), "out", "brep")
O = os.path.join(os.path.dirname(os.path.abspath(__file__)), "coupons")
P = {n[:-5]: cq.Shape.importBrep(os.path.join(B, n)) for n in os.listdir(B) if n.endswith(".brep")}
def box(x0, x1, y0, y1, z0, z1): return Solid.makeBox(x1 - x0, y1 - y0, z1 - z0, V(x0, y0, z0))
def piece(part, *bx): return P[part].intersect(box(*bx))
C = {
 "1_keys":   [("top_plate", piece("top_plate", -48, -16, 43, 55, -33, 1)), ("keycaps_3_4", P["keycaps_3_4"])],
 "2_buttons":[("front_shell", piece("front_shell", -27, 5, 7, 28.5, -10, 1)), ("front_buttons", P["front_buttons"])],
 "3_dial":   [("dial_cup_right", P["dial_cup_right"]), ("dial_hood_right", P["dial_hood_right"]), ("knob_right", P["knob_right"]), ("hub_right", P["hub_right"])],
 "4_pack_fit": [("back_shell", piece("back_shell", -16, 31, -40, -2, -40, -24)), ("battery_pack", piece("battery_pack", -16, 31, -40, -2, -40, -24))],
 "5_dock_pocket": [("back_shell", piece("back_shell", 3, 31, -40, -34, -32, -13)), ("front_shell", piece("front_shell", 3, 31, -40, -34, -32, -13))],
 "6_tpu_corner": [("front_shell", piece("front_shell", 28, 56, -40, -29, -40, 2)), ("back_shell", piece("back_shell", 28, 56, -40, -29, -40, 2)),
                  ("tpu_bottom", piece("tpu_bottom", 28, 56, -43, -29, -40, 3))],
 "7_usb_port": [("front_shell", piece("front_shell", -1, 19, -40, -33, -14, 1)), ("tpu_bottom", piece("tpu_bottom", -1, 19, -42, -33, -14, 2))],
 "8_xlr": [("front_shell", piece("front_shell", -45, -12, -40, -27, -40, 2)), ("back_shell", piece("back_shell", -45, -12, -40, -27, -40, 2))],
 "11_top_fix": [("front_shell", piece("front_shell", 20, 31, 42, 52, -10, 2)), ("top_plate", piece("top_plate", 20, 31, 42, 53, -10, 2))],
 "12_end_screw": [("top_plate", piece("top_plate", 40, 53, 44, 53, -14, 0)), ("dial_hood_right", piece("dial_hood_right", 40, 53, 38, 53, -14, 0))],
 "10_belt_lock": [("back_shell", piece("back_shell", 12, 36, 4, 33, -40, -20)), ("belt_plate", piece("belt_plate", 12, 36, 4, 32, -45, -20))],
 "13_clip": [("belt_plate", piece("belt_plate", -17, 17, -18, 18, -50, -20)), ("belt_clip", P["belt_clip"])],
 "9_end_bumper": [("front_shell", piece("front_shell", -58, -42, 10, 22.5, -40, 2)), ("back_shell", piece("back_shell", -58, -42, 10, 22.5, -40, 2)),
                  ("tpu_bottom", piece("tpu_bottom", -58, -42, 10, 22.5, -40, 4)), ("dial_cup_left", piece("dial_cup_left", -58, -30.5, 17, 19.5, -40, 2))],
}
files = []
for name, parts in C.items():
    for pn, s in parts:
        f = os.path.join(O, f"{name}__{pn}.stl"); cq.exporters.export(cq.Workplane().add(s), f, tolerance=0.03, angularTolerance=0.1)
        if pn == "front_keypad":       # unrolled flat, as in the full part set
            import trimesh, numpy as np
            from geom import Z_AX, R_F
            m_ = trimesh.load(f); v_ = m_.vertices.copy(); dz_ = v_[:, 2] - Z_AX; r_ = np.hypot(v_[:, 0], dz_); r0_ = R_F - 2.0
            m_.vertices = np.column_stack([r0_ * np.arctan2(v_[:, 0], dz_), v_[:, 1], r_ - r0_]); m_.export(f)
        bb = s.BoundingBox(); files.append(f)
        print(f"{name:14s} {pn:15s} {bb.xlen:5.1f} x {bb.ylen:5.1f} x {bb.zlen:5.1f} mm  {s.Volume()/1000:5.1f} cm3  valid={s.isValid()}")
with zipfile.ZipFile(os.path.join(O, "beltpack_revC_test_coupons.zip"), "w", zipfile.ZIP_DEFLATED) as z:
    for f in files: z.write(f, os.path.basename(f))
    z.write(os.path.join(O, "README.md"), "README.md")
