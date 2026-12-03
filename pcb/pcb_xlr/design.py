"""XLR carrier board: holds the headset XLR-4 (Neutrik NC4MAH, right-angle PCB mount) upright in the beltpack's lower-left corner
and gives its pins five wire pads for the main board's J3.

Frame: board-local, x 0..23.6, y 0..20.5 (+Y up), 1.6 mm thick. y = 0 is the edge that stands on the case's bottom wall, so the
connector's nose points down past it through the 22 mm hole. F.Cu is the connector side (it faces the case middle); B.Cu faces the
left end wall. The connector's footprint origin (its pin 1) sits at (FX0, FY0): footprint (fx, fy) -> board (FX0 + fx, FY0 - fy).
Its 25 mm square front overhangs the board's sides by 0.7 mm, and the board stops 0.2 mm short of the wall.
Wire pads J2 1-5, matching the main board's J3 1-5: 1 mic common, 2 mic +, 3 earpiece -, 4 earpiece +, 5 shell (Clear-Com order).
"""
C = []
def comp(ref, lib_id, value, fp, pins, block, pcb=None, mpn="", desc="", dnp=False):
    C.append(dict(ref=ref, lib_id=lib_id, value=value, fp=fp, pins=pins, block=block, pcb=pcb, near=None, mpn=mpn, desc=desc, dnp=dnp))

W, H = 23.6, 20.5
FX0, FY0 = 4.82, 17.58             # connector pin 1; its panel line (footprint y 17.78) is 0.2 below the board edge
WX = FX0 + 17.48                   # wire pads in the strip beside the connector body
B = "XLR"
comp("J1", "Connector_Audio:XLR4_Ground", "NC4MAH", "Connector_Audio:Jack_XLR_Neutrik_NC4MAH_Horizontal",
     {"1": "MIC_COM", "2": "MIC", "3": "EAR_N", "4": "EAR_P", "G": "SHELL"}, B, pcb=("F", FX0, FY0, 0), mpn="Neutrik NC4MAH",
     desc="XLR-4 male, A series, right-angle PCB mount, rear panel mount (one 2.9 mm PLASTITE screw)")
comp("J2", "Connector_Generic:Conn_01x05", "To main J3", "Connector_PinHeader_2.54mm:PinHeader_1x05_P2.54mm_Vertical",
     {"1": "MIC_COM", "2": "MIC", "3": "EAR_N", "4": "EAR_P", "5": "SHELL"}, B, pcb=("F", WX, FY0 + 1.6, 0), mpn="Wire pads (no part)",
     desc="Five wires, pad for pad, to the main board's J3 (1 mic common, 2 mic +, 3 ear -, 4 ear +, 5 shell)")

BLOCKS = [("XLR", "Headset XLR-4 (Clear-Com wiring) on its carrier, wired 1:1 to the main board's J3")]
NETS = sorted({n for c in C for n in c["pins"].values() if n})
# routes in the connector's footprint frame (fx, fy), each (net, layer, points)
ROUTES = [
    ("MIC_COM", "B", [(17.48, -1.6), (16.88, -2.2), (0.6, -2.2), (0.0, -1.6), (0.0, 0.0)]),
    ("MIC",     "B", [(17.48, 0.94), (16.0, 2.66), (3.17, 2.66), (3.17, 5.08)]),
    ("EAR_N",   "B", [(17.48, 3.48), (15.0, 3.48), (12.4, 5.08), (10.79, 5.08)]),
    ("EAR_P",   "F", [(17.48, 6.02), (16.0, 4.6), (16.0, 1.4), (13.96, 0.0)]),
    ("SHELL",   "B", [(17.48, 8.56), (8.5, 8.56), (6.98, 7.04), (6.98, 5.08)]),
]
