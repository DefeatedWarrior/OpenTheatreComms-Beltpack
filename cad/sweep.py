"""Insertion check (rev C): with the XLR and antennas fitted, the main PCB (and everything on it) is lifted LIFT mm, slid
straight in from the open back of the front half, then dropped onto its bosses. Reports front-half material in the way."""
import os, json
import cadquery as cq
OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "out")
LIFT = 2.5                                  # clears the USB-C, jack and lamp noses over the bottom wall
def load(n): return cq.Shape.importBrep(os.path.join(OUT, "brep", n + ".brep"))
info = json.load(open(os.path.join(OUT, "parts_final.json")))
obst = [load(n) for n in ("front_shell", "front_buttons", "xlr4", "xlr_pcb", "antenna", "antenna_b")]
import sys
movers = ["main_pcb", "standoff_H1"] + [p["name"] for p in info["main_parts"]]
if len(sys.argv) > 1: LIFT = float(sys.argv[1])
def sweep_z(s, dy):
    s = s.translate(cq.Vector(0, dy, 0)); bb = s.BoundingBox(); out = None
    for f in s.Faces():
        try:
            if f.normalAt().z < -0.99:                       # back-facing faces swept backwards cover the whole path
                e = cq.Solid.extrudeLinear(f, cq.Vector(0, 0, -70))
                out = e if out is None else out.fuse(e)
        except Exception: pass
    out = out.fuse(s) if out is not None else s
    # parts with curved faces (jack nose, lamp, round bodies): stepped copies back to z = -30, past every obstacle
    if any(f.geomType() != "PLANE" for f in s.Faces()):
        steps = int((bb.zmax + 30) / 0.5) + 1
        for k in range(1, steps + 1): out = out.fuse(s.translate(cq.Vector(0, 0, -0.5 * k)))
    return out
def sweep_y(s, dy):
    out = s
    for k in range(1, 11): out = out.fuse(s.translate(cq.Vector(0, dy * k / 10, 0)))
    return out
bad = 0
for n in movers:
    s = load(n)
    for stage, vol in (("slide in", sweep_z(s, LIFT)), ("drop", sweep_y(s, LIFT))):
        for o in obst:
            try: v = vol.intersect(o).Volume()
            except Exception as e: v = -1
            if abs(v) > 0.02:
                bad += 1; bb = vol.intersect(o).BoundingBox() if v > 0 else None
                print(f"BLOCKED {n:14} {stage:8} {v:8.2f} mm3", f"x {bb.xmin:.1f}..{bb.xmax:.1f} y {bb.ymin:.1f}..{bb.ymax:.1f} z {bb.zmin:.1f}..{bb.zmax:.1f}" if bb else "")
print("INSERTION:", "clear" if not bad else f"{bad} blocked")
