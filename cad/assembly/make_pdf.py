from reportlab.lib.pagesizes import A4
from reportlab.platypus import SimpleDocTemplate, Paragraph, Spacer, Image, Table, TableStyle, PageBreak, KeepTogether
from reportlab.lib.styles import getSampleStyleSheet, ParagraphStyle
from reportlab.lib import colors
from reportlab.lib.units import mm
from PIL import Image as PI

OUT = "OpenTheatreComms_beltpack_assembly.pdf"
ss = getSampleStyleSheet()
H1 = ParagraphStyle("h1", parent=ss["Heading1"], fontName="Helvetica-Bold", fontSize=20, spaceAfter=4, textColor=colors.HexColor("#1d2330"))
H2 = ParagraphStyle("h2", parent=ss["Heading2"], fontName="Helvetica-Bold", fontSize=13.5, spaceBefore=10, spaceAfter=4, textColor=colors.HexColor("#b03a2e"))
B = ParagraphStyle("b", parent=ss["BodyText"], fontName="Helvetica", fontSize=9.6, leading=13.2, spaceAfter=3)
SM = ParagraphStyle("sm", parent=B, fontSize=8.4, leading=11, textColor=colors.HexColor("#555b66"))
BUL = ParagraphStyle("bul", parent=B, leftIndent=12, bulletIndent=2)
NOTE = ParagraphStyle("note", parent=B, backColor=colors.HexColor("#fdf3e7"), borderColor=colors.HexColor("#e6b37a"), borderWidth=0.6, borderPadding=5, spaceBefore=4, spaceAfter=6)

def img(fn, w):
    iw, ih = PI.open(fn).size; return Image(fn, width=w, height=w * ih / iw)
def bullets(items): return [Paragraph(t, BUL, bulletText="•") for t in items]
def step(n, title, items, image=None, iw=78 * mm, note=None):
    body = [Paragraph(f"{n}. {title}", H2)] + bullets(items)
    if note: body.append(Paragraph(note, NOTE))
    if image:
        t = Table([[body, img(image, iw)]], colWidths=[180 * mm - iw - 4 * mm, iw + 4 * mm])
        t.setStyle(TableStyle([("VALIGN", (0, 0), (-1, -1), "TOP"), ("LEFTPADDING", (0, 0), (-1, -1), 0), ("RIGHTPADDING", (0, 0), (-1, -1), 0)]))
        return [t]
    return body

story = []
story += [Paragraph("OpenTheatreComms beltpack: case assembly", H1),
          Paragraph("Case rev C (tall: 13 mm higher than the first rev C print). Assumes the main PCB, top PCB and XLR carrier are built and tested, and every part is printed as the print guide says "
                    "(test coupons first). Do the steps in order: some parts can't go in once the next one is fitted.", B), Spacer(1, 3 * mm),
          img("exploded.png", 120 * mm), Spacer(1, 2 * mm)]

story.append(Paragraph("What you need", H2))
hw = [["Qty", "Part", "Where"],
      ["4", "M2 heat-set insert, 3 or 4 mm long (3.2 mm hole)", "Front shell: corner posts S2, S4 and the two clamp bosses up high (the main-PCB posts are self-tapping)"],
      ["1", "M3 x 4 heat-set insert (4.2 mm hole)", "Back shell, belt-plate lock, from outside"],
      ["2", "M4 x 4 heat-set insert (5.6 mm hole)", "Belt plate clip pad, from outside"],
      ["2", "M4 x 8 button-head screw", "Belt clip (printed, or a 2-hole 5/8 in steel holster clip)"],
      ["5", "M2 x 6 pan-head self-tapping screw", "Main PCB at H1 to H5, straight into the plastic posts"],
            ["2", "M2 x 6 pan-head machine screw", "Clamp screws, back shell into the front inserts (high up)"],
      ["2", "M2 x 12 screw", "S2, S4: back shell into the corner posts"],
      ["4", "M2 x 5 self-tapping pan-head screw", "Top PCB onto the top plate's posts"],
      ["4", "M2 x 6 pan-head self-tapping screw", "Top plate and top PCB into the dial hoods (heads sunk deep in the plate)"],
      ["4", "M2 x 5 pan-head self-tapping screw", "Sideways through the front and back walls into the top plate's lugs"],
      ["1", "2.9 x 6.5 mm self-tapping pan-head screw (PLASTITE type)", "XLR ear, through the bottom"],
      ["1", "M3 x 6 thumb screw (head up to 8 mm x 3.5 mm)", "Belt-plate lock. No longer than 6 mm"],
      ["~120 mm", "1 mm silicone cord", "Joint seal, up the two round ends only"],
      ["2 x 4.7 mm", "2.4 mm clear acrylic rod", "Status light pipes"],
      ["", "1.5 mm double-sided foam tape", "Under the OLED glass"],
      ["~5 x 60 mm", "Thin stranded wire, about 28 AWG", "XLR carrier to main J3"],
      ["", "CA glue, hot-melt glue, Kapton tape, a small zip tie", ""]]
TC = ParagraphStyle("tc", parent=B, fontSize=8.4, leading=10.4, spaceAfter=0)
TH = ParagraphStyle("th", parent=TC, fontName="Helvetica-Bold", textColor=colors.white)
hw = [[Paragraph(c, TH if r == 0 else TC) for c in row] for r, row in enumerate(hw)]
t = Table(hw, colWidths=[18 * mm, 80 * mm, 82 * mm], repeatRows=1)
t.setStyle(TableStyle([("FONT", (0, 0), (-1, 0), "Helvetica-Bold", 8.6), ("FONT", (0, 1), (-1, -1), "Helvetica", 8.4),
                       ("BACKGROUND", (0, 0), (-1, 0), colors.HexColor("#1d2330")), ("TEXTCOLOR", (0, 0), (-1, 0), colors.white),
                       ("ROWBACKGROUNDS", (0, 1), (-1, -1), [colors.white, colors.HexColor("#f2f3f5")]), ("VALIGN", (0, 0), (-1, -1), "TOP"),
                       ("TOPPADDING", (0, 0), (-1, -1), 2.2), ("BOTTOMPADDING", (0, 0), (-1, -1), 2.2)]))
story += [t, Spacer(1, 2 * mm), Paragraph("Tools: soldering iron (with an insert tip if you have one), 1.5 mm hex or small Phillips drivers, flush cutters, tweezers.", SM)]
story.append(PageBreak())

story += [Paragraph("Front half", H1)]
story += step(1, "Heat-set inserts", [
    "Set the iron to about 220-230 °C for PETG. Press each insert in square, flush with the surface, then hold it flat for a few seconds.",
    "<b>Front shell:</b> an M2 insert in each corner post S2 and S4 (at the joint face, bottom corners), and one in each of the two clamp bosses up high (from the back, just behind where the main PCB sits). The five main-PCB posts take self-tapping screws straight into the plastic: no inserts.",
    "<b>Back shell:</b> the M3 x 4 insert into the belt-lock post from outside (top right of the back, above the battery opening)."])
story += step(2, "Front buttons and power plunger", [
    "From inside the front shell, push the button strip (Back, FN, Menu) into its holes. The flanges stop it falling out the front; the links just sit behind the wall.",
    "Drop the power plunger into its slot in the bottom wall from inside.",
    "Both must go in now: the main PCB covers them."], "front_inside.png", note="Check each button slides freely and the round ones don't turn.")
story += step(3, "XLR", [
    "Solder the NC4MAH to its carrier board, then five wires about 60 mm long to the carrier's pads 1 to 5. Twist them and tie them to the carrier's top edge.",
    "From inside, set the connector's square front into its pocket on the floor (bottom left, seen from the front) with the nose through the 22 mm hole.",
    "Screw the 2.9 mm self-tapping screw up from outside through whichever of the two front holes lines up with the connector's ear."])
story += step(4, "Antennas", [
    "Peel and stick antenna A up the inside of the right end wall and antenna B up the inside of the left end wall, starting 9 mm above the floor. Leads towards the middle."])
story.append(PageBreak())
story += step(5, "Main PCB", [
    "Click the antenna leads onto J5 (A, right) and J6 (B, left), then cover each plug with a dab of hot-melt or a strip of Kapton.",
    "Lift the board about 2.5 mm so the USB-C, jack and lamp clear the bottom wall, slide it in from the back, then drop it onto the five posts. The switches end up just behind the button strip.",
    "Screw M2 x 6 self-tapping screws into H1 to H5: snug, don't strip the plastic. H1 takes the same screw.",
    "Solder the XLR wires to J3, pad for pad (1 mic common, 2 mic +, 3 ear -, 4 ear +, 5 shell)."], "main_board_in.png")
story += step(6, "Dock contact board", [
    "Lay it in its pocket in the bottom wall, pads out to the four windows, and tack it with CA. Plug its JST SH lead into the main PCB."])

story += [Paragraph("Top module", H1)]
story += step(7, "Keys, display and top PCB", [
    "Drop the two keycap pairs (1+2 and 3+4, each joined by a thin squiggly link) into the top plate from underneath. Seen from behind (as worn), they read 1 2 3 4 from left to right.",
    "Push a 4.7 mm length of 2.4 mm rod into each status-light hole.",
    "Set the OLED glass into its four corner lugs, with the foam tape between the glass and the top PCB.",
    "Screw the top PCB onto the plate's four posts with the M2 x 5 self-tapping screws, OLED tail plugged in."], "top_module.png")
story += step(8, "Dials", [
    "Put a dial hood over each encoder, up against the underside of the top PCB, and screw it with two M2 x 6 pan-head screws down the deep counterbores in the top plate (their heads sit in pillars just above the PCB) and through the PCB's end notches. The plate has a pad round each notch, so the board ends up clamped flat between the pad and the hood's floor: tighten until snug and it won't bow.",
    "Glue each hub into its TPU tyre (CA). Line the hub's D-bore up with the flat on the encoder shaft and push the dial up until the shaft end is just inside the hub's stem; its top stops just under the encoder. When the top module goes in, each hub's stem drops into the collar in its cup's floor."])
story.append(PageBreak())
story += [Paragraph("Closing the case", H1)]
story += step(9, "Dial cups and back half", [
    "Slide a dial cup into each end of the front half: the edge of its floor goes into the groove just under the top of the end wall, from the back. The back half's groove captures the other side when it closes, so the cups can't fall out.",
    "Press a length of silicone cord into the back half's groove up each round end. The bottom has no groove: the two halves meet on a 45 degree scarf there (the front half is the lower half of the wall).",
    "Close the back half onto the front: the tongues go into the end grooves and the bottom scarf seats. It should close fully by hand, with no gap.",
    "Push the H1 post onto its stub on the back half's wall first. Screw S2 and S4 (M2 x 12) from the back into the corner posts, and the two clamp screws (M2 x 6, slim screwdriver) down the tubes high up on the back."])
story += step(10, "Top module on", [
    "Plug the top-to-main JST SH cable in, then lower the top module: the dials go down into the cups, the plate's tongue into the walls.",
    "Fix the top plate with four M2 x 5 pan-head self-tappers, sideways through the holes in the front and back walls just under the top edge, into the plate's lugs. They pull both walls onto the plate. The TPU cap's side band covers the heads."])
story += step(11, "TPU caps", [
    "Stretch the top cap over the top 7 mm; it hides the screws.",
    "Bottom cap: stretch the band over the bottom first, then roll each end bumper up the end until its lip clicks over the bottom of the dial opening.",
    "Flex the USB flap open and shut a few times; it's printed shut."], "closed_front.png")
story += step(12, "Battery, belt plate and lanyard", [
    "Feed the cell's wires through the slot in the front of the tray and solder them to the pad board (BAT+, NTC on a 3-wire cell, BAT-); bond the pad board into its recess.",
    "Lead the cell's three wires (26 AWG silicone: red +, NTC, black -) down its front face and out through the three holes in the tray's front, then through the pad board's holes from behind; solder them on the front and trim low. Sit the cell in the tray from the back. Run thin CA or epoxy round the tray's stepped rim, press the lid in until its ridges click and the flange sits flush, and let it set: the pack is sealed.",
    "Push the pack straight into the opening until its side bumps click: the two ribs at its bottom go through the notches under the opening.",
    "Bolt the belt clip to the belt plate's pad (two M4 x 8 into the inserts). Slide the belt plate up onto the two T rails from below until it stops, then turn the M3 thumb screw in. The rails carry the weight; the screw just stops the plate sliding off. To change the battery: thumb screw out, slide the plate down, pull the pack out by its bottom edge at the finger scoop, push the new one in. The plate's pads hold the pack flush against the spring pins.",
    "Lanyard: thread it through the window at the bottom left of the belt plate."], "battery.png")
story += [Paragraph("Final checks", H2)] + bullets([
    "Each front button and talk key clicks on its own; the dials turn freely and don't rub.",
    "USB-C plugs fully home; the headset XLR latches; the power button needs a deliberate press.",
    "Nothing rattles when you shake it."])
story += [Spacer(1, 3 * mm), Paragraph("Full parts, print settings and orientations: PRINT_GUIDE.md in the case zip.", SM)]

def foot(c, d):
    c.saveState(); c.setFont("Helvetica", 7.5); c.setFillColor(colors.HexColor("#7a808a"))
    c.drawString(15 * mm, 9 * mm, "OpenTheatreComms beltpack, case rev C assembly"); c.drawRightString(195 * mm, 9 * mm, str(d.page)); c.restoreState()
doc = SimpleDocTemplate(OUT, pagesize=A4, leftMargin=15 * mm, rightMargin=15 * mm, topMargin=14 * mm, bottomMargin=16 * mm, title="Beltpack case assembly")
doc.build(story, onFirstPage=foot, onLaterPages=foot)
print("ok")
