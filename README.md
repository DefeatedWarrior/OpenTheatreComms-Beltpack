# OpenTheatreComms beltpack

An open, DIY full-duplex wireless theatre intercom beltpack in the spirit of the Hollyland Solidcom M1 and Clear-Com FreeSpeak II.
It uses an ESP32-S3 with an LR2021 radio on 915–928 MHz (Australia), talks to PoE base stations over a 20 ms TDMA frame,
and is 3D printed and hand-assembled.

This repository is the hardware: the case and its CAD model, and the KiCad projects for the beltpack's boards and the
base station carrier. **The firmware is in its own repository,
[OpenTheatreComms-Firmware](https://github.com/DefeatedWarrior/OpenTheatreComms-Firmware)**: the beltpack and base
station firmware and the mixer server. The [flasher](https://defeatedwarrior.github.io/flasher.html#beltpack) installs it
on a beltpack from the browser.

![Render sheet](renders/beltpack_final_sheet.png)

## What's here

| Path | Contents |
|---|---|
| `kicad/` | The six v1 boards as finished KiCad projects: schematic, routed board, `fab/` outputs (Gerbers, drill, BOM, placement, assembly drawings) and a README each, plus the enclosure STEP for KiCad's 3D viewer. See [kicad/README.md](kicad/README.md) |
| `cad/final_bp.py` | CadQuery model of the whole beltpack: shells, TPU caps, dials, keys, both PCBs and every bought part as a datasheet envelope |
| `cad/geom.py` | Shared shape helpers (the curved pill plan, edge fillets, the flat-top frame) |
| `cad/clash.py` | Pairwise interference check across all 71 parts |
| `cad/export_boards.py` | KiCad hand-off: DXF outlines with true arcs, placement layers and dimensioned drawings |
| `cad/make_kicad.py`, `cad/make_enclosure_ref.py` | Build the original KiCad starter projects (outlines and placement guides only) into `cad/out/kicad_starter/` (needs KiCad's `pcbnew` Python module), and the enclosure STEP in `kicad/3d/` |
| `cad/section.py`, `cad/size_table.py` | Section drawings and the placement CSV |
| `cad/out/beltpack_final.step` | Full assembly (STEP) |
| `cad/out/stl/` | Every printed part as STL |
| `cad/out/kicad/` | Board outlines (DXF), drawings, placement CSV |
| `renders/` | Render sheet and individual renders |
| `viewer/` | Interactive three.js viewer (open `viewer/index.html` from a local web server) |

How the whole system works is in the firmware's
[ARCHITECTURE.md](https://github.com/DefeatedWarrior/OpenTheatreComms-Firmware/blob/main/docs/ARCHITECTURE.md); the BOM
and the open decisions are in the [architecture doc](https://claude.ai/artifact/WxYNr5Pqa9sfHdBBrxbrdB). The [3D viewer](https://claude.ai/artifact/3vzgMREVLjprdXMhVy1U9x)
is the same page as `viewer/`.

## The pack

- **Size:** 105 × 77 × 30 mm shell (108 × 81 × 35 mm with the TPU caps, 39 mm deep with the belt plate). The back follows a 400 mm radius to sit on the hip.
- **Controls:** four talk keys and a 1.3 in OLED on the flat top, a detented dial at each round end, Back / Function / Menu in a recessed panel on the front.
- **Bottom:** XLR-4 male (D-type), power button, USB-C, 3.5 mm TRRS, flashlight.
- **Power:** a 104050 Li-ion pack (2500 mAh) forms the back of the case; the belt plate slides up its rails and locks it in.
- **Boards:** a curved top PCB (99.8 × 26.5 mm) under the keys carrying the OLED and both encoders, and a vertical main PCB (87.5 × 64.5 mm) carrying the MCU, radio, codec, power and connectors. A 10-way JST SH cable links them.
- **Radio:** an Elecrow LR2021 module on 915–928 MHz with switched antenna diversity: a pSemi PE4259 picks between two flex antennas, one inside each round end, every frame.

## The boards

| Folder | Board | Size | Build |
|---|---|---|---|
| `kicad/main_pcb/` | Beltpack main board behind the front: ESP32-S3, LR2021 radio, codec, power, connectors | 87.5 × 64.5 mm | 4 layers, 1.6 mm |
| `kicad/top_pcb/` | Beltpack top board under the keys: OLED, four keys, six RGB lights, both dials, IO expander | 99.8 × 26.5 mm | 2 layers, 1.6 mm |
| `kicad/pack_lid_pcb/` | Battery pack pad board (spring-pin contacts) | 24 × 8 mm | 2 layers, 0.8 mm |
| `kicad/dock_contact_pcb/` | Dock contact board in the case bottom | 22 × 11 mm | 2 layers, 0.8 mm |
| `kicad/xlr_carrier_pcb/` | Carrier for the headset XLR (Neutrik NC4MAH), upright beside it | 23.6 × 20.5 mm | 2 layers, 1.6 mm |
| `kicad/base_pcb/` | Base station carrier for the ESP32-P4-NANO | 150 × 90 mm | 2 layers, 1.6 mm |

Every board passes DRC with 0 errors and 0 unconnected pads. Each folder's README covers the board's files, its circuit
and what to check before ordering; the firmware's pin maps follow these schematics.

## Firmware

[OpenTheatreComms-Firmware](https://github.com/DefeatedWarrior/OpenTheatreComms-Firmware) (MIT) has the beltpack
firmware (ESP-IDF, ESP32-S3), the base station's cell logic, the Go mixer server and the board test apps, with
[bring-up steps](https://github.com/DefeatedWarrior/OpenTheatreComms-Firmware/blob/main/docs/BRINGUP.md) for each board.
Install the beltpack firmware from the [flasher](https://defeatedwarrior.github.io/flasher.html#beltpack) in Chrome or
Edge, or build it with ESP-IDF v6.1.

## Rebuilding

Needs Python 3 with `cadquery`, `ezdxf`, `matplotlib` and `Pillow`.

```sh
cd cad
python3 final_bp.py       # model, STEP, GLB, STLs, parts_final.json (about a minute)
python3 clash.py          # interference check: expect "CLASHES: 0"
python3 export_boards.py  # DXFs and drawings into out/kicad
python3 section.py        # section drawings
python3 size_table.py     # placement.csv
python3 build_viewer.py   # viewer/index.html + viewer/beltpack.json
python3 make_enclosure_ref.py                            # the enclosure STEP in ../kicad/3d
python3 make_kicad.py      # the original starter projects in out/kicad_starter (needs KiCad 7+)
```

## Status

All six boards are laid out and routed. The v1 order (two beltpacks and a base station: every board but the XLR
carrier) went in with leaded HASL, and the first beltpack was assembled on 3 December 2026; it runs the firmware's
audio, controls and setup mode, and its radio link is being brought up. Not a released design yet.

The CAD model is the reference the boards were laid out against. A few part envelopes are typical sizes still to check
against the exact parts you buy: the PEC12R body height, the XLR D-flange and depth, USB4105, the PTS815 height variant, the side tact switch,
the JST SH bodies and where the OLED panel's active area sits on its glass. See `cad/out/kicad/README.md`.
