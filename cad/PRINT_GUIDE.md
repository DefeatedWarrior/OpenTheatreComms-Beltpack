# OpenTheatreComms beltpack case, rev C (tall): print guide

The STLs are in the case's own frame. Rotate each one in the slicer to the orientation below.
Start with the test coupons (test_coupons/, see their README): about an hour, and they tell you whether the clearances suit
your printer before you print the full parts.

**No part needs supports.** Every overhang was checked (faces steeper than 45 degrees that aren't on the bed); what's left is
short bridges and slopes, listed below.

## Belt plate and clip (latest)

- **New belt plate:** 3.75 mm thick, it slides up two full-length T rails (left x -21 and right x 31.5; the right one stops
  under the dial window) from below until the rails' bottom ends stop it, and the M3 x 6 thumb screw keeps it from sliding
  back off. The rails carry the weight, not the screw. It rides 1.75 mm off the case back so it clears the TPU bands.
- **Belt clip:** a pad on the outside has two M4 x 4 heat-set inserts 15.9 mm (5/8 in) apart, the common 2-hole holster
  clip pattern (e.g. QuickClip Pro Hybrid or a Hazmat Tough Clip: 25 mm wide, for belts up to 45 mm). Or print belt_clip
  (PETG; nylon or PC if you have it) and bolt it to the same holes with M4 x 8 button heads. Print the clip on its side.
- **2 mm more battery:** the pack stands 2 mm proud of the case back (the plate has a channel for it), so the cell space is
  14 x 40.4 x 50.2 mm. A 124050 still fits with a 2 mm foam pad behind it.
- **Lanyard:** a window at the plate's bottom left.
- Reprint belt_plate, belt_clip, back_shell (the rails), battery_pack, battery_lid and tpu_bottom.

## Push-in battery

- **The pack pushes straight in now.** No hooks or snap tooth (they meant hinging it in top-first, and it couldn't seat
  pushed straight). The belt plate has four pads that hold the pack flush against the spring pins (at their 4.0 mm working
  height), a small bump each side clicks into a dimple so it can't drop out with the plate off, and the two ribs that hold
  the dock board down run back to the pack's back face through notches under the opening. A finger scoop under the
  opening (hidden by the belt plate) lets you pull it out by its bottom edge. Reprint battery_pack, back_shell and
  belt_plate; the glued lid is unchanged.

## Enclosed screws

- **No screws at the top edge any more.** The top plate's edge is chamfered and covered by the TPU cap, so a counterbore
  there always broke out. Now:
  - The **top plate is held by four M2 x 5 pan-head self-tappers going in sideways** through the front and back walls at
    x +/-25.5, 3.6 mm below the top (under the TPU cap's side band), into lugs under the plate. Each hole is wholly in the
    wall and the lug, and the screws pull the walls onto the plate. No inserts for the top plate any more.
  - The **four end screws** (top plate into the dial hoods) moved 1.6 mm inward, still inside the top PCB's notches, and
    their heads sit at the bottom of pillars under the plate, just above the PCB, wrapped in the pillar and the hood. A
    slim screwdriver reaches them down the counterbore. Still M2 x 6 pan heads.
- **Dial cups marked:** L and R debossed under each cup's floor.

## Dial bearing

- **Knocks on a dial go into the case, not the encoder.** The PETG hub's stem now runs 1.4 mm below the dial into a collar
  in the dial cup's floor, 0.25 mm clear all round. A sideways hit moves the dial 0.25 mm and then the cup (captured in the
  end wall's groove) takes the load, instead of the encoder shaft levering on the top PCB's solder joints. Reprint
  hub_left/right and dial_cup_left/right only.

## Fit pass: what changed from the sealed-pack zip

- **Top-plate screws fully enclosed:** the four screws into the front and back walls moved 0.8 mm inward, so their inserts
  sit wholly in PETG, and they were M2 x 4 pan heads in counterbores (superseded: see Enclosed screws above). The two end
  screws into the dial hoods are pan heads in counterbores too, sunk 0.8 mm from the bottom of the plate.
- **Two clamp screws up high** tie the halves together beside the dial cups (x +/-15.5, 8 mm under the top PCB): an M2
  insert in a short front boss just behind the main PCB, and a back-shell tube with the head sunk deep in it, so it takes
  an M2 x 6 (you need a slim screwdriver about 20 mm long to reach it).
- **No standoff:** S3 and the M2 x 18 standoff are gone. H1 takes an M2 x 6 self-tapper like H2 to H5, and a printed post
  (h1_post, a tube printed on end) sits on a stub on the back wall and presses the main PCB down round the screw head.
- **Power button** is flush with the TPU bumper's face (1.9 mm further out) with 0.15 mm more clearance all round.
- **H3 shelf:** 1.2 mm clear of the face-button strip now (the flange notch is bigger), so nothing should need cutting.
- **Dock contact board** turned the way its design has it (socket toward the main board, beside J12 rather than facing
  it) and moved back and left so it sits wholly in the back half, pads and all. The SH cable makes a flat U-turn from J12.
- **Light baffles:** a tube under the top plate round each status light pipe, down to the top PCB, so the status colours
  don't bleed into the talk keys.

## Tall pass: what changed from the first rev C print

- **13 mm taller.** Everything above the main PCB moved up 13 mm (top PCB, keys, OLED, dial hoods, top cap); the main PCB,
  the bottom and the battery stay put. The top board now clears the main board's J4 plug with room for the cable (it hit
  it before), and the case is 94.8 mm tall overall (was about 82).
- **Dials 20 mm tall** (were 11.4), sides 8 degrees off vertical, 30 mm across the top. They're hollow, round the encoder's
  7 mm bushing and shaft.
- **Hub on the D-flat.** The EC11N's shaft is 6 mm with a 4.5 mm D-flat on its last 7 mm, under a 10 mm M7 bushing. The shaft
  end now sits 0.2 mm inside the dial's bottom face, so the PETG hub grips the whole flat with a D-bore (6.2 mm, 4.68 mm
  across the flat, 6.9 mm long). Print the hub on its big flat end so the D comes out accurate.
- **USB-C opening 10.0 x 4.4 mm** (was 9.3 x 3.7), and the overmold pocket 13.4 x 7.8 (was 12.8 x 7.2). The flap follows.
- **Bottom joint is a 45-degree scarf.** Across the bottom the front half takes the lower half of the wall and the back half
  the upper half, meeting on a 45-degree slope: no tongue or groove there, so nothing to support or clean out. The tongue,
  groove and seal cord stay up the two round ends only.
- **H3 post:** it now sits on a 45-degree shelf that rises from a rib on the wall just left of the Function button, so the
  slicer has no reason to bridge support over the button hole. The Function button's flange has a small notch to clear it,
  and the squiggly links between the face buttons moved below centre.
- **Top PCB supported:** the top plate has a pad round each of the board's end notches, so the end screws clamp the board
  flat between the pad and the dial hood's floor (before, they pulled the board's ends up toward the plate). Six short
  45-degree ledges on the front and back walls carry the board's long edges from below.
- **Main PCB posts are self-tapping:** 1.7 mm pilot holes, no inserts. Only S2 and S4 (the back-half screws) and the top-plate
  posts keep inserts.
- **Talk keys in pairs:** 1+2 and 3+4 are each one part, numerals included (change to opaque filament at 4.4 mm, the top of the caps), joined by one squiggly link at the flange in front of the gap, so they
  don't rattle but each key still clicks on its own.
- **Dial cups are captive:** the top of each end wall is 1.8 mm higher, with a groove round its inside. The cup's floor edge
  slides into the front half's groove and the back half closes over it, so the cups can't fall out. The groove has a
  45-degree ceiling: no support.
- **Sealed battery pack:** the cell's leads now go straight through three 2 mm holes in the tray's front wall into the
  pad board's plated holes (soldered on its front), instead of round the side through a slot; they run down the cell's
  front face in the 1.5 mm in front of it, so use 26 AWG silicone wire and no foam pad. The tray's rim steps down 0.6 mm at
  the back and the lid's flange sits on it, flush: glue the lid on (thin CA or epoxy on the step and the plug's edges). Two
  ridges on the lid click into the side walls to hold it while the glue sets.
- **Battery size unchanged:** the extra height is all above the main PCB and the dials, so it doesn't help the cell. The pack still
  takes a 124050 cell.

## What changed from rev B

- **The main PCB slides straight in.** The case now splits through the dial axes, so the front half ends at the widest point
  of the round ends. Lift the board about 2.5 mm so the USB-C, jack and lamp noses clear the bottom wall, slide it in from the
  back, then drop it onto its five bosses. Fit the XLR and stick both antennas in first; fit the dock contact board after.
- **Drop protection:**
  - **Thicker walls, bigger edges.** The front, both round ends and the bottom grew 0.6 mm outward: walls are 2.8 mm there
    (were 2.2) and the edge chamfers are larger. Nothing inside moved; the top face and the back (pack, belt plate) are as
    before. The case is now about 106 x 78 mm before the TPU.
  - **TPU end bumpers.** The TPU bottom cap now runs up both round ends as a 1.6 mm bumper, to the bottom of the dial opening,
    where a lip hooks over the sill. The corners and ends, where most drops land, are all TPU now. The dials sit about 2 mm
    inside the bumper, so they don't take the hit either.
  - **Tongue and groove** up both round ends of the joint (tall pass: a 45-degree scarf across the bottom instead): a 1 x 1.5 mm
    tongue on the front half in a groove in the back half, so a knock can't shear the halves apart or open a gap.
  - **Raised top rim.** The top TPU cap's rim stands 2.4 mm above the top face, 0.8 mm above the keycaps, so a face-down drop
    lands on TPU and not on the keys. The OLED was already below the surface.
  - **Gussets** on the five main-PCB bosses (four 45-degree ribs each, two on H3 where the Function button sits).
  - **Screw S4** moved to the bottom-left corner (it was above the XLR, where its boss floated). Both corner screws now seat
    in flat counterbores on the sloping ends, under the TPU bumpers.
- **Slim XLR.** The D-type is replaced by a Neutrik A-series **NC4MAH** (right-angle PCB mount) on a small carrier PCB
  (kicad/xlr_carrier_pcb). It mounts from inside: its 25 mm square front sits in a pocket on the floor, the round nose comes
  through a 22 mm hole, and one 2.9 mm self-tapping screw goes up through the bottom into its ear. No flange outside, so the
  bottom stays flat; the TPU cap just has a round hole for the nose and two small holes for the screw head. The carrier stands
  upright on the left-end side of the connector; five wires go from its pads to the main board's J3, 1 to 1.
- **Encoder shafts stay full length.** (Tall pass: the hub now grips the D-flat, see above.)
- **No thin bands or knife edges at the ends.** The case is open round each dial. A printed **dial hood** covers each dial from
  above and forms the end of the case up to the TPU cap: one solid L-section piece, screwed under the top PCB through the
  board's end notches by the top plate's end screws. A printed **dial cup** closes off the inside below, so no board shows.
- **OLED locator:** four L-shaped lugs under the top plate hold the glass square under its window.
- **Bigger buttons.** Talk keys are squircles (about 11 x 17 and 12 x 15 mm, were 13 and 10 mm round). Back and Menu are 11 mm
  round (were 9), Function a 16 x 11 pill (was 20 x 8). Power is a 9 x 6.5 oval (was 5 mm round).
- **USB-C is enclosed.** The opening hugs the plug shell, with a pocket for the cable's overmold so the plug seats fully.
- The battery cell stands on end (40 wide, 50 tall) to clear the XLR and the right encoder shaft. The belt plate rails start
  3 mm higher.

- **Sealing pass** (splash, sweat and haze resistance; not waterproof: the jack, XLR, dock pads, lamp, power button and the
  three front buttons still have small gaps):
  - **USB-C flap:** a TPU flap on the bottom cap, hinged on a thin strip, plugs the USB-C opening. Lift it with a fingernail
    in the notch.
  - **Joint seal:** the groove along the joint is deeper and takes a 1 mm silicone cord, which the tongue squeezes. It runs
    up both round ends (tall pass: the bottom is a scarf joint with no groove).
- **Battery lock:** the belt plate (which is also the battery door) now locks with an M3 thumb screw at its top right into a
  heat-set insert in the back shell, so it can't slide off and drop the pack. Undo the screw to slide the plate down.
- **Top plate inserts:** its four screws go into M2 heat-set inserts in the wall bosses instead of self-tapping into PETG, so
  it can be opened as often as you like.
- **Lanyard point:** the belt plate is 2.2 mm longer at the bottom, with a 14 mm window and a bar under it for a lanyard,
  strap or small carabiner.

- **Print pass:**
  - **Top-plate screw bosses:** the top PCB sits 0.25 mm under them, so nothing can build up to them from below. They now sit
    half in the wall, 2.6 mm proud of it (were 3.5), with a 45-degree chamfer underneath: what's left is a 2.1 mm ledge.
  - **Front recess:** its top wall slopes out at 45 degrees instead of a 2.6 mm ceiling, the thickened wall behind it has a
    45-degree bottom edge instead of a 2 mm ledge. The button holes stay plain round and pill shapes; they print as short arches.
  - **Still there, all short:** the 42 mm bridge over the battery opening is hidden behind the pack; holes up to 4.2 mm print as arches.
- **Print pass 2:**
  - **Insert posts:** every post that sticks out sideways from a wall now has a 45-degree gusset under it, running from low on
    the wall up to the post's tip, so the printer works out from the wall instead of starting in mid-air (main PCB posts, the
    belt-lock post). The corner screw posts S2 and S4 run just above the floor, so they get a solid web down to it. The four
    top-plate posts can't have one (the top PCB is right under them) and keep their chamfered 2.1 mm ledge.
  - **Back shell corner:** the inner bottom corners of the dial openings are now 45-degree gussets, so the strip of back wall
    over the battery opening joins the side through about 6 mm of wall (it was 1.6 mm).
- **Hollow battery tray:** the tray was a closed box (the cell couldn't go in). It's now open at the back, with a separate
  1.6 mm lid that presses in flush with the case back; the belt plate covers it in use. The cell's three wires go through a
  slot in the tray's front to the pad board.
- **Bigger battery:** the pack's cell space is now 40.4 x 50.2 x 13.5 mm (was 10.4 deep): the tray's back wall is 1.6 mm at
  its thinnest instead of 4.7. That takes a 12 x 40 x 50 cell (124050, about 3000 mAh) (pack pass: 12 mm cell plus 1.5 mm in front for its leads; no
  foam). Nothing else moved. Wider or taller would mean moving the encoders, dial cups, XLR or belt rails.
- **Buttons pass:**
  - **Talk keys read 1 2 3 4 from left to right as you look down at the pack on your belt** (they read 4 3 2 1 before). The
    firmware's Talk 1 is the switch at the end on your left as worn (the top PCB's switch at x = +37.5 in the model).
  - **Back, Function and Menu are one PETG button strip**, like a moulded one: each button floats in its own hole on a flange
    behind the wall and clicks its own switch, and one squiggly link (0.9 mm wide, 0.5 mm thick) joins each button to the
    next. The links flex for the press but stop the round buttons spinning. The one-piece TPU keypad was too stiff. Each
    button has an engraved symbol sized for a 0.4 mm nozzle (1 mm strokes, 0.6 mm deep): an arrow on Back, FN on Function,
    three bars on Menu. The tops sit 1.1 mm below the front.
- **Keycaps:** translucent caps with big (about 9 mm) raised numerals (part of the cap file now) in an opaque filament, so a key reads
  as a dark figure on a glowing cap when lit, and still reads unlit. No more engraving.

## Materials

- **Translucent PETG** (natural or clear): keycaps_1_2 and keycaps_3_4
- **Opaque PETG** (black reads best, lit or unlit): the keycap numerals, by a filament change at 4.4 mm
- **PETG:** front shell, back shell, top plate, belt clip, both dial cups, both dial hoods, battery pack and its lid, belt plate, H1 post, dial
  hubs, power plunger, front_buttons (the Back/Function/Menu strip)
- **TPU 95A:** tpu_top (top cap), tpu_bottom (bottom cap with the end bumpers and USB flap), knob_left, knob_right (dial tyres)

## Orientation

| Part | Orientation | Notes |
|---|---|---|
| front_shell | Standing on its bottom face | Bridges up to 7 mm (USB overmold pocket); the bottom scarf, H3 shelf, top PCB ledges and cup grooves are all 45-degree slopes |
| back_shell | Standing on its bottom face, with a brim | One 42 mm bridge along the top edge of the battery opening, hidden behind the pack; the bottom scarf and cup grooves are 45-degree slopes |
| top_plate | Face down | Shallow OLED recess and short slopes only |
| dial_cup_left, dial_cup_right | Floor down | Nothing overhangs |
| dial_hood_left, dial_hood_right | Floor down (rim up) | A 0.4 mm ledge at the board edge only |
| battery_pack | Front face down (open back up) | The pad-board recess and wire holes are on the bed side; nothing overhangs |
| battery_lid | Flange (outer) face down | Nothing overhangs |
| belt_clip | On its side (a 25 mm face down) | So the layers run round the bend; 5 walls, 50% infill |
| h1_post | Standing on end | A plain tube: nothing overhangs |
| belt_plate | Outside face (the clip pad) down | The T slots are 5.4 mm wide bridges over the stems; the pack channel is open-faced |
| keycaps_1_2, keycaps_3_4 | Flange down (the link is the first 0.5 mm on the bed); the numerals are part of the file | Nothing overhangs. Translucent PETG at 100% infill (infill shows through otherwise). Add a filament change at 4.4 mm (the top of the caps; layer 23 at 0.2 mm) to opaque PETG, or paint everything above 4.4 mm in the AMS colour tool, so the numerals print dark |
| front_buttons | Back down (flat on the bed), symbols up | The links are the first 0.5 mm on the bed; the only overhangs are the 4 mm switch pockets in the back. For coloured symbols on an AMS, change filament at 4.2 mm: every symbol's floor is on that layer (0.2 mm layers), so everything up to 4.2 mm is the symbol colour and the button tops above it the main colour |
| hub_left, hub_right | Big flat end down | Nothing overhangs; the D-bore prints vertical |
| power_plunger | On its side | Short slopes only |
| knob_left, knob_right (TPU) | Wide end down | Nothing overhangs |
| tpu_top, tpu_bottom (TPU) | Open side up, with a 5 mm brim | Outer edges are 45-degree chamfers, so nothing overhangs at the bed. tpu_bottom is a U about 60 mm tall with the end bumpers: print it slowly (TPU at 20–25 mm/s); the only ledge is the 1.2 mm lip at the top of each bumper. 1.6 mm walls = four 0.4 mm lines |

The back shell and belt plate each have one zero-length edge in the mesh (the pole of the latch dimple); the slicer repairs it
on import with no change to the shape.

## Hardware

- 2 x M2 heat-set inserts in the front half for the back-half screws (S2 and S4 at the bottom corners), plus 2 for the clamp screws
- 5 x M2 x 6 pan-head self-tapping screws holding the main PCB down (H1 to H5, straight into the plastic posts; the board's holes are 2.2 mm, M2 only). H1 takes the same screw
- 1 x M3 x 4 heat-set insert (4.2 mm hole) for the belt plate lock, pressed into the back shell from outside
- 2 x M2 x 12 screws for those two (S2 and S4, both at the bottom corners, under the TPU bumpers)
- 2 x M2 heat-set inserts and 2 x M2 x 6 pan-head screws for the high clamp screws (inserts in the front bosses, screws from the back)
- 4 x M2 x 5 pan-head self-tapping screws, sideways through the front and back walls into the top plate's lugs, under the TPU cap's side band
- 2 x M4 x 4 heat-set inserts (5.6 mm hole) for the belt clip pad, and 2 x M4 x 8 button-head screws
- A 2-hole steel holster clip with 5/8 in (15.9 mm) hole spacing (optional: the printed belt_clip uses the same holes)
- 1 x M3 x 6 knurled thumb screw, head no more than 8 mm across and 3.5 mm tall, for the belt plate lock (an M3 x 6 pan-head
  screw works too, with a screwdriver). No longer than 6 mm
- About 120 mm of 1 mm silicone cord for the joint seal (two lengths, one up each end)
- 4 x M2 x 6 pan-head self-tapping screws through the top plate and the top PCB's end notches into the dial hoods
- 4 x M2 x 5 self-tapping pan-head screws holding the top PCB onto the top plate's four posts
- 2 x 4.7 mm lengths of 2.4 mm clear acrylic rod (status light pipes); 1.5 mm double-sided foam tape under the OLED glass
- 1 x 2.9 mm self-tapping pan-head screw, about 6.5 mm long, for the XLR (Neutrik's PLASTITE type for plastic housings)
  through whichever of the two front holes lines up with your connector's ear

## Assembly notes for sealing

- **Front buttons:** put the strip into its holes from inside the front half before the main PCB goes in; the flanges stop
  it falling out the front, and the main PCB's switches sit just behind it.
- **Dial cups:** slide each cup's floor edge into the groove at the top of the front half's end wall before closing the case;
  the back half captures the other side.
- **Joint seal:** press a length of silicone cord into the back half's groove up each round end before closing the case.
- **USB flap:** it's printed shut; flex it open a few times before first use so the hinge loosens.

## Assembly notes for drops

- **U.FL plugs:** after clicking both antenna leads onto J5 and J6, put a dab of hot-melt glue or a strip of Kapton over each
  plug, so a knock can't pop them off.
- **Cell:** the glued lid holds the cell against the back of the tray; its leads fill the 1.5 mm in front. No foam pad
  (there's no room for one now).
- **XLR wires:** twist the five wires together and tie them to the carrier's top edge with a small zip tie or a dab of
  hot-melt, so a yanked cable or a drop doesn't load the solder joints on J3.
- **Fitting the bottom TPU:** stretch the bottom band over the bottom first, then roll each end bumper up the end until its
  lip clicks over the sill of the dial opening.
- **Other openings:** the bottom wall is 2.8 mm now, plus 1.6 mm of TPU: use 3.5 mm headset plugs with at least 4.5 mm of
  slim neck, and the dock's spring pins need to reach 1.8 mm into the pad windows (were 1.2).

## Files

- parts/: the 21 printed parts
- xlr_carrier_pcb/: Gerbers for the XLR carrier board (2 layers, 1.6 mm, 23.6 x 20.5 mm)
- test_coupons/: fit-test sections cut from the real parts, with their own README
- step/beltpack_final.step: the full assembly, for checking or editing in CAD
- OpenTheatreComms_beltpack_assembly.pdf: step-by-step assembly
