# Beltpack XLR carrier board, rev 1.0

Holds the headset XLR-4, a Neutrik A-series **NC4MAH** (4-pin male, right-angle PCB mount), in case rev C, and turns its
pins into five wire pads for the main board's **J3**. It replaces the D-type XLR, which was too deep and needed an outside
flange.

![Connector side](fab/xlr_carrier_pcb_front.png)

| | |
|---|---|
| Size | 23.6 x 20.5 mm, 1.6 mm FR4, 2 layers, HASL (leaded is fine) |
| Connector side (F) | NC4MAH footprint (KiCad `Connector_Audio:Jack_XLR_Neutrik_NC4MAH_Horizontal`): pins 1 and 4 on 1.6 mm holes, 2, G and 3 on 1.2 mm, two 1.6 mm holes for its locating pegs. The connector's nose overhangs the bottom edge by 2.9 mm |
| Wiring side (B) | Five wire pads (0.9 mm holes, 2.54 mm pitch) along the right edge, with a legend |
| DRC | 0 errors, 0 unconnected. Two warnings: the footprint libraries aren't in the project's library table |

## Wiring

Pad for pad to the main board's J3, about 60 mm of thin stranded wire (28 AWG or so, twisting 2+1 and 3+4 helps):

| Carrier pad | XLR pin | Signal (Clear-Com) | Main J3 |
|---|---|---|---|
| 1 | 1 | Mic common | 1 (GND) |
| 2 | 2 | Mic + | 2 (XLR_MIC) |
| 3 | 3 | Earpiece − | 3 (XLR_EAR_N) |
| 4 | 4 | Earpiece + | 4 (XLR_EAR_P) |
| 5 | G (shell) | Shell | 5 (GND) |

## In the case

The connector goes in from inside the front half before the main PCB: its 25 mm square front sits in a pocket on the
floor, the round nose comes out through a 22 mm hole, and one 2.9 mm self-tapping screw (Neutrik's PLASTITE type for the
plastic housing, about 6.5 mm long) goes up through the bottom wall into its ear. The bottom wall has a hole at both
front corners of the square, so it works whichever diagonal your part's ears are on. The carrier stands upright on the
left-end side of the connector (its wiring side facing the end wall), with its pads toward the hip side; route the wires
up over its top edge and along to J3 on the back of the main board. Solder the wires to J3 after the main board is in.

Check your connector against this before ordering boards: the footprint and case pocket come from Neutrik's drawings and
the KiCad library (25 mm square front 7.5 mm deep, body 19.5 mm deep behind the panel, axis 12.5 mm above the board).
Test coupon 8 in `cad/coupons` checks the pocket and hole.

## Rebuilding

Generated from `pcb/pcb_xlr/design.py` with KiCad 7: `python3 make_sch.py`, `kicad-cli sch export netlist -o
out/xlr_carrier_pcb.net out/xlr_carrier_pcb.kicad_sch`, `python3 chknet.py out/xlr_carrier_pcb.net`, `python3 make_pcb.py`,
`python3 make_fab.py`.
