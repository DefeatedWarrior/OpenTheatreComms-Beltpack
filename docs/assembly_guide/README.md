# Assembly guide

`index.html` is a self-contained interactive assembly guide for every OpenTheatreComms v1 board (beltpack main, top,
dock contacts, pack lid, and the base station): steps in hand-assembly order, clickable board maps, tick-off and
"not fitted" toggles saved in the browser, polarity markers, reflow notes, a final test, and a tab of parts shared with
the Ghostlight Node, the DMX tester and Ghost Relay.

Rebuild from the KiCad files (paths inside the scripts point at this repo and a Ghostlight checkout):

```sh
python3 extract.py      # boards_raw.json: footprints, pads, outlines, schematic pin names
python3 build_data.py   # guide_data.json: parts, fit status, polarity, shared badges
python3 build_steps.py  # guide_full.json: the steps
python3 chain.py        # closed board outlines
python3 assemble.py     # index.html from template.html
```

Polarity is derived from the schematic pin names (K, A, VDD, pin 1) and the pad positions in each `.kicad_pcb`.
Not confirmed from a datasheet: which corner the LTST-C19HE1WT RGB LEDs and WS2812B-Mini-V3J LEDs mark as pin 1,
whether the HX4259, USBLC6-2SC6 and AP63205 carry a visible pin-1 dot, and the LR2021 module's pin-1 mark.
