"""OpenTheatreComms beltpack - case rev C: the main PCB slides straight in, full-length encoder shafts, bigger buttons,
no thin bands or knife edges at the dial ends, and every part prints without supports.
(rev B: matched to the v1 PCBs as ordered.)

Frame: x across the pack (ends at +-52.5), y up (top face at +38.5), z out from the hip (front face at z=0, back ~-30).
Everything else (shell shape, dial geometry, front recess) is the approved concept v16.
"""
import sys, os, math, json, time
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from geom import *

OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "out")
os.makedirs(OUT, exist_ok=True)
t0 = time.time()
def log(*a): print(f"[{time.time() - t0:6.1f}s]", *a, flush=True)

def fz(x, off=0.0): return front_z(abs(x), off)
def bz(x, off=0.0): return back_z(abs(x), off)
def N(y): return y - HT                      # flat-top frame n from y
def clip(s): return W_(s).intersect(B0)

# ---------------------------------------------------------------- stack-up
Y_TOP = HT - T               # 49.3  top plate underside / shell split (tall pass: +13)
Y_CAP = HT - CAP_H           # 44.5  TPU cap edge
R_SPLIT = R_B + D0 / 2       # rev C: 415, through the dial axes. The front half ends at the widest point of the round ends, so the main PCB slides straight in
TP0, TP1 = 31.6 + EXTRA, 33.2 + EXTRA     # top PCB (1.6): 44.6..46.2
SW_H = 2.5                   # C&K PTS815 height
GL_Y0 = TP1 + 1.5            # OLED glass on 1.5 mm foam spacer -> 34.7..36.1
GL_T = 1.4
AA_V = 13.65                 # OLED active-area centre, mm back from the front
GL_V0, GL_V1 = 4.0, 27.0     # glass 23.0 deep: 2.3 border at the front, 6.0 FPC border at the back (verify)
OLED_ACT = (0.0, AA_V, 29.42, 14.7)
ENC_W, ENC_D, ENC_H, ENC_L = 11.7, 12.0, 4.5, 24.5   # Alps EC11N1520402 (datasheet drawing 6, L1 = 20 type): 4.5 body, shaft 24.5 from the mounting face, uncut
ENC_FLAT, ENC_FLAT_L, ENC_LB = 4.5, 7.0, 10.0   # LB: bushing length from the mounting face
#                     # D-flat: 4.5 across, the last 7 mm of the shaft
ENC_Y0 = TP0 - ENC_H         # 25.1 body bottom
SHAFT_Y0 = TP0 - ENC_L       # 7.1 shaft tip (uncut)
MZ1, MZ0 = -8.2, -9.8        # main PCB front / back faces
REC_DEPTH, REC_COVE = 2.0, 1.8
REC_TOP, REC_W = 24.9, 54.0; REC_BOT = REC_TOP - 16.5      # fixed: the front switches are on the PCB at y 17.4. Sealing pass: 1.5 mm lower, for the overlay's rim
FB_Y = REC_TOP - 7.5
FBTN = [("Back", -18.0, "round"), ("Function", 0.0, "pill"), ("Menu", 18.0, "round")]
FB_D, FB_PW, FB_YC = 11.0, 16.0, FB_Y - 1.0   # rev C: round Back/Menu 11 mm (was 9), Function pill 16 x 11 (was 20 x 8); 1 mm low to clear boss H3
PWR_W, PWR_D = 9.0, 6.5                                # rev C: power button, a 9 x 6.5 stadium (was 5 mm round)
END_CUT = 30.5          # rev C: beyond |x| = 30.5 the case is open round the dial from y 18.3 up; the band above it is part of the top plate
WIN_Y0 = 20.1           # bottom of the dial opening = top of the end wall (cup pass: 1.8 mm higher, a lip over the cup's floor)
CUP_Y0, CUP_T = 18.3, 1.0    # dial cup floor 18.3..19.3 (dial bottom 19.9), its edge in a groove round the end wall
DIAL_STEM, STEM_R, STEM_CLR = 1.4, 4.5, 0.25   # bearing pass: hub stem below the dial, its radius, and its clearance in the cup's collar
CUP_SLOT_R = 14.4            # the groove: r 14.4 round the dial axis, 18.15..19.45, 45 deg ceiling (the floor is r 14.2)
HOOD_Y0 = DY1 + 0.4     # dial hood (screwed under the top PCB) from here up, 0.4 over the dial; the encoder body sits in its floor
TOP_FIX = [(sx * 25.5, side) for sx in (-1, 1) for side in ("f", "b")]   # top plate fixings, front and back walls (between the key link and the PCB bosses)
TF_Y = 47.9          # enclosed pass: the top plate is held by M2 x 6 pan heads going in sideways through the front and back walls
                     # (under the TPU cap's side band) into lugs under the plate. Nothing near the chamfered, TPU-covered top edge,
                     # and the screws pull each wall onto the plate, so the halves can't spread apart at the top.
TF_LUG = (5.0, 3.3)  # lug width (x) and how far it reaches in from the wall (an M2 x 5 bites 3.2 mm)
# rev C talk keys: rounded rectangles (u0, u1, v0, v1) round the original PTS815 positions
KEYCAP = [(-43.0, -32.4, 7.5, 25.0), (-30.4, -18.4, 8.6, 23.4), (18.4, 30.4, 8.6, 23.4), (32.4, 43.0, 7.5, 25.0)]   # bounding boxes
KEY_N = 3.2              # rev C: squircle keys (superellipse exponent), not rectangles
def squircle(w, h, z0, z1, cx=0.0, cy=0.0, n=KEY_N, grow=0.0):
    a, b = w / 2 + grow, h / 2 + grow; pts = []
    for k in range(72):
        t = 2 * math.pi * k / 72; c, s_ = math.cos(t), math.sin(t)
        pts.append((cx + a * math.copysign(abs(c) ** (2 / n), c), cy + b * math.copysign(abs(s_) ** (2 / n), s_)))
    return cq.Workplane("XY").spline(pts, periodic=True).close().extrude(abs(z1 - z0)).translate((0, 0, min(z0, z1)))
# rev C: Neutrik A-series NC4MAH (right-angle PCB mount), rear-mounted through the bottom wall. Data from Neutrik's NC*MAH/MAV
# drawings and the KiCad NC4MAH footprint: 25 x 25 square front 7.5 deep behind the panel, narrower body to 19.5 deep, 2.7 mm
# round nose through a 22 mm hole, one 2.9 mm self-tapping screw through the panel into an ear on the 19.8 x 19.8 diagonal.
# Its axis is 12.5 mm above its carrier PCB, which stands upright on the end side of it.
XLR_X = -27.0; XLR_Z = -16.3
XLR_SQ, XLR_SQD, XLR_DEPTH, XLR_NOSE = 25.0, 7.5, 19.5, 2.7
XLR_HOLE_D = 22.3                                  # 22 mm cut-out + print allowance
XLR_EARS = [(XLR_X + 9.9, XLR_Z + 9.9), (XLR_X - 9.9, XLR_Z + 9.9)]   # screw holes at both front corners, so either ear diagonal lands in the front half (one screw holds it)
XLR_PCB_X = XLR_X - 12.5                           # carrier PCB top face (the connector side)
XLR_PCB = (XLR_PCB_X - 1.6, XLR_PCB_X, -H / 2 + T + 0.2, -15.6, XLR_Z - 11.8, XLR_Z + 11.8)
USB_X, USB_Z = 9.0, MZ1 + 3.16 / 2
USB_HOLE = (10.0, 4.4, 2.19)       # tall pass: 0.7 mm bigger each way (was 9.3 x 3.7, too snug round the 8.4 x 2.6 plug shell)
USB_OVM = (13.4, 7.8, 3.3)         # pocket for the cable overmold, so the plug seats fully (tall pass: +0.6)
TRRS_X, TRRS_Z = 22.0, MZ1 + 2.5
PWR_X, PWR_Z = -3.0, MZ1 + 1.75
LAMP_X, LAMP_Z = 32.0, MZ1 + 2.0
PACK_WIRE_X = (2.2, 9.0, 21.8)     # pack pass: the pad board's plated wire holes (red BAT+, NTC, black BAT-), at y -15
PACK = (-13.4, 28.6, -33.3, 18.1, -13.8)          # x0, x1, y0, y1, front face z. rev C: cell stood on end (40 wide, 50 tall), clear of the XLR and the right encoder shaft
PK_CLR = 0.3
# rev C drop pass: the front, ends and bottom grow 0.6 mm outward (walls 2.8 there; the inside, top face and back are
# unchanged), TPU bumpers wrap the round ends, a tongue-and-groove runs along the joint between the halves, the top TPU rim
# stands above the keycaps, and the screw bosses get gussets.
SKIN = 0.6
BUMP_X = 35.5            # TPU end bumpers cover |x| >= this (the round end plus 2 mm of the flats)
TOP_RIM = 2.4            # top TPU rim height above the top face (keycap tops are 1.6 above it)
# sealing / lock pass
OVL_T = 0.6              # TPU button overlay: sheet thickness over the button tops
TOPFIX_INS = (1.6, 2.6)  # top plate screws: M2 x 3 heat-set inserts (3.2 mm hole), boss radius (centred on the inner wall face)
BLOCK = (20.5, 25.0)     # belt plate lock: M3 x 6 thumb screw through the plate into an M3 x 4 insert in the back shell
def end_back_seat(x):    # z of a flat screw-head seat on the back of a round end (the surface slopes there)
    d = min(abs(x) + 2.1 - XE, 14.9)
    return DZ - math.sqrt(15.0 ** 2 - d ** 2) + 0.3 if abs(x) > XE else None
END_NOTCH = [(sx * (DX + 13.6 * math.cos(math.radians(50))), DZ + sz * 13.6 * math.sin(math.radians(50))) for sx in (-1, 1) for sz in (1, -1)]   # the top PCB's end notches (r 2.9)
END_R = 12.0      # enclosed pass: the end screws 1.6 mm in from the notch centres (still inside the notches), so the plate's counterbore
                  # has 1.5 mm of PETG outside it instead of breaking out at the edge
END_SCREWS = [(sx * (DX + END_R * math.cos(math.radians(50))), DZ + sz * END_R * math.sin(math.radians(50))) for sx in (-1, 1) for sz in (1, -1)]
TOP_PCB_HOLES = [(sx * 20.0, z) for sx in (-1, 1) for z in (-6.0, -25.5)]
H3_RIB_X = -10.0         # tall pass: H3's support rib, between the Back button's flange (to x -11.7) and the Function pill's (from -8.8)
def _h3_shelf():
    cx_, cy_, r_ = -6.0, 25.5, 2.5; c_ = cy_ - cx_ - r_ * math.sqrt(2)     # 45 deg line y = x + c tangent under the boss
    xl = H3_RIB_X - 0.6
    return [(xl, xl + c_), (cx_ + r_ / math.sqrt(2), cy_ - r_ / math.sqrt(2)), (cx_, cy_), (xl, cy_)]
H3_SHELF = _h3_shelf()
MAIN_HOLES = {"H1": (-30.0, -9.0), "H2": (38.0, 12.0), "H3": (-6.0, 25.5), "H4": (38.0, -32.5), "H5": (-10.0, -32.5)}
BACK_SCREWS = {"S2": (44.2, -33.0), "S4": (-46.0, -31.5)}   # fit pass: S3 and the H1 standoff gone (a printed post presses on H1)
CLAMPS = [(sx * 15.5, 36.3) for sx in (-1, 1)]   # fit pass: back-to-front clamp screws high up, beside the dial cups (under the top PCB's J1)
CLAMP_ZJ = -10.0   # where a clamp's back tube meets its front boss: just behind the main PCB, so the front boss is short
STATUS = [(sx * 45.8, DZ) for sx in (-1, 1)]       # top PCB D5 / D6
RAIL_X = 10.0      # (old short top rails, replaced in the belt pass)
PK_BACK = 2.0      # belt pass: the pack stands 2 mm proud of the case back (room for a 14 mm cell); the belt plate covers it
BP_IN, BP_OUT = 1.75, 5.5   # belt plate from 1.75 mm (clear of the 1.6 mm TPU bands) to 5.5 mm behind the case back
RAILS = [(-21.0, -31.3, 31.0), (31.5, -31.3, 18.0)]   # full-length T rails (x, y0, y1): clear of the battery opening and the right dial window
CLIP_HOLES = [(0.0, -7.95), (0.0, 7.95)]             # belt clip: the 2-hole holster standard, 5/8" (15.9 mm) apart, M4 inserts
MAIN_PTS = [(-13.0, -36.0), (41.0, -36.0), (41.0, 16.0), (21.0, 16.0), (21.0, 28.5), (-21.0, 28.5),
            (-21.0, 16.0), (-46.5, 16.0), (-46.5, -14.3), (-13.0, -14.3)]

PARTS = []
def add(name, shape, rgb, group, label, desc="", printed=False, explode=(0, 0, 0), price=None, src=None):
    PARTS.append(dict(name=name, shape=solid(shape), rgb=rgb, group=group, label=label, desc=desc,
                      printed=printed, explode=list(explode), price=price, src=src))

CASE = (0.19, 0.21, 0.24); TPU = (0.93, 0.68, 0.10); CAP = (0.33, 0.36, 0.40); BLACK = (0.07, 0.07, 0.08)
GLASS = (0.04, 0.05, 0.07); PLATE = (0.13, 0.14, 0.16); SILVER = (0.78, 0.79, 0.81); PIPE = (0.85, 0.95, 0.88)
PCB = (0.05, 0.36, 0.20); GOLD = (0.85, 0.68, 0.25); WHITE = (0.92, 0.92, 0.90); DIAL = (0.12, 0.12, 0.13)
CELL = (0.16, 0.32, 0.62); FLEX = (0.80, 0.50, 0.15); NICKEL = (0.62, 0.63, 0.64); HUB = (0.42, 0.44, 0.47)

def ob_y(w, d, r, x, z, y0, y1):
    """Rounded rectangle w (x) by d (z), extruded along y."""
    return W_(rrect(w, d, min(y0, y1), max(y0, y1), r)).rotate((0, 0, 0), (1, 0, 0), -90).translate((x, 0, z))

# ================================================================= shell
log("shell")
def body_ch(i):
    b_ = plan_solid(i).intersect(box(-W, W, -H / 2 + i, HT - i, -120, 20))
    for sel in (">Y", "<Y"):
        for rt in (EDGE_R, EDGE_R * 0.7, EDGE_R * 0.5):
            try: b_ = b_.faces(sel).edges().chamfer(rt); break
            except Exception: continue
        else: print("chamfer skipped", sel)
    return b_
def _edged(i, y0, y1, r_top, r_bot, kind):
    b_ = W_(plan_solid(i)).intersect(box(-W, W, y0, y1, -120, 20))
    for sel, r in ((">Y", r_top), ("<Y", r_bot)):
        for rt in (r, r * 0.8, r * 0.6, r * 0.4):
            try: b_ = (b_.faces(sel).edges().chamfer(rt) if kind == "chamfer" else b_.faces(sel).edges().fillet(rt)); break
            except Exception: continue
        else: print("edge skipped", sel, i, kind)
    return b_
def outer(s, bg, kind, top=None, grow=None):
    """Outer body grown s mm on the front, ends and bottom, bg mm on the back, s - SKIN (or to y = top) on the top.
    grow: chamfer legs = the shell's own legs + grow (a 45 deg chamfer offset evenly by t needs grow = t(2 - sqrt 2))."""
    yt = HT + s - SKIN if top is None else top
    rt = EDGE_R + (s - SKIN if grow is None else grow); rb = EDGE_R + (s if grow is None else SKIN + grow); rbb = EDGE_R + (bg if grow is None else grow)
    b_ = _edged(-s, -H / 2 - s, yt, rt, rb, kind)
    if s - bg > 1e-6:      # the back face stays put: swap in the body grown only bg there
        b_ = b_.cut(axis_cyl(R_B - bg)).union(_edged(-bg, -H / 2 - bg, yt, rt, rbb, kind).intersect(axis_cyl(R_B - bg + 3.0)))
    return b_
B0 = outer(SKIN, 0.0, "chamfer")      # 45 deg chamfers print without supports; the TPU caps cover them
CAV = plan_solid(T).intersect(box(-W, W, -H / 2 + T, Y_TOP, -120, 20))
for rt in (1.3, 0.9, 0.5):
    try: CAV = CAV.faces("<Y").edges().fillet(rt); break
    except Exception: continue
# rev C: no knob well wall or floor inside the case: they overhung the main PCB's path and needed supports.
# The encoder shaft is the dial's axle, so nothing has to carry the dial from below.
keep = []
rec_back = W_(rrect(REC_W + 2 * T, REC_TOP - REC_BOT + 2 * T, -14, 5, 6.0 + T, 0, (REC_TOP + REC_BOT) / 2)) \
    .intersect(arc_shell(R_F - REC_DEPTH - T, R_F))
try: rec_back = rec_back.faces("<Z").edges().chamfer(REC_DEPTH - 0.05)     # print pass: its edges slope 45 deg (the bottom one was a flat ledge)
except Exception as e: print("rec_back chamfer skipped", e)
for k in keep: CAV = CAV.cut(k)
CAV = CAV.cut(rec_back)
shell = W_(B0).cut(CAV)

# --- top face (flat-top frame)
for u0, u1, v0, v1 in KEYCAP:
    shell = shell.cut(to_slope(squircle(u1 - u0, v1 - v0, -T - 1, 2, (u0 + u1) / 2, (v0 + v1) / 2, grow=0.3)))
au, av, aw, ah = OLED_ACT
shell = shell.cut(to_slope(rrect(aw + 1.6, ah + 1.6, -T - 1, 2, 2.0, au, av))).cut(to_slope(rrect(aw + 3.4, ah + 3.4, -0.5, 2, 3.0, au, av)))
for x, z in STATUS:
    shell = shell.cut(cylY(x, z, 1.3, Y_TOP - 1, HT + 2))
# --- front: ribs, name band, recess, buttons
MARK, BAND_HW, BAND_Y0, BAND_Y1, MARGIN = "OpenTheatreComms", 34.0, -27.0, -19.0, 1.2
probe = cq.Workplane("XY").text(MARK, 10.0, 1.0, font="DejaVu Sans", kind="bold", halign="center", valign="center").val().BoundingBox()
MARK_SIZE = 10.0 * min((2 * BAND_HW - 2 * MARGIN - 1.0) / (probe.xmax - probe.xmin), (BAND_Y1 - BAND_Y0 - 2 * MARGIN) / (probe.ymax - probe.ymin))
mark = cq.Workplane("XY").text(MARK, MARK_SIZE, 10.0, font="DejaVu Sans", kind="bold", halign="center", valign="center")
mb = mark.val().BoundingBox(); dy = (BAND_Y0 + BAND_Y1) / 2 - (mb.ymin + mb.ymax) / 2
for k in range(-10, 11):
    x = k * 3.6; zc = fz(abs(x) + 0.7) - 0.7
    if abs(x) <= BAND_HW + 0.7:
        shell = shell.cut(box(x - 0.7, x + 0.7, -H / 2 + 7, BAND_Y0 - 1.0, zc, 2)).cut(box(x - 0.7, x + 0.7, BAND_Y1 + 1.0, HT - 7, zc, 2))
    else:
        shell = shell.cut(box(x - 0.7, x + 0.7, -H / 2 + 7, HT - 7, zc, 2))
shell = shell.cut(W_(mark.val().translate(V(0, dy, -5.0))).intersect(arc_shell(R_F - 0.6, R_F + 10)))
rec = W_(rrect(REC_W, REC_TOP - REC_BOT, -12, 5, 6.0, 0, (REC_TOP + REC_BOT) / 2)).intersect(arc_shell(R_F - REC_DEPTH, R_F + 10))
try: rec = rec.faces("<Z").edges().fillet(REC_COVE)
except Exception as e: print("cove skipped", e)
# print pass: the recess's top wall slopes out at 45 deg, in 0.2 mm steps, so the shell prints it with no ceiling. Across the
# straight top and round the corners to where they're 45 deg themselves; the keypad follows it.
x45 = REC_W / 2 - 6.0 + 6.0 * math.sqrt(0.5); y45 = REC_TOP - 6.0 + 6.0 * math.sqrt(0.5)
# A true 45 deg slope swept round the case axis (stacked 0.2 mm slabs broke the boolean and lost half the front engraving).
r_fl_ = R_F - REC_DEPTH; r_out_ = R_F + 3.0
prof = cq.Workplane("XY").polyline([(r_fl_, y45), (r_out_, y45), (r_out_, REC_TOP + (r_out_ - r_fl_)), (r_fl_, REC_TOP)]).close()
stairs = prof.revolve(8.0, (0, 0, 0), (0, 1, 0)).rotate((0, 0, 0), (0, 1, 0), -94.0).translate((0, 0, Z_AX)).intersect(box(-x45, x45, y45 - 1, REC_TOP + 5, -40, 20))
shell = shell.cut(rec).cut(stairs)      # stairs: the 45 deg top wall
for nm, x, kind in FBTN:
    zc = fz(x) - REC_DEPTH
    shell = shell.cut(rrect(FB_PW + 0.6, FB_D + 0.6, zc - 4, zc + 1, FB_D / 2 + 0.29, x, FB_YC) if kind == "pill" else cylZ(x, FB_YC, FB_D / 2 + 0.3, zc - 4, zc + 1))
# --- dial ends (rev C): beyond |x| = END_CUT the case is open round the dial from y 18.3 up to the TPU cap. The front and back
# walls stop in square ends (no knife edges where a cone grazed them), bottom corners rounded, top corners chamfered 45 deg
# so the shells print without supports. The band above the dial (y 31.5..36.3) goes to the top plate.
def end_opening(sx):
    xo = sx * (W / 2 + 8); xi = sx * END_CUT; r = 3.0; c = 3.0
    # battery pass: the inner bottom corner is a 45 deg gusset (was an r3 round), so the back wall over the battery opening
    # joins the side through 6 mm of wall, not 1.6. It stops at BUMP_X, where the TPU bumper's lip sits on the sill, and
    # clears the dial by 0.7 mm or more.
    g0, g1 = 7.0, BUMP_X - END_CUT
    pts = [(xi, WIN_Y0 + g0), (xi, Y_CAP - c), (xi + sx * c, Y_CAP), (xo, Y_CAP), (xo, WIN_Y0), (sx * BUMP_X, WIN_Y0), (sx * BUMP_X, WIN_Y0 + g0 - g1)]
    return cq.Workplane("XY").polyline(pts).close().extrude(160).translate((0, 0, -120))
for sx in (-1, 1):
    cx = sx * DX
    shell = shell.cut(end_opening(sx))
    shell = shell.cut(Solid.makeCone(DR_BOT + 0.6, DR_TOP + 0.6, DH + 0.6, V(cx, DY0 - 0.6, DZ), V(0, 1, 0)))   # dial clearance inside
    shell = shell.cut(cylY(cx, DZ, DR_TOP + 0.6, DY1, Y_CAP + 0.01))
# --- bottom face
shell = shell.cut(cylY(XLR_X, XLR_Z, XLR_HOLE_D / 2, -H / 2 - 1, -H / 2 + T + 1))
for x, z in XLR_EARS: shell = shell.cut(cylY(x, z, 1.6, -H / 2 - 1, -H / 2 + T + 0.5))
# pocket for the connector's 25 mm square front and the foot of its carrier board (the walls are 25.6 apart there)
shell = shell.cut(ob_y(XLR_SQ + 0.5, XLR_SQ + 0.5, 1.2, XLR_X, XLR_Z, -H / 2 + T - 0.01, -H / 2 + T + XLR_SQD + 0.3))
shell = shell.cut(box(XLR_PCB[0] - 0.3, XLR_PCB[1], -H / 2 + T - 0.01, -H / 2 + T + XLR_SQD + 0.3, XLR_PCB[4] - 0.3, XLR_PCB[5] + 0.3))
shell = shell.cut(ob_y(USB_HOLE[0], USB_HOLE[1], USB_HOLE[2], USB_X, USB_Z, -H / 2 - 1, -H / 2 + T + 0.5))
shell = shell.cut(ob_y(USB_OVM[0], USB_OVM[1], USB_OVM[2], USB_X, USB_Z, -H / 2 - 1, -37.3))       # overmold pocket: the plug face meets the receptacle mouth
shell = shell.cut(cylY(TRRS_X, TRRS_Z, 3.2, -H / 2 - 1, -H / 2 + T + 0.5))
shell = shell.cut(ob_y(PWR_W + 0.8, PWR_D + 0.8, (PWR_D + 0.8) / 2 - 0.01, PWR_X, PWR_Z, -H / 2 - 1, -H / 2 + T + 0.5)).cut(ob_y(PWR_W + 2.5, PWR_D + 2.5, (PWR_D + 2.5) / 2 - 0.01, PWR_X, PWR_Z, -37.0, -H / 2 + T + 0.3))   # flange counterbore
shell = shell.cut(cylY(LAMP_X, LAMP_Z, 1.65, -H / 2 - 1, -H / 2 + T + 0.5))
# --- dock contact board (rev B): lies in a pocket on the inside of the bottom wall, pads out through four windows.
# Dock pass: the board is turned the way its own design has it (socket mouth toward the main board, pads 8.6 mm behind
# that edge) and sits 6 mm further back and 8.5 mm left, entirely in the back half: its pads are behind the joint, its
# socket's plug clears J12 (beside it, not nose to nose), and the cable makes a flat U-turn between the two.
DOCK = (6.0, 28.0, -27.5, -16.5)                   # x0, x1, z0 (back), z1 (front, socket edge)
DOCK_Y0 = -H / 2 + T - 1.0                         # pocket floor: 1.2 mm skin under the board
DOCK_PADS = [(11.0, "VBUS"), (15.0, "D-"), (19.0, "D+"), (23.0, "GND")]; DOCK_PZ = DOCK[3] - 8.6
shell = shell.cut(box(DOCK[0] - 0.2, DOCK[1] + 0.2, DOCK_Y0, -H / 2 + T + 0.5, DOCK[2] - 0.2, DOCK[3] + 0.2))
for x, _ in DOCK_PADS: shell = shell.cut(cylY(x, DOCK_PZ, 1.7, -H / 2 - 1, DOCK_Y0 + 0.1))
# --- battery opening (pack is the back face there)
px0, px1, py0, py1, pz = PACK
pack_clear = box(px0 - PK_CLR, px1 + PK_CLR, py0 - PK_CLR, py1 + PK_CLR, pz + PK_CLR, -60)
PK_RIB_X = (9.0, 24.5)      # push-in pass: the pack's dock-board ribs
PK_BUMP = [(x_ - sxb * 0.45, (py0 + py1) / 2, bz(x_, T / 2)) for x_, sxb in ((px0, -1), (px1, 1))]   # side detent bumps
shell = shell.cut(pack_clear)
log("shell done")

# ================================================================= split
bands = W_(box(END_CUT, W, Y_CAP, Y_TOP + 0.01, -120, 20)).union(box(-W, -END_CUT, Y_CAP, Y_TOP + 0.01, -120, 20))
top_plate = shell.intersect(box(-W, W, Y_TOP, H, -120, 20))      # the band over each dial is now the dial hood's rim
rest = shell.intersect(box(-W, W, -H, Y_TOP, -120, 20)).cut(bands)
# tall pass: the split is the R_SPLIT cylinder down to the bottom wall's inner face, then a 45 deg cone through the bottom wall
# (two analytic cones), so the front half takes the lower half of the bottom wall and the back half the upper: no grooves to
# support there. Every boss is trimmed by the same solid.
yb_s, yi_s = -H / 2 - SKIN, -H / 2 + T; ym_s = (yb_s + yi_s) / 2
SPLIT = W_(axis_cyl(R_SPLIT, yi_s, HT + 8)).union(Solid.makeCone(R_SPLIT, R_SPLIT + (yi_s - ym_s), yi_s - ym_s, V(0, ym_s, Z_AX), V(0, 1, 0)))
SPLIT = SPLIT.union(Solid.makeCone(R_SPLIT - 3.0, R_SPLIT, 3.0, V(0, ym_s - 3.0, Z_AX), V(0, 1, 0)))
back_shell = rest.intersect(SPLIT)
front_shell = rest.cut(SPLIT)
# B: tongue and groove along the joint (the bottom wall and both round ends): a 1.0 x 1.5 mm tongue in the middle of the
# 2.8 mm wall on the front half, in a 1.4 x 1.7 mm groove in the back half. Not through the dock and XLR pockets.
def wall_band(d0, d1):
    a = W_(plan_solid(d0 - SKIN)).intersect(box(-W, W, -H / 2 - SKIN + d0, H, -120, 20))
    return a.cut(W_(plan_solid(d1 - SKIN)).intersect(box(-W, W, -H / 2 - SKIN + d1, H, -120, 20)))
tg_skip = W_(box(DOCK[0] - 2.0, DOCK[1] + 2.0, -H, -H / 2 + T + 1, -120, 20)).union(box(XLR_X - 15.0, XLR_X + 15.0, -H, -H / 2 + T + 1, -120, 20))
# tall pass: the bottom wall's joint is a 45 deg scarf instead (the front half takes the lower half of the wall, the back half
# the upper), so neither half needs support in a groove; tongue, groove and seal cord stay up the round ends only.
Y_SCARF = -35.0
tg_skip = tg_skip.union(box(-W, W, -H, Y_SCARF, -120, 20))
tongue_j = wall_band(0.9, 1.9).intersect(W_(axis_cyl(R_SPLIT)).cut(axis_cyl(R_SPLIT - 1.5))).intersect(back_shell).cut(tg_skip)
groove_j = wall_band(0.7, 2.1).intersect(W_(axis_cyl(R_SPLIT + 0.5)).cut(axis_cyl(R_SPLIT - 2.7))).cut(tg_skip)   # 2.7 deep: room for the seal cord
# cup pass: a groove round the inside of each end wall, just under its top, takes the dial cup's floor edge. The cup drops into
# the front half's groove and the back half closes over it, so it is captured instead of loose. 45 deg ceiling: no support.
CUP_SLOT = None
for sx in (-1, 1):
    sl = W_(cylY(sx * DX, DZ, CUP_SLOT_R, CUP_Y0 - 0.15, CUP_Y0 + CUP_T + 0.15)).union(
        Solid.makeCone(CUP_SLOT_R, CUP_SLOT_R - 1.2, 1.2, V(sx * DX, CUP_Y0 + CUP_T + 0.15 - 0.001, DZ), V(0, 1, 0)))
    sl = sl.intersect(box(sx * END_CUT, sx * (W + 5), CUP_Y0 - 1, WIN_Y0 + 1, -120, 20))
    CUP_SLOT = sl if CUP_SLOT is None else CUP_SLOT.union(sl)
seal_j = groove_j.intersect(wall_band(0.95, 1.85)).intersect(W_(axis_cyl(R_SPLIT - 1.45)).cut(axis_cyl(R_SPLIT - 2.65))).intersect(back_shell)
back_shell = back_shell.cut(groove_j)
front_shell = front_shell.union(tongue_j)
front_shell = front_shell.cut(CUP_SLOT); back_shell = back_shell.cut(CUP_SLOT); seal_j = seal_j.cut(CUP_SLOT)
log("split done")

# --- top plate: tongue, PCB bosses, fixing screws (rev C: four M2 screws under the TPU cap band into the front and back walls)
def zsplit(x): return Z_AX + math.sqrt(R_SPLIT ** 2 - x ** 2)
def topfix_z(x, side): return fz(x) - T if side == "f" else bz(x, T)      # the inner wall face (also used by the top PCB ledges)
def topfix_c(x, side): return topfix_z(x, side) + (-0.8 if side == "f" else 0.8)   # fit pass: screw centre 0.8 mm in from the wall face, so the hole is fully in PETG
tongue = W_(plan_solid(T + 0.15)).intersect(box(-W, W, Y_TOP - 1.8, Y_TOP + 0.01, -120, 20)).cut(plan_solid(T + 1.15))
tongue = tongue.cut(box(-W, -END_CUT + 0.5, Y_TOP - 3, Y_TOP + 1, -120, 20)).cut(box(END_CUT - 0.5, W, Y_TOP - 3, Y_TOP + 1, -120, 20))   # ends: the band is the plate's own
tongue = tongue.cut(box(-GW / 2 - 1.0, GW / 2 + 1.0, Y_TOP - 3, Y_TOP + 1, -40, -20))      # clear the OLED glass and FPC at the back
top_plate = top_plate.union(tongue)
for x, z in TOP_PCB_HOLES:
    top_plate = top_plate.union(cylY(x, z, 2.2, TP1, Y_TOP + 0.3)).cut(cylY(x, z, 0.8, TP1 - 1, Y_TOP + 1.2))
for (x, z), (xs, zs_) in zip(END_NOTCH, END_SCREWS):      # tall pass: a pad round each end notch bears on the top PCB, so the end screws clamp the board between
    # the plate and the hood's floor instead of bending its ends up toward the plate (it flexed as the screws were tightened)
    pad = W_(cylY(x, z, 4.4, TP1, Y_TOP + 0.3)).cut(cylY(x, z, 3.1, TP1 - 1, Y_TOP + 1)).intersect(plan_solid(3.0))   # inside the hood's rim
    pad = pad.cut(box(-44.4, 44.4, TP1 - 1, Y_TOP + 1, -26.2, -6.3))      # clear of the big keys' flanges
    pad = pad.cut(cylY(xs, zs_, 3.0, TP1 - 1, Y_TOP + 1))                 # clear of the screw pillar
    top_plate = top_plate.union(pad)
END_PIL = (2.8, TP1 + 0.1)   # enclosed pass: pillar radius and bottom: the end screws' heads sit down here, 0.8 mm above the
for x, z in END_SCREWS:      # pillar's bottom, wrapped in the pillar and the hood round it, well below the chamfered TPU-covered edge
    top_plate = top_plate.union(W_(cylY(x, z, END_PIL[0], END_PIL[1], Y_TOP + 0.3)).intersect(B0))
    top_plate = top_plate.cut(cylY(x, z, 1.15, END_PIL[1] - 1, HT + 2)).cut(cylY(x, z, 2.05, END_PIL[1] + 0.8, HT + 3))
    top_plate = top_plate.cut(W_(box(-44.2, 44.2, 48.5, Y_TOP, -26.2, -6.3)).intersect(cylY(x, z, END_PIL[0] + 0.5, 40, 60)))   # above the head: clear of the big keys' flange corners
# fit pass: a light baffle under the plate round each status LED's pipe, down to the top PCB, so the status colours don't
# bleed into the talk keys (or the key LEDs into the pipes)
for x, z in STATUS:
    top_plate = top_plate.union(W_(cylY(x, z, 1.9, TP1 + 0.05, Y_TOP + 0.3)).cut(cylY(x, z, 1.3, TP1 - 1, Y_TOP + 1)))
# rev C: four L-shaped lugs under the plate locate the OLED glass square under its window (clear of the key flanges and the tail)
for su in (-1, 1):
    for vv, sv in ((GL_V0, -1), (GL_V1, 1)):
        cu, cv = su * (GW / 2 + 0.15), vv + sv * 0.15
        lug = W_(box(cu, cu + su * 0.8, cv - sv * 3.5, cv + sv * 0.8, N(GL_Y0 + 0.4), N(Y_TOP) + 0.01)).union(box(cu + su * 0.8, cu - su * 3.5, cv, cv + sv * 0.8, N(GL_Y0 + 0.4), N(Y_TOP) + 0.01))
        top_plate = top_plate.union(to_slope(lug))
for x, sd in TOP_FIX:      # enclosed pass: a lug under the plate against each wall takes a sideways M2 self-tapper through the wall
    zi = topfix_z(x, sd); sg = -1 if sd == "f" else 1           # inner wall face; sg points into the case
    za, zb_ = zi + sg * 0.3, zi + sg * (0.3 + TF_LUG[1])
    lug = W_(box(x - TF_LUG[0] / 2, x + TF_LUG[0] / 2, TP1 + 0.25, Y_TOP + 0.3, min(za, zb_), max(za, zb_)))
    top_plate = top_plate.union(lug).cut(cylZ(x, TF_Y, 0.8, min(za, zb_) - 1, max(za, zb_) + 1))     # pilot right through
# --- shell halves: bosses
def teardropZ(x, y, r, z0, z1):
    """Horizontal boss along Z with a 45 deg keel underneath, so it prints without support."""
    k = r / math.sqrt(2)
    keel = cq.Workplane("XY").polyline([(x - k, y - k), (x + k, y - k), (x, y - r * math.sqrt(2))]).close().extrude(abs(z1 - z0)).translate((0, 0, min(z0, z1)))
    return W_(cylZ(x, y, r, z0, z1)).union(keel)
def keelZ(x, y, r, z_wall, z_free, w=1.6):
    """Print pass 2: a 45 deg gusset under a horizontal boss's keel, from low on the wall up to the boss's free end, so the
    printer works out from the wall instead of starting the keel tip in mid-air."""
    yt = y - r * math.sqrt(2) + 0.5; L = abs(z_free - z_wall) + 0.5
    g = cq.Workplane("YZ").polyline([(yt, z_wall), (yt, z_free), (yt - L, z_wall)]).close().extrude(w / 2, both=True)
    return g.translate((x, 0, 0))
def web_to_floor(x, y, r, z0, z1, w=1.6):
    """A vertical web from a boss's keel down to the floor (for bosses that run along just above it)."""
    return box(x - w / 2, x + w / 2, -H / 2 + T - 0.5, y - r * math.sqrt(2) + 0.5, min(z0, z1), max(z0, z1))
def fs_add(s):
    global front_shell
    front_shell = front_shell.union(W_(s).intersect(B0).cut(SPLIT).cut(pack_clear))
def bs_add(s):
    global back_shell
    back_shell = back_shell.union(W_(s).intersect(B0).intersect(SPLIT).cut(axis_cyl(R_B + 0.01)).cut(pack_clear))
# tall pass: short ledges on the front and back walls carry the top PCB's long edges from below (0.05 under it), so it can't
# bow down between the plate's bosses; 45 deg underneath, so they print without support.
TOP_LEDGES = [(x, "f") for x in (-19.0, -7.0, 7.0, 19.0)] + [(x, "b") for x in (-21.0, 21.0)]
for x, sd in TOP_LEDGES:
    zw = topfix_z(x, sd); sg = -1 if sd == "f" else 1; P_ = 1.9; yt = TP0 - 0.05
    sec = cq.Workplane("YZ").polyline([(yt, zw - sg * 0.5), (yt, zw + sg * P_), (yt - P_ - 0.5, zw - sg * 0.5)]).close().extrude(3.0, both=True).translate((x, 0, 0))
    (fs_add if sd == "f" else bs_add)(sec)
bx_, by_ = BLOCK; bzi = bz(bx_) + T      # belt plate lock: boss inside the back wall for an M3 x 4 insert, pressed in from outside
bs_add(teardropZ(bx_, by_, 3.7, bzi - 0.5, bzi + 2.7))                 # short: the right dial cup is just past its end
bs_add(keelZ(bx_, by_, 3.7, bzi - 0.3, bzi + 2.7))
back_shell = back_shell.cut(cylZ(bx_, by_, 2.1, bz(bx_) - 1, bz(bx_) + 4.5))      # blind: M3 x 4 insert, M3 x 6 screw
def finsZ(x, y, r, z_w, z_tip, L=2.5, t=1.2, frac=0.7, angs=(45, 135, 225, 315)):
    """F: gussets round a boss along Z, from the wall at z_w toward z_tip; the 45 deg planes print without support."""
    dz = z_tip - z_w; sw = -1 if dz > 0 else 1; out = None
    for a in angs:
        f = cq.Workplane("XZ").polyline([(r - 0.4, 0.6 * sw), (r + L, 0.6 * sw), (r + L, 0.0), (r - 0.4, frac * dz)]).close().extrude(t / 2, both=True)
        f = f.rotate((0, 0, 0), (0, 0, 1), a).translate((x, y, z_w))
        out = f if out is None else out.union(f)
    return out
for nm, (x, y) in MAIN_HOLES.items():
    z_in = fz(x, -REC_DEPTH - T) if (abs(x) < REC_W / 2 + T and REC_BOT - T < y < REC_TOP + T) else fz(x) - T
    fs_add(teardropZ(x, y, 2.5, MZ1, z_in + 0.8))
    fs_add(finsZ(x, y, 2.5, z_in, MZ1, angs=(45, 135) if nm == "H3" else (45, 135, 225, 315)))     # H3: the Function button is just below
    if nm != "H3": fs_add(keelZ(x, y, 2.5, z_in, MZ1))
    else:      # tall pass: the slicer bridged support over the Function button under H3. Now the boss sits on a 45 deg shelf that
               # rises from a rib on the wall just left of the button hole, so every layer has something under it.
        h3z0, h3z1 = MZ1, z_in + 0.8
        fs_add(cq.Workplane("XY").polyline(H3_SHELF).close().extrude(h3z1 - h3z0).translate((0, 0, h3z0)))
        yt_ = H3_SHELF[0][1] + 1.4; L_ = abs(h3z1 - h3z0) + 0.5
        fs_add(cq.Workplane("YZ").polyline([(yt_, z_in), (yt_, h3z0), (yt_ - L_, z_in)]).close().extrude(0.6, both=True).translate((H3_RIB_X, 0, 0)))
    front_shell = front_shell.cut(cylZ(x, y, 0.85, MZ1 - 0.1, MZ1 + 4.5)).cut(Solid.makeCone(1.25, 0.85, 0.4, V(x, y, MZ1 - 0.001), V(0, 0, 1)))   # tall pass: M2 self-tapping straight into the PETG (1.7 mm pilot), no insert
# back-half screws S1, S2, S4 into heat-set inserts in front-half bosses that start at the split face
for nm in ("S2", "S4"):
    x, y = BACK_SCREWS[nm]; zs = zsplit(x)
    zf = (fz(x, -REC_DEPTH - T) + 0.8) if (abs(x) < REC_W / 2 + T and REC_BOT - T < y < REC_TOP + T) else fz(x) - T + 0.8
    fs_add(teardropZ(x, y, 2.6, zs - 0.01, zf)); fs_add(web_to_floor(x, y, 2.6, zs, zf))         # web: the boss runs just above the floor
    front_shell = front_shell.cut(cylZ(x, y, 1.6, zs - 0.1, zs + 4.0))
    bs_add(teardropZ(x, y, 2.6, bz(x, T - 0.01), zs + 0.01))                 # back-half tube to the split face
    bs_add(web_to_floor(x, y, 2.6, bz(x, T + 2.0), zs))
# fit pass: two clamp screws high up hold the halves together near the dials: an M2 insert in a front boss at the split
# face, and a back tube with the screw head sunk deep in it (2 mm floor at the split), so an M2 x 6 reaches.
# The joint is 5 mm in front of the shell split (just behind the main PCB) so the front boss is short and its 45 deg gusset
# clears the top of the main PCB; the back tube reaches forward past the split to meet it.
for x, y in CLAMPS:
    zf = fz(x) - T + 0.8
    fs_add(teardropZ(x, y, 2.6, CLAMP_ZJ, zf)); fs_add(keelZ(x, y, 2.6, zf - 0.8, CLAMP_ZJ))
    front_shell = front_shell.cut(cylZ(x, y, 1.6, CLAMP_ZJ - 0.1, CLAMP_ZJ + 4.0))
log("front shell done")

# --- back shell: screw holes, belt rails, latch dimple
for x, y in CLAMPS:
    zw = bz(x, T - 0.01)
    kl = W_(keelZ(x, y, 3.5, bz(x, T + 0.3), CLAMP_ZJ - 0.05)).intersect(box(-W, W, PACK[3] + 2.6, H, -120, 20))   # stops just above the battery opening and the pack hook
    part = W_(teardropZ(x, y, 3.5, zw, CLAMP_ZJ - 0.05)).union(kl)
    back_shell = back_shell.union(W_(part).intersect(B0).cut(axis_cyl(R_B + 0.01)), clean=False)    # past the split, on purpose
    back_shell = back_shell.cut(cylZ(x, y, 1.15, -50, 0), clean=False).cut(cylZ(x, y, 2.1, -50, CLAMP_ZJ - 2.0), clean=False)     # head sunk to 2 mm from the joint: M2 x 6
# fit pass: a printed post presses the main PCB down round H1's screw head (replaces the M2 x 18 standoff and S3)
# (the XLR is right under it, so a gusset can't reach: the post is its own part, a tube printed upright, pushed onto a
# 2.5 mm stub on the back wall)
hx, hy = MAIN_HOLES["H1"]
bs_add(cylZ(hx, hy, 2.15, bz(hx, T - 0.01), bz(hx, T) + 2.5))
for nm, (x, y) in BACK_SCREWS.items():
    seat = end_back_seat(x) if nm in ("S2", "S4") else None
    back_shell = back_shell.cut(cylZ(x, y, 1.15, -50, 0)).cut(cylZ(x, y, 2.1, -50, seat if seat is not None else bz(x) + 1.3))
for x, y0, y1 in RAILS:       # belt pass: full-length T rails the belt plate slides up onto (stem 3 wide to 2 mm out, cap 5 wide 1 mm)
    zb = bz(x)
    rail = W_(box(x - 1.5, x + 1.5, y0, y1, zb - 2.0, zb + 0.4)).union(box(x - 2.5, x + 2.5, y0, y1, zb - 3.0, zb - 2.0))
    rail = rail.cut(W_(box(x - 3, x + 3, y1 - 2.0, y1 + 1, zb - 3.2, zb - 1.9)).cut(Solid.makeCone(3.2, 0.01, 2.0, V(x, y1 - 2.0, zb - 2.0), V(0, 1, 0))))   # lead-in at the top end
    back_shell = back_shell.union(rail)
log("back shell done")
# (done last: unions after these cuts failed)
for x in PK_RIB_X:          # push-in pass: notches under the battery opening for the pack's dock ribs to pass
    back_shell = back_shell.cut(box(x - 1.0, x + 1.0, DOCK_Y0 + 0.65, PACK[2], -60, bz(x, T) + 0.6), clean=False)
for xc, yc, zc in PK_BUMP:  # dimples for the pack's side bumps
    back_shell = back_shell.cut(Solid.makeSphere(1.15, V(xc, yc, zc)), clean=False)
# finger scoop under the opening's bottom edge (under the belt plate), to pull the pack out by its bottom edge
_sx0, _sx1 = 0.0, 16.0
back_shell = back_shell.cut(W_(Solid.makeCylinder(2.2, _sx1 - _sx0, V(_sx0, PACK[2] - PK_CLR, bz(8.0, -SKIN)), V(1, 0, 0))), clean=False)
for x, sd in TOP_FIX:      # enclosed pass: clearance hole through the wall at TF_Y, pan head in a 1.3 mm counterbore on the outside
    if sd == "f":
        front_shell = front_shell.cut(cylZ(x, TF_Y, 1.15, fz(x) - T - 1, 5), clean=False).cut(cylZ(x, TF_Y, 2.05, fz(x) + SKIN - 1.3, 5), clean=False)   # clean=False: the unify step wrecked these
    else:
        back_shell = back_shell.cut(cylZ(x, TF_Y, 1.15, -60, bz(x, T) + 1), clean=False).cut(cylZ(x, TF_Y, 2.05, -60, bz(x, -SKIN) + 1.3), clean=False)
def biggest(w):
    sol = W_(w).val().Solids()
    if len(sol) > 1: print("dropped slivers:", [round(x.Volume(), 2) for x in sorted(sol, key=lambda x: x.Volume())[:-1]])
    return W_(max(sol, key=lambda x: x.Volume()))
front_shell = biggest(front_shell); back_shell = biggest(back_shell)
_eng = W_(front_shell).val().intersect(Solid.makeBox(25, 6, 3, V(5, -26, -1.5))).Volume()
print("front engraving check (should be well under 252):", round(_eng, 1)); assert _eng < 240, "front engraving lost"
for nm_, w_ in (("front_shell", front_shell), ("back_shell", back_shell)): print(nm_, "valid", W_(w_).val().isValid())

add("front_shell", front_shell, CASE, "Enclosure", "Front shell", "PETG. Front half: ribbed front, the front halves of the round ends (split through the dial axes, so the main PCB slides straight in), bottom front. Holds the main PCB on 5 heat-set M2 inserts and 3 more for the back half.", True, (0, 0, 34))
add("joint_seal", seal_j, (0.85, 0.3, 0.25), "Enclosure", "Joint seal",
    "1 mm silicone cord pressed into the groove along the joint (bottom and both ends); the front half's tongue squeezes it. Not printed.", False, (0, 0, -30))
add("back_shell", back_shell, CASE, "Enclosure", "Back shell", "PETG. Back half: the hip side, the back halves of the round ends and bottom, the battery opening and two dovetail rails for the belt plate. 4 x M2 screws into the front half.", True, (0, 0, -30))
add("top_plate", top_plate, CASE, "Enclosure", "Top plate", "Carries the keycaps, OLED and top PCB as one module, and the band over each dial. 4 x M2 countersunk screws under the TPU cap band.", True, (0, 52, 0))

# ================================================================= TPU caps
log("tpu")
# rev C print fix: the caps' outer edges are 45 deg chamfers parallel to the shell's (were rounds, which left steep overhangs
# right at the bed when the caps print open side up); 1.6 mm thick all round
G = outer(SKIN + BAND, BAND, "chamfer", grow=BAND * (2 - math.sqrt(2))); ring = W_(G).cut(B0)
G_top = outer(SKIN + BAND, BAND, "chamfer", top=HT + TOP_RIM, grow=BAND * (2 - math.sqrt(2)))      # D: the top cap's rim stands 0.8 mm above the keycaps
for name, sgn in (("tpu_top", 1), ("tpu_bottom", -1)):
    zone = box(-W, W, HT - CAP_H, HT + TOP_RIM + 0.01, -120, 20) if sgn > 0 else box(-W, W, -(H / 2 - CAP_H), -(H / 2 + SKIN + BAND + 0.01), -120, 20)
    cap = (W_(G_top).cut(B0) if sgn > 0 else ring).intersect(zone).cut(W_(plan_solid(3.5 if sgn > 0 else 5.0)).intersect((box(-W, W, HT - 0.5, HT + 6, -120, 20) if sgn > 0 else box(-W, W, -(H / 2 - 0.5), -(H / 2 + 6), -120, 20))))
    if sgn < 0:
        cap = cap.cut(cylY(XLR_X, XLR_Z, XLR_HOLE_D / 2 + 0.6, -H, -H / 2 + 1))
        for x, z in XLR_EARS: cap = cap.cut(cylY(x, z, 3.4, -H, -H / 2 + 1))      # screw-head access
        cap = cap.cut(ob_y(USB_OVM[0] + 0.2, USB_OVM[1] + 0.2, USB_OVM[2] + 0.1, USB_X, USB_Z, -H, -H / 2 + 1)).cut(cylY(TRRS_X, TRRS_Z, 3.6, -H, -H / 2 + 1))
        cap = cap.cut(ob_y(PWR_W + 1.8, PWR_D + 1.8, (PWR_D + 1.8) / 2 - 0.01, PWR_X, PWR_Z, -H, -H / 2 + 1)).cut(cylY(LAMP_X, LAMP_Z, 2.0, -H, -H / 2 + 1))
        # sealing pass: a TPU flap closes the USB-C opening; its plug pushes into the overmold pocket, a thin strip hinges it to the lip
        yb = -(H / 2 + SKIN + BAND)
        fl_ = W_(ob_y(USB_OVM[0] - 0.3, USB_OVM[1] - 0.3, USB_OVM[2] - 0.15, USB_X, USB_Z, yb, -H / 2 - SKIN - 0.05))
        fl_ = fl_.union(ob_y(USB_OVM[0] - 0.15, USB_OVM[1] - 0.15, USB_OVM[2] - 0.08, USB_X, USB_Z, -H / 2 - SKIN - 0.1, -37.6))
        fl_ = fl_.cut(box(USB_X - 2.0, USB_X + 2.0, yb - 0.01, yb + 0.6, USB_Z - USB_OVM[1] / 2, USB_Z - USB_OVM[1] / 2 + 1.0))   # nail notch
        cap = cap.union(fl_).union(box(USB_X - 3.0, USB_X + 3.0, yb, yb + 0.5, USB_Z + USB_OVM[1] / 2 - 0.4, USB_Z + USB_OVM[1] / 2 + 0.6))   # hinge
        # A: bumpers up both round ends, joined to the bottom cap, each hooked over the sill of the dial opening by a lip
        for sx in (-1, 1):
            xr = (sx * BUMP_X, sx * (W + 5))
            cap = cap.union(ring.intersect(box(*xr, -(H / 2 - CAP_H) - 0.01, WIN_Y0 + 1.0, -120, 20)))
            cap = cap.union(W_(B0).cut(plan_solid(1.2 - SKIN)).intersect(box(*xr, WIN_Y0, WIN_Y0 + 1.0, -120, 20)))
    if sgn < 0: cap = cap.cut(pack_clear)     # belt pass: the pack stands 2 mm proud of the back, through the bottom band
    add(name, cap, TPU, "Enclosure", "TPU top cap" if sgn > 0 else "TPU bottom cap",
        "TPU 95A in the department colour; stretches over the top 7 mm and hides the top screws. Its rim stands 0.8 mm above the keycaps, so a face-down drop lands on TPU." if sgn > 0 else
        "TPU 95A bumper: the bottom band plus a bumper up each round end, hooked over the sill of the dial opening; cut round the XLR nose, its screw heads and the bottom openings, with a hinged flap that plugs the USB-C opening.", True, (0, 72 if sgn > 0 else -50, 0))

# ================================================================= knobs (TPU tyre on a PETG hub)
for sx, side in ((-1, "left"), (1, "right")):
    cx = sx * DX
    tyre = W_(Solid.makeCone(DR_BOT, DR_TOP, DH, V(cx, DY0, DZ), V(0, 1, 0)))
    for k in range(36):
        a = 2 * math.pi * k / 36; ca, sa = math.cos(a), math.sin(a)
        p0 = V(cx + DR_BOT * ca, DY0, DZ + DR_BOT * sa); p1 = V(cx + DR_TOP * ca, DY1, DZ + DR_TOP * sa)
        d_ = p1 - p0; tyre = tyre.cut(Solid.makeCylinder(0.75, d_.Length + 2, p0 - d_.normalized() * 1.0, d_.normalized()))
    tyre = tyre.cut(cylY(cx, DZ, 9.8, DY0 + 1.0, DY1 + 1)).cut(cylY(cx, DZ, 4.7, DY0 - 1, DY0 + 1.1))
    add(f"knob_{side}", tyre, DIAL, "Controls", f"{side.capitalize()} dial tyre",
        "TPU 95A truncated cone, 20 mm tall (tall pass: was 11.4), 30 mm across the top, 36 grip flutes. Hollow: the encoder's bushing and the round part of its shaft sit inside it; its top is 0.2 mm under the encoder body.", True, (sx * 34, 0, 0))
    # tall pass: the EC11N's shaft is 6 mm with a D-flat (4.5 mm across) on its last 7 mm, below a 7 mm M7 bushing 10 mm long.
    # With the case 13 mm taller the shaft tip is at y 20.1, 0.2 mm inside the dial's bottom face, so the hub sits on the D-flat:
    # a D-bore 6.9 mm long (the whole flat), open at the bottom so the shaft can go right through.
    # bearing pass: the hub's stem goes on 1.4 mm below the dial, into a collar in the cup floor (0.25 mm clear), so a knock on
    # the dial goes into the cup and the case instead of the encoder shaft and the top PCB's solder joints
    HUB_Y0, HUB_Y1 = DY0 - DIAL_STEM, SHAFT_Y0 + ENC_FLAT_L - 0.1
    hub = W_(cylY(cx, DZ, 9.8, DY0 + 1.0, HUB_Y1)).union(cylY(cx, DZ, STEM_R, HUB_Y0, DY0 + 1.05))
    bore = W_(cylY(cx, DZ, 3.1, HUB_Y0 - 1, HUB_Y1 + 1)).cut(box(cx + (ENC_FLAT - 3.0) + 0.08, cx + 4, HUB_Y0 - 2, HUB_Y1 + 2, DZ - 4, DZ + 4))
    hub = hub.cut(bore)
    hub = hub.cut(Solid.makeCone(3.1, 3.6, 0.5, V(cx, HUB_Y1 - 0.5 + 0.001, DZ), V(0, 1, 0)))      # lead-in at the top, where the shaft enters
    for k in range(6):      # lighten / let it flex a touch round the bore: six pockets from the top
        a = math.radians(30 + 60 * k)
        hub = hub.cut(cylY(cx + 6.8 * math.cos(a), DZ + 6.8 * math.sin(a), 1.4, DY0 + 2.2, HUB_Y1 + 1))
    add(f"hub_{side}", hub, HUB, "Controls", f"{side.capitalize()} dial hub",
        "PETG insert bonded into the tyre. Its stem runs 1.4 mm below the dial in a collar in the dial cup (0.25 mm clear), so knocks go into the case, not the encoder. Pushes up onto the encoder shaft's D-flat: 6.2 mm D-bore, 4.68 mm across the flat, 6.9 mm long (the whole flat). Print on its big flat end (bore vertical) so the D is accurate.", True, (sx * 34, -14, 0))

# ================================================================= dial hoods (rev C)
# Replaces rev C's thin band over each dial: an L-section part (floor over the dial + rim round the end) screwed to the top PCB
# through its end notches, clamped by the top plate's end screws. Pockets for the top PCB's underside parts; the encoder
# body passes through. Prints floor-down with no supports.
TOPB = [(175.5, 106.0, 5.3, 5.3), (172.4, 109.4, 3.3, 1.5), (172.6, 111.0, 3.3, 1.5), (177.4, 109.8, 3.3, 1.5)]   # top PCB underside parts by the right dial (KiCad x, y, w, h)
for sx, side in ((-1, "left"), (1, "right")):
    cx = sx * DX
    endreg = box(sx * END_CUT, sx * (W + 5), HOOD_Y0, Y_TOP, -120, 20)
    rim = W_(plan_solid(-SKIN)).cut(plan_solid(2.8)).intersect(endreg)
    fl_end = W_(plan_solid(-SKIN)).intersect(box(sx * END_CUT, sx * (W + 5), HOOD_Y0, TP0 - 0.05, -120, 20))
    fl_in = W_(cylY(cx, DZ, 17.2, HOOD_Y0, TP0 - 0.05)).intersect(plan_solid(T + 0.2))
    hd = rim.union(fl_end).union(fl_in)
    for x, z in END_SCREWS:
        if x * sx > 0: hd = hd.union(W_(cylY(x, z, 2.2, HOOD_Y0, TP1 + 0.05)).intersect(plan_solid(0)))
    hd = hd.cut(W_(rrect(15.3, 16.1, HOOD_Y0 - 1, TP0 + 1, 2.0, cx, 15.9)).rotate((0, 0, 0), (1, 0, 0), -90).translate((0, 0, 0)))   # encoder body + lugs
    for x, z in END_SCREWS:
        if x * sx > 0: hd = hd.cut(cylY(x, z, 0.8, HOOD_Y0 - 1, Y_TOP + 1)).cut(cylY(x, z, END_PIL[0] + 0.15, END_PIL[1] - 0.05, Y_TOP + 1))   # room for the plate's pillar
    if sx > 0:
        for kx, ky, w, h in TOPB:
            hd = hd.cut(box(kx - 150 - w / 2 - 0.3, kx - 150 + w / 2 + 0.3, TP0 - 1.2, TP0 + 1, ky - 120 - h / 2 - 0.3, ky - 120 + h / 2 + 0.3))
    pcbzone = W_(plan_solid(2.6 - 0.2)).intersect(box(-W, W, TP0 - 0.05, TP1 + 0.2, -120, 20))
    for x, z in END_NOTCH: pcbzone = pcbzone.cut(cylY(x, z, 2.9 - 0.2, TP0 - 1, TP1 + 1))         # the board's end notches: keep the boss whole there
    hd = hd.cut(pcbzone)                                                                        # top PCB
    hd = hd.intersect(B0).cut(front_shell).cut(back_shell)                                      # inside the chamfers under the TPU cap; clear of the wall ends
    add(f"dial_hood_{side}", hd, CASE, "Enclosure", f"{side.capitalize()} dial hood",
        "PETG. Covers the dial from above and forms the end of the case between the dial and the TPU cap; screwed under the top PCB through its end notches by the top plate's two end screws. Print floor-down.", True, (sx * 20, 30, 0))

# ================================================================= dial cups (rev C)
# A printed cup at each end closes the case round the dial: floor under it (its edge in a groove round the end wall, cup pass), a 15 deg wall
# round its inside, trimmed to the shell's inner walls. It drops in after the main PCB and is held down by the top PCB.
# Prints floor-down with no supports. Keeps the boards out of sight and fingers out.
CAVC = W_(plan_solid(T + 0.2)).intersect(box(-W, W, -H, Y_TOP, -120, 20))
for sx, side in ((-1, "left"), (1, "right")):
    cx = sx * DX
    CT = HOOD_Y0 - 0.2                                                                       # cup wall top, under the hood floor
    r0, r1 = DR_BOT + 0.6, DR_TOP + 0.6 + (CT - DY1) * math.tan(math.radians(DIAL_TAPER))
    outer = Solid.makeCone(r0 + 1.6, r1 + 1.6, CT - CUP_Y0, V(cx, CUP_Y0, DZ), V(0, 1, 0))
    inner = Solid.makeCone(r0 - (DY0 - CUP_Y0 - CUP_T) * math.tan(math.radians(DIAL_TAPER)), r1, CT - CUP_Y0 - CUP_T, V(cx, CUP_Y0 + CUP_T, DZ), V(0, 1, 0))
    c = W_(outer).cut(inner).union(cylY(cx, DZ, 14.2, CUP_Y0, CUP_Y0 + CUP_T))
    # bearing pass: a collar round the hub's stem (0.25 mm clear), up to 0.15 mm under the dial, through the floor
    c = c.intersect(CAVC.union(W_(cylY(cx, DZ, 14.2, CUP_Y0 - 0.01, CUP_Y0 + CUP_T)).intersect(box(sx * END_CUT, sx * W, CUP_Y0 - 1, CUP_Y0 + 2, -120, 20))))
    c = c.cut(box(sx * END_CUT, sx * (W + 5), CUP_Y0 + CUP_T, H, -120, 20))                # open to the outside at the window
    c = c.cut(W_(shell).cut(CUP_SLOT))                                                     # trimmed to the shell, except its edge in the end wall's groove
    c = c.union(W_(cylY(cx, DZ, STEM_R + STEM_CLR + 1.6, CUP_Y0 + 0.5, DY0 - 0.15))).cut(cylY(cx, DZ, STEM_R + STEM_CLR, CUP_Y0 - 1, DY0 + 1))
    # enclosed pass: L / R debossed 0.5 mm into the underside of the floor (hidden in the case; reads from below)
    c = c.cut(cq.Workplane("XZ", origin=(cx - sx * 9.0, CUP_Y0, DZ)).text("L" if sx < 0 else "R", 6.0, -0.5, combine=False, halign="center", valign="center", font="DejaVu Sans", kind="bold"))
    add(f"dial_cup_{side}", c, CASE, "Enclosure", f"{side.capitalize()} dial cup",
        "PETG. Encloses the dial's inner side and bottom, so no board shows round the dial. Its floor edge sits in a groove round the inside of the end wall, captured when the case halves close, with the dial hood just above. Print floor-down.", True, (sx * 20, 8, 0))

# ================================================================= keys, buttons, light pipes
KEYCAPS_ = {}; NUMS_ = {}
for i, (u, kw, kd) in enumerate(KEYS):
    u0, u1, v0, v1 = KEYCAP[i]; uc, vc, ww, dd = (u0 + u1) / 2, (v0 + v1) / 2, u1 - u0, v1 - v0
    cap = squircle(ww, dd, -T, 1.6, uc, vc)
    try: cap = cap.faces(">Z").edges().fillet(1.5)
    except Exception: cap = cap.faces(">Z").edges().fillet(1.0)
    fl = squircle(ww, dd, N(TP1 + SW_H), -T, uc, vc, grow=0.8)
    for bx, bz_ in TOP_PCB_HOLES: fl = fl.cut(cylZ(bx, -bz_, 2.6, -10, 5))         # flange notches round the top PCB bosses
    cap = cap.union(fl)
    # translucency pass: no engraving. The numeral is a separate 0.5 mm raised part, about 9 mm tall, printed in an opaque
    # filament on top of the translucent cap (a filament change at its first layer, or a second AMS slot), so it stays
    # readable as a dark figure on the lit key and on the unlit one.
    lab = len(KEYS) - i          # buttons pass: 1-2-3-4 left to right as worn (from behind, +x is on the left); was 4-3-2-1
    KEYCAPS_[i] = cap
    num = text_solid(str(lab), 12.0 if kw > 12 else 13.0, 0.5).rotate((0, 0, 0), (0, 0, 1), 180).translate((uc, vc, 1.6))
    NUMS_[i] = num      # numerals pass: part of the keycap now (filament change at the cap's top, 4.4 mm up)
# Front buttons (buttons pass): three separate PETG buttons again, each floating in its own hole with a flange behind the
# wall, so each moves on its own and clicks its PTS815 directly (the one-piece TPU keypad was too stiff). Tops 1.1 mm below the
# front surface, with an engraved symbol, sized for a 0.4 mm nozzle (strokes 1.0 mm, 0.6 mm deep): Back an arrow, Function
# "FN", Menu three bars. Printed top face down, the engraving needs no support.
SYM_D = 0.6
SYM_FLOOR_H = 4.2       # all three engraving floors on one layer, 4.2 mm above the part's flat back (21 layers of 0.2), so one
                        # colour change there colours every symbol on an AMS. Round buttons 0.57 mm deep, FN 0.95
def btn_symbol(nm, x, y, z1):
    zc_ = ZB + SYM_FLOOR_H
    if nm == "Back":       # left-pointing arrow (left as you face the front)
        tri = cq.Workplane("XY").polyline([(x - 3.6, y), (x - 0.7, y + 2.6), (x - 0.7, y - 2.6)]).close().extrude(SYM_D + 1).translate((0, 0, zc_))
        return W_(tri).union(box(x - 1.0, x + 3.2, y - 0.55, y + 0.55, zc_, z1 + 1))
    if nm == "Menu":       # three bars
        out = None
        for dy in (-2.0, 0.0, 2.0):
            b2 = W_(rrect(5.6, 1.0, zc_, z1 + 1, 0.45, x, y + dy)); out = b2 if out is None else out.union(b2)
        return out
    return text_solid("FN", 5.6, SYM_D + 1).translate((x, y, zc_))
# Button tree (tree pass): the three front buttons are one PETG part, joined button to button by a single squiggly link,
# like a moulded button strip: Back ~ Function ~ Menu. Each button floats in its own hole on its flange and moves on its own;
# the S-shaped links (0.9 mm wide, 0.5 mm thick) flex out of plane for the press (about 0.2 N extra) but hold the round
# buttons square to the pill in plane, so they can't spin. The part is held between the recess wall (flanges in front) and the
# switches (behind), as the separate buttons were. Its back is one flat plane just above the switches, so it prints back-down
# with nothing overhanging: each button's back has a nub on its switch's plunger, in a shallow pocket, instead of a stem.
ZB = MZ1 + SW_H + 0.05                    # flat back of the whole part, 0.05 above the PTS815 tops
R_PLAT = R_F - REC_DEPTH - T - 0.05       # front of the flanges: 0.05 behind the wall's inner face
LW, LT, LAMP = 0.9, 0.5, 1.0              # link width, thickness, squiggle amplitude
fl_r = FB_D / 2 + 0.8                     # flange radius (round) / half-height (pill)
def flange_plan(x, kind):
    return (rrect(FB_PW + 1.6, FB_D + 1.6, ZB - 1, 6, fl_r - 0.01, x, FB_YC) if kind == "pill" else W_(cylZ(x, FB_YC, fl_r, ZB - 1, 6)))
def squiggle(p0, p1, amp=LAMP, n=48, z0=None):
    """One S-shaped link from p0 to p1 (a full sine period across the gap), as a flat strip LW wide on the part's back plane."""
    (x0, y0), (x1, y1) = p0, p1; dx, dy = x1 - x0, y1 - y0; L = math.hypot(dx, dy); ux, uy = dx / L, dy / L; nx, ny = -uy, ux
    pts = []
    for k in range(n + 1):
        t = k / n; o = amp * math.sin(2 * math.pi * t)
        pts.append((x0 + dx * t + nx * o, y0 + dy * t + ny * o))
    left, right = [], []
    for k, (px, py) in enumerate(pts):
        qx, qy = pts[min(k + 1, n)]; rx, ry = pts[max(k - 1, 0)]; tx, ty = qx - rx, qy - ry; tl = math.hypot(tx, ty)
        left.append((px - ty / tl * LW / 2, py + tx / tl * LW / 2)); right.append((px + ty / tl * LW / 2, py - tx / tl * LW / 2))
    return cq.Workplane("XY").polyline(left + right[::-1]).close().extrude(LT).translate((0, 0, ZB if z0 is None else z0))
tree = None
for nm, x, kind in FBTN:
    zf = fz(x) - REC_DEPTH; z1 = zf + 1.5; zi = fz(x, -REC_DEPTH - T)
    cap = rrect(FB_PW, FB_D, zi - 0.5, z1, FB_D / 2 - 0.01, x, FB_YC) if kind == "pill" else W_(cylZ(x, FB_YC, FB_D / 2, zi - 0.5, z1))
    try: cap = cap.faces(">Z").edges().fillet(0.8)
    except Exception as e: print("button fillet skipped", nm, e)
    cap = cap.cut(btn_symbol(nm, x, FB_YC, z1))
    fl = W_(flange_plan(x, kind)).intersect(box(-W, W, -H, H, ZB, 20)).intersect(axis_cyl(R_PLAT))
    fl = fl.cut(W_(box(x - 2.4, x + 2.4, FB_Y - 1.9, FB_Y + 1.9, ZB - 1, ZB + 0.4)).cut(cylZ(x, FB_Y, 0.7, ZB - 2, ZB + 1)))   # pocket over the switch, nub on its plunger
    b_ = cap.union(fl); tree = b_ if tree is None else tree.union(b_)
# links: from each round button's flange to the pill's flange end, 3.9 mm above centre, 0.4 mm into each
ly = FB_YC - 3.9                          # where the gap between flanges is about 5 mm; keeps 0.5 mm clear of both flanges (tall pass: below centre, clear of H3's shelf)
for sx in (-1, 1):
    xr = sx * 18.0 - sx * math.sqrt(fl_r ** 2 - (ly - FB_YC) ** 2)     # round flange edge facing the pill
    xp = sx * (FB_PW / 2 - FB_D / 2) + sx * math.sqrt(fl_r ** 2 - (ly - FB_YC) ** 2)    # pill flange edge at that height
    tree = tree.union(squiggle((xr + sx * 0.4, ly), (xp - sx * 0.4, ly)))
_h3c = cq.Workplane("XY").polyline(H3_SHELF).close().extrude(30).translate((0.85, -0.85, MZ1 - 10))   # fit pass: 1.2 mm clear of H3's shelf (0.4 had to be cut away)
tree = tree.cut(_h3c).cut(_h3c.translate((-1.7, 0, 0)))
add("front_buttons", tree, CAP, "Controls", "Front buttons",
    "PETG, one part: Back (arrow), Function (FN) and Menu (three bars), joined button to button by one squiggly link each side, so each moves on its own and the round ones can't spin. Held between the recess wall and the switches. Print it back down.", True, (0, 0, 46))
# tall pass: talk keys joined in two pairs (1+2, 3+4) by one squiggly link each, at the flange plane in front of the gap
# between them (where both squircle flanges round away), so they stop rattling but each still clicks on its own.
KEY_LINK_V = 8.0
for (ia, ib), sx, nm_ in (((0, 1), -1, "3_4"), ((3, 2), 1, "1_2")):
    pr = KEYCAPS_[ia].union(KEYCAPS_[ib]).union(NUMS_[ia]).union(NUMS_[ib])
    pr = pr.union(squiggle((sx * 33.6, KEY_LINK_V), (sx * 27.0, KEY_LINK_V), amp=0.8, z0=N(TP1 + SW_H)))
    add(f"keycaps_{nm_}", to_slope(pr), CAP, "Controls", f"Talk keys {nm_.replace('_', ' + ')}",
        "Translucent (natural/clear) PETG, two squircle caps (about 11 x 17 and 12 x 15 mm) joined by one squiggly link at the flange plane, so they can't rattle but press separately, with their numerals 0.5 mm raised on top as part of the same file. Print flange-down at 100% infill; change to an opaque filament at 4.4 mm (the top of the caps) so the numerals come out dark.", True, (0, 64, 0))
pw = W_(ob_y(PWR_W, PWR_D, PWR_D / 2 - 0.01, PWR_X, PWR_Z, -H / 2 - SKIN - BAND, -37.0)).union(ob_y(PWR_W + 2.0, PWR_D + 2.0, (PWR_D + 2.0) / 2 - 0.01, PWR_X, PWR_Z, -36.98, -36.45))
pw = pw.union(cylY(PWR_X, PWR_Z, 1.0, -36.46, -36.09))     # nub: reaches the Alps SKRT plunger, which ends 0.04 mm past the board edge
add("power_plunger", pw, CAP, "Controls", "Power button", "9 x 6.5 mm stadium; fit pass: flush with the TPU bumper's face (1.9 mm further out than before) and 0.15 mm more clearance all round so it can't jam. Long-press to turn on/off.", True, (0, -42, 0))
for i, (x, z) in enumerate(STATUS):
    add(f"status_pipe_{'LR'[i]}", cylY(x, z, 1.2, TP1 + 0.6, HT), PIPE, "Display", "Status light pipe", "2.4 mm clear rod over an 0603 RGB/white LED on the top PCB.", False, (0, 60, 0))

# ================================================================= top PCB and its parts
log("top pcb")
tpcb = W_(plan_solid(2.6)).intersect(box(-W, W, TP0, TP1, -120, 20))
for x, z in END_NOTCH: tpcb = tpcb.cut(cylY(x, z, 2.9, TP0 - 1, TP1 + 1))
tpcb = tpcb.cut(W_(axis_cyl(R_B + 4.0)).intersect(box(-16, 16, TP0 - 1, TP1 + 1, -120, 20)))
for x, z in TOP_PCB_HOLES: tpcb = tpcb.cut(cylY(x, z, 1.1, TP0 - 1, TP1 + 1))
add("top_pcb", tpcb, PCB, "Electronics", "Top PCB", "1.6 mm FR4, 2 layers. Keys, OLED, status LEDs on top; both encoders, OLED connector, IO expander and the JST SH link underneath.", False, (0, 26, 0))
TOPP = []   # (name, label, x, z, w, d, h, side) for drawings
def top_part(name, label, x, z, w, d, h, side, rgb=BLACK, desc="", src=None):
    y0, y1 = (TP1, TP1 + h) if side == "top" else (TP0 - h, TP0)
    s = box(x - w / 2, x + w / 2, y0, y1, z - d / 2, z + d / 2)
    add(name, s, rgb, "Electronics", label, desc, False, (0, 26, 0), src=src)
    TOPP.append(dict(name=name, label=label, x=x, z=z, w=w, d=d, h=h, side=side))
for i, (u, kw, kd) in enumerate(KEYS):
    v = key_v(u)
    top_part(f"sw_key{i+1}", f"PTS815 (key {i+1})", u, -v, 4.2, 3.2, SW_H, "top", (0.25, 0.25, 0.27), "C&K PTS815 SJM 250 SMTR LFS, 4.2 x 3.2 x 2.5 mm SMD tact.", "PTS815")
    top_part(f"led_key{i+1}", "RGB key LED", u, -v + (4.0 if kw > 12 else 3.4), 1.6, 1.6, 0.6, "top", WHITE, "Lite-On LTST-C19HE1WT RGB LED (1.6 x 1.6) under the translucent keycap, driven by the LP5024.", "LTST-C19")
for i, (x, z) in enumerate(STATUS):
    top_part(f"led_status_{'LR'[i]}", "RGB status LED", x, z, 1.6, 1.6, 0.6, "top", WHITE, "Lite-On LTST-C19HE1WT RGB LED under the light pipe.", "LTST-C19")
top_part("oled_pads", "OLED tail pads", 0.0, -20.5, 21.5, 2.4, 0.15, "bottom", GOLD, "J2: 30 solder pads at 0.7 mm for the panel's tail, which wraps round the notch in the board's back edge.", None)
top_part("jst_top", "JST BM10B-SRSS-TB", -13.0, -12.6, 13.0, 4.3, 4.4, "bottom", WHITE, "J1: JST SH 10-pin top-entry, cable to the main PCB's J4.", "JST SH")
top_part("io_exp", "TCA9555PWR", 0.0, -10.4, 6.4, 7.8, 1.2, "bottom", BLACK, "U1: 16-bit I2C IO expander (0x20), TSSOP-24: keys, OLED reset, LED driver enable.", "TCA9555")
top_part("led_driver", "LP5024", 25.5, -14.0, 4.0, 4.0, 0.9, "bottom", BLACK, "U2: TI LP5024 RGB LED driver (0x28), VQFN-32: the six RGB lights.", "LP5024")
for sx, side in ((-1, "left"), (1, "right")):
    cx = sx * DX
    enc = W_(box(cx - ENC_W / 2, cx + ENC_W / 2, ENC_Y0, TP0, DZ - ENC_D / 2, DZ + ENC_D / 2))
    shaft = W_(cylY(cx, DZ, 3.0, SHAFT_Y0, ENC_Y0 + 0.01)).cut(box(cx + ENC_FLAT - 3.0, cx + 4, SHAFT_Y0 - 1, SHAFT_Y0 + ENC_FLAT_L, DZ - 4, DZ + 4))
    enc = enc.union(cylY(cx, DZ, 3.5, TP0 - ENC_LB, ENC_Y0 + 0.01))      # tall pass: the M7 x 0.75 bushing, 10 mm from the mounting face
    add(f"enc_{side}", enc.union(shaft), SILVER, "Electronics", "EC11 encoder",
        "Alps EC11N1520402: 11 mm, 15 pulses / 30 detents, 4.5 mm body, 6 mm metal shaft 24.5 mm long with a D-flat on the last 7 mm, no switch, on the PEC12R footprint. Mounted upside-down on the top PCB. Leave the shaft full length.", False, (0, 26, 0), src="EC11N")
    TOPP.append(dict(name=f"enc_{side}", label="EC11 encoder", x=cx, z=DZ, w=ENC_W, d=ENC_D, h=ENC_H, side="bottom"))
# OLED
glass = to_slope(box(-GW / 2, GW / 2, GL_V0, GL_V1, N(GL_Y0), N(GL_Y0 + GL_T)))
add("oled_glass", glass, GLASS, "Display", "1.3 in OLED", "Bare 1.3 in 128 x 64 SH1106 panel, 34.5 x 23.0 x 1.4, AA 29.42 x 14.7, on 1.5 mm foam tape.", False, (0, 40, 0), src="OLED")
add("oled_spacer", to_slope(box(-15, 15, 6.5, 21.0, N(TP1), N(GL_Y0))), (0.25, 0.25, 0.25), "Display", "Foam spacer", "1.5 mm double-sided foam tape.", False, (0, 33, 0))
fpc = to_slope(box(-10.5, 10.5, GL_V1 - 0.6, GL_V1 - 0.5, N(TP0 - 0.3), N(GL_Y0 + 0.1))).union(to_slope(box(-10.5, 10.5, 20.5, GL_V1 - 0.5, N(TP0 - 0.4), N(TP0 - 0.3))))
add("oled_fpc", fpc, FLEX, "Display", "OLED tail", "Panel's 30-pin tail: wraps round the notch in the PCB back edge and solders to the pads underneath.", False, (0, 26, 0))

# ================================================================= main PCB and its parts
log("main pcb")
mpcb = fillet_poly("XY", MAIN_PTS, [1.0] * len(MAIN_PTS)).extrude(MZ1 - MZ0).translate((0, 0, MZ0))
for nm, (x, y) in MAIN_HOLES.items(): mpcb = mpcb.cut(cylZ(x, y, 1.1, MZ0 - 1, MZ1 + 1))
add("main_pcb", mpcb, PCB, "Electronics", "Main PCB", "1.6 mm FR4, 4 layers suggested. Vertical behind the front: MCU, radio, codec, power, the three front buttons and every bottom connector.", False, (0, 0, 0))
MAINP = []
def main_part(name, label, x, y, w, h, t, face, rgb=BLACK, desc="", src=None, solid_=None):
    z0, z1 = (MZ1, MZ1 + t) if face == "front" else (MZ0 - t, MZ0)
    s = solid_ if solid_ is not None else box(x - w / 2, x + w / 2, y - h / 2, y + h / 2, z0, z1)
    add(name, s, rgb, "Electronics", label, desc, False, (0, 0, 0), src=src)
    MAINP.append(dict(name=name, label=label, x=x, y=y, w=w, h=h, t=t, face=face))
for nm, x, kind in FBTN:
    main_part(f"sw_{nm.lower()}", f"PTS815 ({nm})", x, FB_Y, 4.2, 3.2, SW_H, "front", (0.25, 0.25, 0.27), "C&K PTS815, front button switch.", "PTS815")
# USB-C (GCT USB4105-GF-A): mouth 0.8 past the board edge
uy0 = MAIN_PTS[0][1] - 0.8
usb = W_(box(USB_X - 4.47, USB_X + 4.47, uy0, uy0 + 7.35, MZ1, MZ1 + 3.16)).edges("|Y").fillet(1.2)
usb = usb.cut(ob_y(8.34, 2.56, 1.2, USB_X, USB_Z, uy0 - 1, uy0 + 6.0)).union(box(USB_X - 3.3, USB_X + 3.3, uy0 + 0.6, uy0 + 6.1, USB_Z - 0.35, USB_Z + 0.35))
main_part("usb_c", "USB4105-GF-A", USB_X, uy0 + 7.35 / 2, 8.94, 7.35, 3.16, "front", SILVER, "GCT USB4105-GF-A USB 2.0 Type-C receptacle, 16-pin top-mount (dims to verify).", "USB4105", usb)
# 3.5 mm TRRS (PJ-320D)
ty0 = MAIN_PTS[0][1]
trrs = W_(box(TRRS_X - 3.0, TRRS_X + 3.0, ty0, ty0 + 12.0, MZ1, MZ1 + 5.0)).union(cylY(TRRS_X, TRRS_Z, 2.5, ty0 - 2.1, ty0 + 0.01)).cut(cylY(TRRS_X, TRRS_Z, 1.8, ty0 - 3, ty0 + 9))
main_part("trrs", "PJ-320D", TRRS_X, ty0 + 6.0, 6.0, 12.0, 5.0, "front", BLACK, "PJ-320D 3.5 mm 4-pole SMD jack, 14.1 x 6.0 x 5.0 incl. nose.", "PJ-320D", trrs)
# power switch (side-actuated tact)
pws = W_(box(PWR_X - 3.1, PWR_X + 3.1, -35.6, -32.0, MZ1, MZ1 + 3.5)).union(cylY(PWR_X, PWR_Z, 0.8, -36.04, -35.59))
main_part("sw_power", "Side tact (Alps SKRTLAE010)", PWR_X, -33.8, 6.2, 3.6, 3.5, "front", (0.25, 0.25, 0.27), "Side-actuated SMD tact switch, Alps SKRTLAE010; its plunger ends 0.04 mm past the board edge.", "SKRTLAE010", pws)
# lamp LED (3 mm THT, bent 90 deg)
lamp = W_(cylY(LAMP_X, LAMP_Z, 1.5, -H / 2 + 0.7 + 1.5, -32.6)).union(Solid.makeSphere(1.5, V(LAMP_X, -H / 2 + 0.7 + 1.5, LAMP_Z))).union(cylY(LAMP_X, LAMP_Z, 1.9, -33.6, -32.6))
main_part("lamp_led", "3 mm white LED", LAMP_X, -34.5, 3.8, 5.3, 3.8, "front", WHITE, "3 mm THT white LED, legs bent 90 deg, through a 3.3 mm hole: the flashlight.", "LED3", lamp)
mot = cylZ(32.0, -20.0, 4.0, MZ1, MZ1 + 2.7)
main_part("vib_motor", "Coin vibration motor", 32.0, -20.0, 8.0, 8.0, 2.7, "front", NICKEL, "8 x 2.7 mm coin motor, stuck to the board and driven by a SOT-23 MOSFET.", "motor", mot)
# back face
main_part("esp32s3", "ESP32-S3-WROOM-1", -33.25, 5.0, 25.5, 18.0, 3.1, "back", SILVER, "Espressif ESP32-S3-WROOM-1-N8R8, 25.5 x 18 x 3.1, PCB antenna at the left end (keep copper clear under it).", "ESP32S3")
main_part("lr2021", "LR2021 module", 33.0, 3.0, 10.0, 10.0, 2.5, "back", (0.15, 0.15, 0.17), "Elecrow LR2021 module, 10 x 10 x 2.5, 20 castellated pads at 1.27 mm.", "LR2021")
main_part("ufl", "U.FL (A)", 10.85, -6.56, 3.0, 3.0, 2.4, "back", GOLD, "J5: Hirose U.FL-R-SMT-1 for antenna A (right end), shown with the plug mated (2.4 mm).", "UFL")
main_part("ufl_b", "U.FL (B)", 10.85, 7.48, 3.0, 3.0, 2.4, "back", GOLD, "J6: Hirose U.FL-R-SMT-1 for antenna B (left end), shown with the plug mated (2.4 mm).", "UFL")
main_part("rf_switch", "HX4259 RF switch", 13.7, 0.46, 2.0, 2.1, 1.0, "back", BLACK, "U7: HX4259-63 SPDT (PE4259 pinout), SC-70-6: switched antenna diversity, IO48 high = antenna A.", "HX4259")
main_part("codec", "NAU88C22YG", -6.0, -25.0, 5.0, 5.0, 0.9, "back", BLACK, "Nuvoton NAU88C22 codec, QFN-32 5 x 5 (needs hot air / hot plate).", "NAU88C22")
main_part("charger", "Li-ion charger", -2.0, -31.5, 4.9, 3.9, 1.6, "back", BLACK, "1 A Li-ion charger, ESOP-8 (TP4056 class).", None)
main_part("ldo", "3.3 V LDO", 20.0, -31.0, 3.0, 3.0, 1.2, "back", BLACK, "1 A LDO, SOT-23-5 (e.g. TLV75733).", None)
main_part("jst_main", "JST SM10B-SRSS-TB", 8.0, 28.5 - 4.25 / 2, 13.0, 4.25, 2.9, "back", WHITE, "J4: JST SH 10-pin side-entry at the top of the tab, cable from the top PCB.", "JST SH")
main_part("jst_dock", "JST BM04B-SRSS-TB", 25.5, -33.25, 7.0, 4.3, 4.25, "back", WHITE, "J12: JST SH 4-pin top-entry at the bottom edge; its plug points back to the dock contact board.", "JST SH")
for i, x in enumerate((6.0, 12.0, 18.0)):
    pg = W_(cylZ(x, -15.0, 0.9, MZ0 - 2.7, MZ0)).union(cylZ(x, -15.0, 0.5, PACK[4], MZ0 - 2.6))
    main_part(f"pogo_{i+1}", "Spring pin", x, -15.0, 1.8, 1.8, 4.0, "back", GOLD, "Xinyangze YZ08415060P-02 spring pin: 4.5 mm free, 4.0 working, 3.7 fully in. The pack pads sit at the 4.0 mm working height.", "YZ084", pg)

# ================================================================= XLR-4: Neutrik NC4MAH on its carrier PCB
log("xlr")
yp = -H / 2 + T                           # panel inner face; the connector axis runs +y from here
def xd(d0, d1): return yp + d0, yp + d1
def zsq(w, d0, d1, r=1.0, x0=None, x1=None):     # a block w wide (z) spanning x0..x1, between depths d0..d1
    x0 = XLR_X - XLR_SQ / 2 if x0 is None else x0; x1 = XLR_X + XLR_SQ / 2 if x1 is None else x1
    return ob_y(x1 - x0, w, r, (x0 + x1) / 2, XLR_Z, *xd(d0, d1))
xl = W_(zsq(XLR_SQ, 0.0, XLR_SQD, 1.5))
xl = xl.union(zsq(18.5, XLR_SQD - 0.01, 12.0, 1.0, XLR_X - 9.9, XLR_X + 9.9)).union(zsq(17.6, 11.99, XLR_DEPTH, 1.0, XLR_X - 9.9, XLR_X + 9.9))
xl = xl.union(W_(cylY(XLR_X, XLR_Z, 11.0, yp - XLR_NOSE, yp + 0.01)).cut(cylY(XLR_X, XLR_Z, 9.4, yp - XLR_NOSE - 1, yp - 0.5)))
for x, z in XLR_EARS: xl = xl.cut(cylY(x, z, 1.2, yp - 1, yp + 6.0))            # pilot hole in each ear
for k in range(4):
    a = math.radians(45 + 90 * k)
    xl = xl.union(cylY(XLR_X + 4.0 * math.cos(a), XLR_Z + 4.0 * math.sin(a), 0.8, yp - XLR_NOSE + 0.5, yp))
# right-angle pins down into the carrier (footprint rows at 12.7 and 17.78 behind the panel)
for fx, fy in ((0, 0), (13.96, 0), (3.17, 5.08), (6.98, 5.08), (10.79, 5.08)):
    y_, z_ = yp + 17.78 - fy, XLR_Z + fx - 6.98
    xl = xl.union(box(XLR_PCB_X - 1.6 - 1.2, XLR_X - 9.85, y_ - 0.5, y_ + 0.5, z_ - 0.5, z_ + 0.5))
add("xlr4", xl, SILVER, "Connectors", "XLR-4 male (Neutrik NC4MAH)",
    "Neutrik A-series NC4MAH, 4-pin male, right-angle PCB mount, rear-mounted: its 22 mm nose through the bottom wall, one 2.9 mm self-tapping screw (Neutrik's PLASTITE) through the wall into an ear. Soldered to its carrier PCB.", False, (0, -30, 0), src="XLR")
cp = W_(box(*XLR_PCB)).edges("|X").fillet(0.8)
for fx, fy, r in ((0, 0, 0.8), (13.96, 0, 0.8), (3.17, 5.08, 0.6), (6.98, 5.08, 0.6), (10.79, 5.08, 0.6)):
    cp = cp.cut(Solid.makeCylinder(r, 4, V(XLR_PCB[0] - 1, yp + 17.78 - fy, XLR_Z + fx - 6.98), V(1, 0, 0)))
add("xlr_pcb", cp, PCB, "Connectors", "XLR carrier PCB",
    "1.6 mm FR4, 2 layers, 23.6 x 20.8 mm. Carries the NC4MAH upright on the end side of it; five wire pads (Clear-Com order: 1 mic common, 2 mic +, 3 ear -, 4 ear +, 5 shell) wired to the main board's J3.", False, (-12, -30, 0))

# ================================================================= battery pack
log("pack")
px0, px1, py0, py1, pz = PACK
pk = W_(arc_shell(R_B - PK_BACK, R_B + 60)).intersect(box(px0, px1, py0, py1, pz, -60))   # belt pass: 2 mm proud at the back
PK_DEEP = bz(0.0) + 1.6 - pz      # battery pass: cavity down to 1.6 mm from the case back (was 4.7): 13.5 mm deep, was 10.4
# hollow pass: the tray is open at the back (it was a closed box, so the cell couldn't go in); a separate 1.6 mm lid closes it
# flush with the case back, and the belt plate holds the lid in when the pack is fitted
pk = pk.cut(box(px0 + 0.8, px1 - 0.8, py0 + 0.6, py1 - 0.6, pz - 1.1, -60))
# pack pass: the cell's three leads come straight through the tray's front wall into the pad board's plated holes (red +,
# NTC, black -) and are soldered on its front, instead of round the side through a slot. They run down the cell's front
# face in the 1.5 mm left in front of it (26 AWG silicone wire).
for x in PACK_WIRE_X: pk = pk.cut(cylZ(x, -15.0, 1.0, pz - 1.3, pz + 1))
# pack pass: sealed pack. The rim of the tray steps down 0.6 mm at the back face and the lid's flange sits on it, flush with
# the case back: it locates the lid and gives a real glue face (plus the plug's edges). Two detent ridges hold it while the
# glue sets.
pk = pk.cut(W_(axis_cyl(R_B - PK_BACK + 0.6)).intersect(box(px0 - 1, px1 + 1, py0 - 1, py1 + 1, -60, 0)))
PK_DET = []
for sxd, xw in ((-1, px0 + 0.8), (1, px1 - 0.8)):
    xc = xw - sxd * 0.3; zc = Z_AX + math.sqrt((R_B - PK_BACK + 1.1) ** 2 - xc ** 2); PK_DET.append((xc, zc))
    pk = pk.cut(W_(Solid.makeCylinder(0.55, 5.0, V(xc, (py0 + py1) / 2 - 2.5, zc), V(0, 1, 0))))
pk = pk.cut(box(21.4, 29.6, py0 - 1, -30.6, pz + 1, pz - 0.6))      # relief for the main PCB's dock socket J12
pk = pk.cut(box(0.0 - 0.2, 24.0 + 0.2, -19.2, -10.8, pz - 0.85, pz + 1))   # pad board recess
# push-in pass: no hooks or snap tooth. The pack pushes straight in; the belt plate's pads stop it flush (spring pins at
# their 4.0 mm working height) and a small bump each side clicks into a dimple so it doesn't drop out with the plate off.
for x in PK_RIB_X:                         # two ribs hold the dock contact board down; they run back to the pack's back face
    # 0.1 mm above the floor so it slides in over it; the board (0.2 mm below the floor) can lift 0.3 mm at most, then it's held
    rib = W_(box(x - 0.8, x + 0.8, -H / 2 + T + 0.1, py0 + 0.5, -60, -21.5)).cut(box(x - 1, x + 1, py0, py0 + 1, -60, pz - 13.0))
    pk = pk.union(rib.intersect(B0))       # the rear part runs back under the pack, through a notch, to its back face
for xc, yc, zc in PK_BUMP:                 # side detent bumps, 0.25 mm into the opening's sides, in the back wall's thickness
    side = box(px0 - 2, px0 + 0.4, -H, H, -60, 0) if xc < 0 else box(px1 - 0.4, px1 + 2, -H, H, -60, 0)
    pk = pk.union(W_(Solid.makeSphere(1.0, V(xc, yc, zc))).intersect(side))
from OCP.ShapeFix import ShapeFix_Shape as _SF
_f = _SF(pk.findSolid().wrapped); _f.Perform(); pk = W_(cq.Shape.cast(_f.Shape()))    # tidy the tolerances (the brep checked invalid)
add("battery_pack", pk, (0.24, 0.26, 0.29), "Power", "Battery pack", "Printed tray, open at the back: the cell goes in from behind and its three leads through 2 mm holes in the front wall, straight into the pad board's plated holes. Cell space 40.4 x 50.2 x 13.5 mm (12 mm cell plus 1.5 mm for the leads). Stepped rim for the glued lid. Pushes straight in (no hooks): the belt plate's pads hold it flush against the spring pins, a small bump each side clicks it in place with the plate off, and two ribs at the bottom hold the dock board down. Pull it out by its bottom edge at the finger scoop. Print front face down.", True, (0, 0, -50))
lid = W_(arc_shell(R_B - PK_BACK, R_B - PK_BACK + 1.6)).intersect(box(px0 + 0.9, px1 - 0.9, py0 + 0.7, py1 - 0.7, -60, 0))
try: lid = lid.faces(">Z").edges().chamfer(0.4)        # lead-in on the inner edges so it presses in easily
except Exception as e: print("lid chamfer skipped", e)
lid = W_(lid.findSolid()).union(W_(arc_shell(R_B - PK_BACK, R_B - PK_BACK + 0.6)).intersect(box(px0 + 0.05, px1 - 0.05, py0 + 0.05, py1 - 0.05, -60, 0)))   # flange over the stepped rim
for xc, zc in PK_DET:     # detent ridges into the grooves in the tray's side walls
    lid = lid.union(W_(Solid.makeCylinder(0.5, 4.0, V(xc, (py0 + py1) / 2 - 2.0, zc), V(0, 1, 0))).intersect(box(px0 + 0.5, px1 - 0.5, -H, H, -60, 0)))
add("battery_lid", lid, (0.24, 0.26, 0.29), "Power", "Battery lid",
    "PETG, curved to the case back: a plug that presses into the back of the tray over the cell, with a 0.6 mm flange over the tray's stepped rim, flush with the case back. Two ridges click into the side walls to hold it while the glue (thin CA or epoxy on the step and the plug's edges) sets: a sealed pack. Print flange face down.", True, (0, 0, -70))
add("cell", W_(box(px0 + 1.0, px1 - 1.0, py0 + 0.7, py1 - 0.7, pz - 16.5, pz - 2.5)).edges().fillet(0.8), CELL, "Power", "14 x 40 x 50 Li-ion cell", "1S 3.7 V, up to 14 x 40 x 50 mm (belt pass: the pack is 2 mm deeper; a 124050 still fits with a 2 mm foam pad behind it), stood on end, with protection board, pushed to the back of the tray; its leads (26 AWG silicone) run down its front face in the 1.5 mm in front of it to the pad board's holes. A 3-wire cell's 10k NTC goes to the pack's NTC pad.", False, (0, 0, -50))
lid = W_(box(0.0, 24.0, -19.0, -11.0, pz - 0.8, pz))
for x in (6.0, 12.0, 18.0): lid = lid.cut(cylZ(x, -15.0, 1.5, pz - 0.05, pz + 1))
add("pack_lid_pcb", lid, PCB, "Power", "Pack pad board", "0.8 mm FR4, 3 pads (BAT+, NTC, BAT-) for the beltpack's spring pins.", False, (0, 0, -50))
pads = None
for x in (6.0, 12.0, 18.0):
    p = cylZ(x, -15.0, 1.5, pz - 0.05, pz); pads = p if pads is None else W_(pads).union(p)
add("pack_pads", pads, GOLD, "Power", "Pack pads", "BAT+, NTC, BAT- under the three spring pins.", False, (0, 0, -50))

# ================================================================= antennas (switched diversity) + coax
ang = 10.0 / 12.65
A0 = 0.06                                  # rev C: antennas on the front half of each end wall (the halves split at the dial axis)
def flex_antenna(sx, y0, y1):
    cx = sx * DX
    wedge = cq.Workplane("XZ").polyline([(cx, DZ), (cx + sx * 30 * math.cos(A0), DZ + 30 * math.sin(A0)),
                                         (cx + sx * 30 * math.cos(A0 + ang), DZ + 30 * math.sin(A0 + ang))]).close().extrude(-60).translate((0, -30, 0))
    return W_(cylY(cx, DZ, 12.75, y0, y1)).cut(cylY(cx, DZ, 12.65, y0 - 1, y1 + 1)).intersect(wedge)
def coax_run(pts):
    c = None
    for a, b in zip(pts[:-1], pts[1:]):
        d = b - a; seg = Solid.makeCylinder(0.55, d.Length, a, d.normalized())
        c = seg if c is None else W_(c).union(seg)
    for p in pts[1:-1]: c = W_(c).union(Solid.makeSphere(0.55, p))
    return c
add("antenna", flex_antenna(1, -33.0, 12.0), FLEX, "Radio", "915 MHz flex antenna A",
    "EBYTE TX915-FPC-4510, 45 x 10 mm, stuck up the inside of the right end wall (52 mm of clear wall there). Diversity antenna A on J5.", False, (24, 0, 0), src="antenna")
add("antenna_b", flex_antenna(-1, -27.0, 18.0), FLEX, "Radio", "915 MHz flex antenna B",
    "EBYTE TX915-FPC-4510, stuck up the inside of the left end wall from 9 mm above the floor (clear of the XLR and screw S4) to just under the dial. Diversity antenna B on J6.", False, (-24, 0, 0), src="antenna")
AE = (DX + 12.7 * math.cos(A0 + ang / 2), DZ + 12.7 * math.sin(A0 + ang / 2))     # antenna lead exit on the end wall
add("coax", coax_run([V(AE[0], 4.0, AE[1]), V(45.0, 2.0, -12.6), V(42.0, -6.5, -12.4), V(12.5, -6.5, -12.4), V(10.85, -6.56, -12.4)]), (0.1, 0.1, 0.1), "Radio", "1.13 mm coax A",
    "Antenna A lead, about 60 mm used: down the right end, then in the 4 mm gap between the main PCB and the pack to J5. Buy the 100 mm or longer lead.", False, (14, 0, 0))
add("coax_b", coax_run([V(-AE[0], 4.0, AE[1]), V(-47.6, 4.0, -13.9), V(-18.0, 4.0, -13.9), V(-15.5, 6.0, -12.4), V(10.85, 7.48, -12.4)]), (0.1, 0.1, 0.1),
    "Radio", "1.13 mm coax B", "Antenna B lead, about 70 mm used: low behind the ESP32 (under the left encoder shaft), then in the gap behind the main PCB to J6. Buy the 100 mm or longer lead.", False, (-14, 0, 0))

# ================================================================= dock contact board (dock pass: socket toward the main board, in the back half)
dx0, dx1, dz0, dz1 = DOCK
dk = W_(box(dx0, dx1, DOCK_Y0, DOCK_Y0 + 0.8, dz0, dz1))
for x in (DOCK[0] + 1.8, DOCK[1] - 1.8): dk = dk.cut(cylY(x, (DOCK[2] + DOCK[3]) / 2, 1.1, DOCK_Y0 - 1, DOCK_Y0 + 1))
add("dock_pcb", dk, PCB, "Power", "Dock contact board", "0.8 mm FR4 in a pocket inside the bottom wall; pads out through four 3.4 mm windows (1.2 mm skin), so a dock's spring pins reach them and nothing metal can short them. Bond with CA; the pack's two ribs hold it down.", False, (0, -30, 0))
dp = None
for x, _ in DOCK_PADS:
    c = cylY(x, DOCK_PZ, 1.25, DOCK_Y0 - 0.05, DOCK_Y0); dp = c if dp is None else W_(dp).union(c)
add("dock_pads", dp, GOLD, "Power", "Dock pads", "Left to right (seen from the front) from x 11 to 23 mm: VBUS, D-, D+, GND, 25.1 mm behind the front face, in the back half.", False, (0, -30, 0))
add("dock_socket", box(13.3, 20.7, DOCK_Y0 + 0.8, DOCK_Y0 + 3.7, DOCK[3] - 4.25, DOCK[3]), WHITE, "Power", "JST SM04B-SRSS-TB", "Dock board J5, side entry, mouth toward the main board (beside J12, not facing it); a 40-60 mm SH 4-pin cable makes a flat U-turn from J12 into it.", False, (0, -30, 0), src="JST SH")

# fit pass: the H1 post (replaces the standoff): PETG tube, its far end round the H1 screw's head, pressing the main PCB
hx, hy = MAIN_HOLES["H1"]
post = W_(cylZ(hx, hy, 3.3, bz(hx, T) + 0.5, MZ0 - 0.1)).cut(cylZ(hx, hy, 2.25, bz(hx, T) - 1, MZ0 + 1))
add("h1_post", post, (0.24, 0.26, 0.29), "Hardware", "H1 post", "PETG tube 6.6 mm OD, printed standing on end: pushes onto the stub on the back wall and presses the main PCB down round H1's screw head when the case closes (replaces the M2 x 18 standoff and screw S3).", True, (0, 0, -12))

# ================================================================= belt plate (belt pass)
# 3.75 mm PETG, 1.75 mm off the case back so it clears the TPU bands as it slides up two full-length T rails; a 0.35 mm pocket
# takes the pack (2 mm proud) and holds it 0.1 mm off; the M3 thumb screw locks it. A pad on the outside carries two M4
# inserts 15.9 mm apart for a standard 2-hole steel holster clip, or the printed clip below on the same screws.
pl = W_(arc_shell(R_B - BP_OUT, R_B - BP_IN)).intersect(box(-25.0, 35.5, -34.5, 31.0, -80, 0)).edges("|Z").fillet(4.0)
pl = pl.cut(W_(arc_shell(R_B - PK_BACK - 0.1, R_B)).intersect(box(px0 - 0.6, px1 + 0.6, -40, 40, -80, 0)))   # pack channel, full length so it slides past the pack
for x, y0, y1 in RAILS:        # T slots, open at the top (the plate slides up from below; the rails' bottom ends stop it)
    zb = bz(x)
    pl = pl.cut(box(x - 1.7, x + 1.7, y0 - 0.3, 40, zb - 2.1, zb + 1)).cut(box(x - 2.7, x + 2.7, y0 - 0.3, 40, zb - 3.25, zb - 2.0))
bx_, by_ = BLOCK               # lock: M3 x 6 thumb screw in a recess, a spacer boss behind so it can't bend the plate
pl = pl.union(W_(arc_shell(R_B - BP_IN - 0.01, R_B - 0.1)).intersect(cylZ(bx_, by_, 3.5, -80, 0)))
pl = pl.cut(cylZ(bx_, by_, 1.7, -80, 0)).cut(W_(cylZ(bx_, by_, 4.3, -80, 0)).cut(axis_cyl(R_B - BP_OUT + 2.3)))
# lanyard: a 6 x 4 mm window with a bar under it, at the bottom left (clear of the pack)
pl = pl.cut(box(-23.0, -16.0, -30.0, -26.0, -80, 0))
# clip pad: 2.5 mm proud, 32 x 34, with two M4 x 4 insert holes (5.6 mm, 5 mm deep)
CLIP_Z = Z_AX + (R_B - BP_OUT - 2.5)          # the pad's outer face, at x = 0
pad = W_(box(-16.0, 16.0, -17.0, 17.0, CLIP_Z, Z_AX + R_B - BP_OUT + 0.5)).intersect(axis_cyl(R_B - BP_OUT + 0.6)).edges("|Z").fillet(3.0)
pl = pl.union(pad)
for x, y in CLIP_HOLES: pl = pl.cut(cylZ(x, y, 2.8, CLIP_Z - 1, CLIP_Z + 5.0))
add("belt_plate", pl, PLATE, "Enclosure", "Belt plate", "PETG, 3.75 mm, slides up two full-length T rails and locks with the M3 x 6 thumb screw; doubles as the battery door and holds the pack flush against the spring pins. The pad on the outside has two M4 x 4 heat-set inserts 15.9 mm (5/8 in) apart for a standard 2-hole steel holster clip (fits 1.75 in belts) or the printed clip. Lanyard window bottom left. Print outside face down.", True, (0, 0, -30))

# printed belt clip on the same two M4 screws: 25 mm wide, 3.5 mm thick, takes belts up to 45 mm wide and 4.5 mm thick
CW, CT_, CG = 25.0, 3.5, 5.0
zb0 = CLIP_Z                       # base sits on the pad
yb0, ybend = -15.0, 46.0
base = W_(box(-CW / 2, CW / 2, yb0, ybend, zb0 - CT_, zb0))
zc_ = zb0 - CT_ - CG / 2
bend = W_(cq.Solid.makeCylinder(CG / 2 + CT_, CW, V(-CW / 2, ybend, zc_), V(1, 0, 0))).cut(cq.Solid.makeCylinder(CG / 2, CW + 2, V(-CW / 2 - 1, ybend, zc_), V(1, 0, 0))).intersect(box(-CW, CW, ybend, ybend + 10, -90, 0))
leg = W_(box(-CW / 2, CW / 2, -3.0, ybend, zc_ - CG / 2 - CT_, zc_ - CG / 2))
lip = W_(box(-CW / 2, CW / 2, 1.0, 5.0, zc_ - CG / 2 - 0.01, zc_ - CG / 2 + 1.2))      # retention lip: pinches the belt below its bottom edge
tip = W_(box(-CW / 2, CW / 2, -3.0, 1.0, zc_ - CG / 2 - 0.01, zc_ - CG / 2 + 3)).cut(  # flared tip for easy entry
    cq.Workplane("YZ").polyline([(-3.0, zc_ - CG / 2 - 0.02), (-3.0, zc_ - CG / 2 + 3.1), (1.0, zc_ - CG / 2 + 3.1)]).close().extrude(CW + 2, both=True))
clip = base.union(bend).union(leg).union(lip).union(tip)
for x, y in CLIP_HOLES:
    clip = clip.cut(cylZ(x, y, 2.25, zb0 - 10, zb0 + 1)).cut(cylZ(x, y, 4.1, zb0 - 20, zb0 - CT_ + 1.6))   # M4 clearance, counterbore for the head
    clip = clip.cut(cylZ(x, y, 4.6, zb0 - 30, zc_ - CG / 2 + 0.01)) if y > -3.0 else clip                  # screwdriver access through the leg
add("belt_clip", clip, (0.12, 0.12, 0.13), "Enclosure", "Printed belt clip", "PETG (nylon or PC if you have it), on the plate's two M4 inserts with M4 x 8 button-head screws, interchangeable with a 2-hole steel holster clip. Hooks over belts up to 45 mm wide, 4.5 mm thick; the lip below the belt keeps it on. Print on its side (one 25 mm face down) so the layers run round the bend.", True, (0, 0, -45))

# ================================================================= export
log("export", len(PARTS), "parts")
assy = cq.Assembly(name="beltpack_final")
for p in PARTS: assy.add(p["shape"], name=p["name"], color=Color(*p["rgb"], 1.0))
assy.export(os.path.join(OUT, "beltpack_final.step"))
assy.export(os.path.join(OUT, "beltpack_final.glb"), tolerance=0.04, angularTolerance=0.15)
import zipfile
with zipfile.ZipFile(os.path.join(OUT, "beltpack_final_stl.zip"), "w", zipfile.ZIP_DEFLATED) as zf:
    for p in PARTS:
        if p["printed"]:
            fn = os.path.join(OUT, p["name"] + ".stl"); cq.exporters.export(W_(p["shape"]), fn, tolerance=0.02, angularTolerance=0.1)
            if p["name"] == "front_keypad":      # unroll the arc so it prints flat (the TPU bends back to the curve)
                import trimesh, numpy as np
                m_ = trimesh.load(fn); v_ = m_.vertices.copy(); dz_ = v_[:, 2] - Z_AX; r_ = np.hypot(v_[:, 0], dz_); r0_ = R_F - REC_DEPTH
                m_.vertices = np.column_stack([r0_ * np.arctan2(v_[:, 0], dz_), v_[:, 1], r_ - r0_]); m_.export(fn)
            zf.write(fn, p["name"] + ".stl"); os.remove(fn)
os.makedirs(os.path.join(OUT, "brep"), exist_ok=True)
for p in PARTS: p["shape"].exportBrep(os.path.join(OUT, "brep", p["name"] + ".brep"))
meta = []
for p in PARTS:
    bb = p["shape"].BoundingBox()
    meta.append(dict(name=p["name"], label=p["label"], group=p["group"], desc=p["desc"], explode=p["explode"], printed=p["printed"],
                     price=p["price"], bbox=[bb.xmin, bb.ymin, bb.zmin, bb.xmax, bb.ymax, bb.zmax], volume=round(p["shape"].Volume(), 1)))
env = cq.Compound.makeCompound([p["shape"] for p in PARTS if p["group"] == "Enclosure" or p["name"].startswith("knob")]).BoundingBox()
info = dict(envelope=[round(env.xmax - env.xmin, 2), round(env.ymax - env.ymin, 2), round(env.zmax - env.zmin, 2)],
            slope=dict(y0=SL_Y0, s=SL_S, c=SL_C), oled=OLED_ACT, oled_flip=True, parts=meta,
            top_parts=TOPP, main_parts=MAINP, main_pts=MAIN_PTS, main_holes=MAIN_HOLES, top_holes=TOP_PCB_HOLES,
            end_screws=END_SCREWS, back_screws=BACK_SCREWS, keys=[(u, key_v(u), kw) for u, kw, kd in KEYS],
            consts=dict(TP0=TP0, TP1=TP1, MZ0=MZ0, MZ1=MZ1, DZ=DZ, DX=DX, R_B=R_B, R_F=R_F, Z_AX=Z_AX, H=H, W=W, D0=D0,
                        XLR_X=XLR_X, XLR_Z=XLR_Z, USB_X=USB_X, TRRS_X=TRRS_X, PWR_X=PWR_X, LAMP_X=LAMP_X, PACK=PACK,
                        GL_V0=GL_V0, GL_V1=GL_V1, AA_V=AA_V, ENC_Y0=ENC_Y0, SHAFT_Y0=SHAFT_Y0))
json.dump(info, open(os.path.join(OUT, "parts_final.json"), "w"), indent=1)
log("overall", info["envelope"])
