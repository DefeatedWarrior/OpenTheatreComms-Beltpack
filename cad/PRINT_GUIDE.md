# OpenTheatreComms beltpack case, rev C: print guide

The STLs are in the case's own frame. Rotate each one in the slicer to the orientation below.
Start with the test coupons (test_coupons/, see their README): about an hour, and they tell you whether the clearances suit
your printer before you print the full parts.

**No part needs supports.** Every overhang was checked (faces steeper than 45 degrees that aren't on the bed); what's left is
short bridges and slopes, listed below.

## What changed from rev B

- **The main PCB slides straight in.** The case now splits through the dial axes, so the front half ends at the widest point
  of the round ends. Lift the board about 6 mm so the USB-C, jack and lamp noses clear the bottom wall and its left end clears
  the S4 screw boss, slide it in from the back, then drop it onto its five bosses. Fit the XLR and stick both antennas in
  first; fit the dock contact board after.
- **Slim XLR.** The D-type is replaced by a Neutrik A-series **NC4MAH** (right-angle PCB mount) on a small carrier PCB
  (kicad/xlr_carrier_pcb). It mounts from inside: its 25 mm square front sits in a pocket on the floor, the round nose comes
  through a 22 mm hole, and one 2.9 mm self-tapping screw goes up through the bottom into its ear. No flange outside, so the
  bottom stays flat; the TPU cap just has a round hole for the nose and two small holes for the screw head. The carrier stands
  upright on the left-end side of the connector; five wires go from its pads to the main board's J3, 1 to 1.
- **Encoder shafts stay full length.** The dial hub pushes onto the round part of the 6 mm shaft: a 6.3 mm bore with three
  crush ribs, 10.6 mm long, with a 2.7 mm wall (rev B's was under 1 mm). Add a drop of CA if a hub ever slips.
- **No thin bands or knife edges at the ends.** The case is open round each dial. A printed **dial hood** covers each dial from
  above and forms the end of the case up to the TPU cap: one solid L-section piece, screwed under the top PCB through the
  board's end notches by the top plate's end screws. A printed **dial cup** closes off the inside below, so no board shows.
- **OLED locator:** four L-shaped lugs under the top plate hold the glass square under its window.
- **Bigger buttons.** Talk keys are squircles (about 11 x 17 and 12 x 15 mm, were 13 and 10 mm round). Back and Menu are 11 mm
  round (were 9), Function a 16 x 11 pill (was 20 x 8). Power is a 9 x 6.5 oval (was 5 mm round).
- **USB-C is enclosed.** The opening hugs the plug shell, with a pocket for the cable's overmold so the plug seats fully.
- The battery cell stands on end (40 wide, 50 tall) to clear the XLR and the right encoder shaft. The belt plate rails start
  3 mm higher.

## Materials

- **PETG:** front shell, back shell, top plate, both dial cups, both dial hoods, battery pack, belt plate, keycaps 1-4, front buttons (back,
  function, menu), dial hubs, power plunger
- **TPU 95A:** tpu_top, tpu_bottom (corner caps), knob_left, knob_right (dial tyres)

## Orientation

| Part | Orientation | Notes |
|---|---|---|
| front_shell | Standing on its bottom face | Bridges up to 7 mm (USB overmold pocket); the rest are short slopes |
| back_shell | Standing on its bottom face, with a brim | One 42 mm bridge along the top edge of the battery opening, hidden behind the pack |
| top_plate | Face down | Shallow OLED recess and short slopes only |
| dial_cup_left, dial_cup_right | Floor down | Nothing overhangs |
| dial_hood_left, dial_hood_right | Floor down (rim up) | A 0.4 mm ledge at the board edge only |
| battery_pack | Standing on one end | One 10 mm bridge over the cell cavity |
| belt_plate | Standing on its bottom edge | One 6.5 mm bridge |
| keycap_1 to keycap_4 | Flange down | Nothing overhangs |
| front_back, front_function, front_menu | On their side | Short slopes only |
| hub_left, hub_right | Big flat end down | Nothing overhangs; the bore and crush ribs print vertical |
| power_plunger | On its side | Short slopes only |
| knob_left, knob_right (TPU) | Wide end down | Nothing overhangs |
| tpu_top, tpu_bottom (TPU) | Open side up | Short arches over the bottom openings |

The back shell and belt plate each have one zero-length edge in the mesh (the pole of the latch dimple); the slicer repairs it
on import with no change to the shape.

## Hardware

- 7 x M2 heat-set inserts in the front half: 5 for the main PCB, 2 for the back-half screws (S2 at the bottom right, S4 above the XLR)
- 2 x M2 x 20 screws for those two, and 1 x M2 x 6 into the standoff (S3)
- 1 x M2 x 18 male-female hex standoff on the main PCB's H1
- 4 x M2 x 5 countersunk self-tapping screws for the top plate into the front and back walls, under the TPU cap band
- 4 x M2 x 8 countersunk self-tapping screws through the top plate and the top PCB's end notches into the dial hoods
- 1 x 2.9 mm self-tapping pan-head screw, about 6.5 mm long, for the XLR (Neutrik's PLASTITE type for plastic housings)
  through whichever of the two front holes lines up with your connector's ear

## Files

- parts/: the 23 printed parts
- xlr_carrier_pcb/: Gerbers for the XLR carrier board (2 layers, 1.6 mm, 23.6 x 20.5 mm)
- test_coupons/: fit-test sections cut from the real parts, with their own README
- step/beltpack_final.step: the full assembly, for checking or editing in CAD
