"""Build the XLR carrier board from design.py: a 23.6 x 20.5 mm outline on the starter board's settings, the NC4MAH and the wire
pads at their design positions, the five routes, silk labels, then DRC and save into kicad/xlr_carrier_pcb/."""
import os, sys, json, shutil
os.environ.setdefault("KICAD7_FOOTPRINT_DIR", "/usr/share/kicad/footprints")
import pcbnew
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE)
from design import C, W, H, FX0, FY0, WX, ROUTES
from pcbgeom import P, MM
PROJ = os.path.abspath(os.path.join(HERE, "..", "..", "kicad", "xlr_carrier_pcb"))
OUT = os.path.join(HERE, "out"); TPL = os.path.join(HERE, "template")
FPLIB = "/usr/share/kicad/footprints"

b = pcbnew.LoadBoard(os.path.join(TPL, "xlr_carrier_pcb.kicad_pcb"))
for d in list(b.GetDrawings()): b.Delete(d)
for f in list(b.GetFootprints()): b.Delete(f)
R = 0.8
def seg(a, c_):
    s = pcbnew.PCB_SHAPE(b); s.SetShape(pcbnew.SHAPE_T_SEGMENT); s.SetStart(P(*a)); s.SetEnd(P(*c_)); s.SetLayer(pcbnew.Edge_Cuts); s.SetWidth(MM(0.1)); b.Add(s)
def arc(c_, start, end):
    import math
    mx, my = (start[0] + end[0]) / 2 - c_[0], (start[1] + end[1]) / 2 - c_[1]; k = R / math.hypot(mx, my)
    s = pcbnew.PCB_SHAPE(b); s.SetShape(pcbnew.SHAPE_T_ARC)
    s.SetArcGeometry(P(*start), P(c_[0] + mx * k, c_[1] + my * k), P(*end))
    s.SetLayer(pcbnew.Edge_Cuts); s.SetWidth(MM(0.1)); b.Add(s)
seg((R, 0), (W - R, 0)); seg((W, R), (W, H - R)); seg((W - R, H), (R, H)); seg((0, H - R), (0, R))
arc((W - R, R), (W - R, 0), (W, R)); arc((W - R, H - R), (W, H - R), (W - R, H)); arc((R, H - R), (R, H), (0, H - R)); arc((R, R), (0, R), (R, 0))
ds = b.GetDesignSettings(); ds.SetAuxOrigin(P(0, 0)); ds.SetGridOrigin(P(0, 0))

info = json.load(open(os.path.join(OUT, "xlr_carrier_pcb_schinfo.json")))["symbols"]
nets = {}
for n in sorted({n for c in C for n in c["pins"].values() if n}):
    ni = pcbnew.NETINFO_ITEM(b, n); b.Add(ni); nets[n] = ni
for c in C:
    lib, name = c["fp"].split(":")
    fp = pcbnew.FootprintLoad(os.path.join(FPLIB, lib + ".pretty"), name)
    fp.SetFPID(pcbnew.LIB_ID(lib, name)); fp.SetReference(c["ref"]); fp.SetValue(c["value"])
    if c["ref"] in info: fp.SetPath(pcbnew.KIID_PATH("/" + info[c["ref"]]))
    side, x, y, rot = c["pcb"]
    b.Add(fp); fp.SetPosition(P(x, y)); fp.SetOrientationDegrees(rot)
    if c["ref"] == "J2": fp.SetAttributes(fp.GetAttributes() | pcbnew.FP_EXCLUDE_FROM_BOM | pcbnew.FP_EXCLUDE_FROM_POS_FILES)
    for pad in fp.Pads():
        if c["pins"].get(pad.GetNumber()): pad.SetNet(nets[c["pins"][pad.GetNumber()]])
    if c["ref"] == "J2":                                          # wire pads: 1.5 mm pads, 0.9 mm holes, no courtyard
        for pad in fp.Pads(): pad.SetSize(pcbnew.VECTOR2I(MM(1.5), MM(1.5))); pad.SetDrillSize(pcbnew.VECTOR2I(MM(0.9), MM(0.9))); pad.SetShape(pcbnew.PAD_SHAPE_CIRCLE)
        for g in list(fp.GraphicalItems()):
            if g.GetLayer() == pcbnew.F_CrtYd: fp.Remove(g)
    fp.Reference().SetVisible(False); fp.Value().SetVisible(False)
    for g in list(fp.GraphicalItems()):
        if g.GetLayer() == pcbnew.F_SilkS: g.SetLayer(pcbnew.F_Fab)       # library silk runs off this small board
def fpt(p): return (FX0 + p[0], FY0 - p[1])
for net, L, pts in ROUTES:
    for a, c_ in zip(pts[:-1], pts[1:]):
        t = pcbnew.PCB_TRACK(b); t.SetStart(P(*fpt(a))); t.SetEnd(P(*fpt(c_))); t.SetLayer(pcbnew.F_Cu if L == "F" else pcbnew.B_Cu)
        t.SetWidth(MM(0.4)); t.SetNet(nets[net]); b.Add(t)
def text(s, x, y, layer, size=0.8, mirror=False, just=0):
    t = pcbnew.PCB_TEXT(b); t.SetText(s); t.SetLayer(layer); t.SetTextSize(pcbnew.VECTOR2I(MM(size), MM(size)))
    t.SetTextThickness(MM(size * 0.15)); t.SetPosition(P(x, y)); t.SetMirrored(mirror)
    if just: t.SetHorizJustify(pcbnew.GR_TEXT_H_ALIGN_RIGHT if just > 0 else pcbnew.GR_TEXT_H_ALIGN_LEFT)
    b.Add(t)
# B side (the wiring side): pad names beside the wire pads, title in the free middle
for k in range(5): text(str(k + 1), WX - 1.15, FY0 + 1.6 - 2.54 * k, pcbnew.B_SilkS, 0.8, True, -1)
text("XLR CARRIER v1.0", 11.8, 6.6, pcbnew.B_SilkS, 1.0, True)
text("1 COM  2 MIC+  3 EAR-", 11.8, 5.3, pcbnew.B_SilkS, 0.8, True)
text("4 EAR+  5 SHELL  to J3", 8.6, 2.0, pcbnew.B_SilkS, 0.8, True)
text("NOSE THIS EDGE", 11.8, 0.9, pcbnew.F_Fab, 0.8)

os.makedirs(PROJ, exist_ok=True)
pcb_out = os.path.join(PROJ, "xlr_carrier_pcb.kicad_pcb")
b.Save(pcb_out)
shutil.copy(os.path.join(TPL, "xlr_carrier_pcb.kicad_pro"), os.path.join(PROJ, "xlr_carrier_pcb.kicad_pro"))
shutil.copy(os.path.join(OUT, "xlr_carrier_pcb.kicad_sch"), os.path.join(PROJ, "xlr_carrier_pcb.kicad_sch"))
b2 = pcbnew.LoadBoard(pcb_out)
rpt = os.path.join(OUT, "drc.rpt")
pcbnew.WriteDRCReport(b2, rpt, pcbnew.EDA_UNITS_MILLIMETRES, True)
print("".join(l for l in open(rpt) if l.startswith("** Found")))
