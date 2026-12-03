import json, re, collections
D = json.load(open('guide_data.json'))
B = D['boards']
for bk in ('lid','dock'):
    for p in B[bk]['parts']:
        if p['fp'].startswith('TestPoint'): p['pad'] = True       # contact pads, not parts
def P(bk, ref): return next(p for p in B[bk]['parts'] if p['ref'] == ref)
def isP(p): return p['fp'].startswith(('R_','C_','L_','Bourns-SRN')) or (p['ref'].startswith('FB'))
def pkg(p):
    m = re.search(r'_(0603|0805|1206)_', p['fp']); return m.group(1) if m else ''
def val_key(v):
    m = re.match(r'([\d.]+)\s*([pnuµmkM]?)', v.replace('R','')); 
    if not m: return 9e9
    mult = {'p':1e-12,'n':1e-9,'u':1e-6,'µ':1e-6,'m':1e-3,'':1,'k':1e3,'M':1e6}[m.group(2)]
    return float(m.group(1))*mult
def groups(bk, refs, order='value'):
    g = collections.OrderedDict()
    for r in refs:
        p = P(bk, r); k = (p['lcsc'] or p['v'], p['v'])
        g.setdefault(k, []).append(r)
    out = []
    for (l, v), rs in g.items():
        p = P(bk, rs[0])
        name = p['v'] if isP(p) else (p['v'] + (' · ' + p['mpn'] if p['mpn'] and p['mpn'] != p['v'] else ''))
        out.append(dict(n=name, v=(p['desc'] or p['fp'])[:70], board=bk, r=sorted(rs, key=lambda s:(len(s), s)), note=p['note'], pkg=pkg(p), sortv=val_key(p['v']), cls=p['ref'][0]))
    if order == 'value':
        out.sort(key=lambda g: ({'0603':0,'0805':1,'1206':2}.get(g['pkg'],3), {'R':0,'C':1,'F':2,'L':3}.get(g['cls'],4), g['sortv']))
    for g in out: g.pop('sortv'); g.pop('cls'); g.pop('pkg')
    return out
def fitted(bk, side=None, pred=lambda p: True):
    return [p['ref'] for p in B[bk]['parts'] if not p['dnp'] and not p.get('pad') and (side is None or p['side']==side) and pred(p)]
used = collections.defaultdict(set)
def take(bk, refs):
    for r in refs:
        assert r not in used[bk], (bk, r); used[bk].add(r)
    return refs
REFLOW_PLATE = ['Sn63/Pb37 profile: soak 150-170 °C for 60-90 s, then up to a 210-225 °C peak, with 45-75 s above 183 °C (liquid). Cool without moving the board.',
  'On a hot plate the top of the board lags the plate: set about 230-240 °C, watch the paste go grey then shiny, and switch off about 20-30 s after the last joints flow.',
  {'w':'Never SnBi (low-temperature) paste on these HASL-with-lead boards: the joints come out brittle.'}]
REFLOW_AIR = ['Second side: rest the board on spare boards so the first side hangs clear. A hot plate at 100-120 °C under them preheats without melting the first side (Sn63 melts at 183 °C).',
  'Hot air at 300-330 °C, low airflow so 0603s stay put. Work one area at a time, about 20-40 s each, until every joint has flowed.']
S = []
def step(t, b, board, side, unit, tips=None, grs=None, tasks=None, kind='place'):
    S.append(dict(t=t, b=b, board=board, side=side, unit=unit, tips=tips or [], groups=grs or [], tasks=tasks or [], kind=kind))
step('Before you start', 'Gather the tools, settle two fit-or-leave decisions, and learn the polarity markers this guide uses.', 'base', 'F', 'base',
     tips=['Order of work: base station (single-sided, easiest), then each beltpack: top board, main board, dock contacts and pack lid. Pick Beltpack 1 or 2 at the top; each keeps its own ticks.',
           'Within each side: paste with the stencil, place the smallest and lowest parts first (passives, then chips, then connectors), reflow, then hand-solder the tall and through-hole parts.',
           'Supplies: Sn63/Pb37 paste and wire, flux, wick, a plastic card and Kapton tape for the stencil, hot plate, hot air, fine tweezers, magnification, a multimeter and a current-limited bench supply.',
           'Map markers: a yellow bar marks the cathode end of a diode or LED; a yellow dot marks pin 1 of a chip or module, or the + pad of the motor. Arrows in each part card say which edge it faces.',
           {'w':'Not confirmed from a datasheet: which corner the RGB LEDs (top D1-D6) and WS2812B-Minis (base LED1-LED12) mark as pin 1, and whether the HX4259, USBLC6 and AP63205 carry a visible pin-1 dot. The pad positions are certain; check the marking on your parts against each datasheet before placing them.'},
           'Moisture-sensitive parts (ESP32 module, LGA accelerometer, QFN codec): if their bags have been open for days, bake them at about 120 °C first (see the bag label).'],
     tasks=['Parts sorted by board, with the LCSC bags labelled', 'Decide R5 on the main board: fit it only for a cell with no NTC (mark it fitted on the map if so)', 'J11 stays off (it fouls the rev B case)', 'Stencils, paste, flux and Kapton ready', 'Multimeter and current-limited supply ready'], kind='prep')
# ---------------- base station
bp = take('base', fitted('base', 'F', lambda p: isP(p)))
step('Base · paste and passives', 'Tape the base board under the top stencil, print the paste in one pass, then place every resistor, capacitor, bead and inductor.', 'base', 'F', 'base',
     tips=['Work one value at a time and keep each strip in its bag until you place it.', 'L1 is the 4 x 4 mm buck inductor: no polarity.'], grs=groups('base', bp))
bs = take('base', ['U2','U3','U5','U6','U7','D1','D2','D3','D4'] + [f'LED{i}' for i in range(1,13)] + ['U4'])
step('Base · chips, diodes and lights', 'The polarised parts. Check every one against the map marker before it touches the paste.', 'base', 'F', 'base',
     tips=['The twelve WS2812B-Minis all face the same way: pad 1 (VDD) as marked on the map.', 'D3 (SMAJ26A) is drawn with a two-way symbol but is a one-way part: band to the VIN pad.', 'LR2021 radio: goes through the reflow like the ESP32 (paste on all 24 pads; the ground pad underneath can only be soldered this way). Pin 1 (VDD) corner as on the map, checked against the Elecrow drawing. Keep it in its sealed bag until now; if it has sat open for days, bake it at about 60 °C for a few hours first.'], grs=groups('base', bs, order='keep'))
step('Base · reflow', 'Reflow the base on the hot plate, then inspect.', 'base', 'F', 'base', tips=REFLOW_PLATE + ['The WS2812B-Minis are rated for a 240 °C peak for under 10 s: keep it short.'],
     tasks=['Paste fully reflowed everywhere', 'No bridges on U6 (TSSOP-24) or the SOT parts', 'Lights all sit flat and square', 'LR2021 flat and square, every castellation wetted'], kind='reflow')
bh1 = take('base', ['J2','J3'])
step('Base · SMA jacks', 'Iron work: the two edge SMA jacks.', 'base', 'F', 'base',
     tips=['The SMA jacks straddle the rear edge: solder the centre pin, then the ground legs top and bottom.'], grs=groups('base', bh1, order='keep'))
bh2 = take('base', ['U1','J5','SW1','SW2','SW3','SW4','SW5','SW6','ENC1','J1'])
step('Base · sockets, switches, encoder, DC jack', 'The through-hole parts, lowest first.', 'base', 'F', 'base',
     tips=['U1 is two 2 x 13 female sockets: push them onto the NANO, set the NANO in place, then solder so the sockets line up.', 'Solder one leg of each switch, check it sits flat, then the rest.', 'The OLED module plugs into J5 later: check its pin order is GND, VCC, SCL, SDA first.'], grs=groups('base', bh2, order='keep'))
assert used['base'] == set(fitted('base')), set(fitted('base')) - used['base']
# ---------------- beltpack top
tf = fitted('top', 'F')
tfp = take('top', [r for r in tf if isP(P('top', r))])
step('Top · front: paste and passives', 'Print the front (key) side of the top board and place its passives.', 'top', 'F', 'bp', grs=groups('top', tfp))
tfs = take('top', ['D1','D2','D3','D4','D5','D6','SW1','SW2','SW3','SW4'])
step('Top · front: RGB LEDs, keys, reflow', 'Place the six RGB LEDs and the four key switches, then reflow on the hot plate.', 'top', 'F', 'bp',
     tips=['Each RGB LED: pin 1 (the red cathode) goes on the pad marked on the map. Confirm which corner your LEDs mark as pin 1 on the Lite-On datasheet first.'] + REFLOW_PLATE,
     grs=groups('top', tfs, order='keep'), tasks=['Front side reflowed', 'LEDs flat, no bridges'])
tbp = take('top', [r for r in fitted('top', 'B') if isP(P('top', r))])
step('Top · underside: paste and passives', 'Flip the board onto spare boards, print the underside and place its passives.', 'top', 'B', 'bp', grs=groups('top', tbp))
tbs = take('top', ['U1','U2','J1'])
step('Top · underside: chips, link connector, hot air', 'The TCA9555 expander, the LP5024 LED driver (0.4 mm QFN) and the 10-pin link socket, then reflow with hot air.', 'top', 'B', 'bp',
     tips=['LP5024: pin 1 dot to the marked corner; use plenty of flux and check all four sides for bridges.'] + REFLOW_AIR, grs=groups('top', tbs, order='keep'), tasks=['Underside reflowed', 'No bridges on U1 or U2'])
th = take('top', ['ENC1','ENC2','J2'])
step('Top · encoders and OLED', 'Hand-soldered last. The OLED panel must never see the hot plate.', 'top', 'B', 'bp',
     tips=['Encoders: clip off each EC11N\'s two dummy pins first (the footprint has no holes for them). Cut the shafts to 15 mm from the encoder face if longer.',
           'OLED: tin the 30 pads, lay the panel face up on the front, wrap the tail round the notch, line up its marks, then drag-solder with flux. Pin 1 on the left with the screen facing you and the tail down (checked).',
           'Check pins 18 to 20 (I2C) for bridges with a meter; most of the rest are ground.'], grs=groups('top', th, order='keep'))
assert used['top'] == set(fitted('top')), set(fitted('top')) - used['top']
# ---------------- beltpack main
mbp = take('main', [r for r in fitted('main', 'B') if isP(P('main', r))])
step('Main · back: paste and passives', 'Back (B) side first, flat on the hot plate: it has all the fine-pitch parts. Print the paste and place the passives.', 'main', 'B', 'bp', grs=groups('main', mbp))
mbs = take('main', ['U11','U8','U4','U7','U10','U2','U3','Q1','D1','D12','D2','D3','D4','D5','D6'])
step('Main · back: chips and diodes', 'Finest first: the LIS3DH (LGA), the NAU88C22 codec (QFN), the MAX17048 gauge (TDFN), then the rest.', 'main', 'B', 'bp',
     tips=['The LGA and TDFN have no visible joints: align them on the pads by eye before reflow and don\'t nudge them after.', 'D4-D6 are bidirectional ESD diodes (either way round); D1, D2, D3 and D12 are not.'], grs=groups('main', mbs, order='keep'))
mbc = take('main', ['U5','U6','J4','J12','J5','J6'])
step('Main · back: ESP32, radio, connectors, reflow', 'The ESP32 module, the LR2021 radio, the two JST SH sockets and the two U.FLs, then reflow in the oven or on the hot plate.', 'main', 'B', 'bp',
     tips=['ESP32-S3-WROOM-1-N8R8 (C2913201): not the N8 Ghostlight uses. Check the label before placing.', 'LR2021 radio: goes through the reflow like the ESP32 (paste on all 24 pads; the ground pad underneath can only be soldered this way). Pin 1 (VDD) corner as on the map, checked against the Elecrow drawing. Keep it in its sealed bag until now; if it has sat open for days, bake it at about 60 °C for a few hours first.', 'Do this side first and the front by hot air afterwards, so the ESP32 and the radio never hang upside down through a full reflow.'] + REFLOW_PLATE,
     grs=groups('main', mbc, order='keep'), tasks=['Back side reflowed', 'LGA, QFN and TDFN inspected under magnification', 'No bridges on U10 (TSSOP-24) or the ESP32 pads', 'LR2021 flat and square, every castellation wetted'])
mfp = take('main', [r for r in fitted('main', 'F') if isP(P('main', r))])
step('Main · front: paste and passives', 'Rest the board on spare boards, print the front side and place its passives.', 'main', 'F', 'bp', grs=groups('main', mfp))
mfs = take('main', ['U1','Q2','Q3','Q4','D7','D8','D9','D11','SW1','SW2','SW3','SW4','J2','J1'])
step('Main · front: chips, switches, jacks, hot air', 'The front-side semis, the three front buttons, the side power switch, the 3.5 mm jack and USB-C, then hot air.', 'main', 'F', 'bp',
     tips=['USB-C (J1) has through-hole shield posts: after the hot-air pass, solder the posts from the back with the iron.'] + REFLOW_AIR,
     grs=groups('main', mfs, order='keep'), tasks=['Front side reflowed', 'USB-C pins clear of bridges', 'R26 and R29 pads (empty options) not bridged'])
mh = take('main', ['J8','J9','J10','D10','M1','J3'])
step('Main · spring pins, flashlight, motor, XLR', 'Through-hole and wired parts.', 'main', 'B', 'bp',
     tips=['Spring pins J8-J10 go in from the back, flange flat on the pad: solder from the front.', 'Flashlight D10: 3 mm white LED, legs bent 90°, flat side (cathode) as marked.',
           'XLR (J3 pads): Clear-Com wiring: 1 mic common, 2 mic +, 3 earpiece -, 4 earpiece +, 5 shell.', 'Plug the two flex antennas into J5 (A, right end) and J6 (B, left end) once the board is in the case.'],
     grs=groups('main', mh, order='keep'))
assert used['main'] == set(fitted('main')), set(fitted('main')) - used['main']
dk = take('dock', ['J5'])
step('Dock contacts', 'One part: the side-entry JST SH socket on the inside face, by iron (no paste).', 'dock', 'B', 'bp',
     tips=['The rev B case turns this board so the socket faces the back of the pack.', 'Check the 4-pin cable with a meter: main J12 pin 1 (VBUS) must reach this socket\'s pin 1.'], grs=groups('dock', dk), tasks=['Cable checked pin 1 to pin 1'])
lw = take('lid', ['J4','J5','J6'])
step('Pack lid wiring', 'Wire the cell to the lid board: the three pads on the front are what the spring pins touch.', 'lid', 'F', 'bp',
     tips=['Red (cell +) to J4, black (cell -) to J6, both after the cell\'s protection board.', 'A 3-wire cell: its 10k NTC lead to J5, other end to cell -. A 2-wire cell: leave J5 empty and fit R5 on the main board.',
           {'w':'Cell must be at most 51 x 40 x 10 mm including its protection board, or it won\'t fit the pack.'}], grs=groups('lid', lw, order='keep'), tasks=['Polarity checked with a meter: BAT+ pad positive'])
step('Inspect and clean', 'Catch faults before any power goes in.', 'base', 'F', 'all', kind='check',
     tasks=['Every fine-pitch part checked for bridges under magnification', 'Every diode, LED, chip and module matches its map marker', 'Flux cleaned off with isopropyl alcohol',
            'Base: VIN (TP3), 5V (TP4) and 3V3 (TP5) to GND (TP6) are not shorts', 'Beltpack: VBUS (TP1), SYS (TP2) and 3V3 (TP4) to GND (TP5) are not shorts'])
step('First power-up and test', 'Power each board current-limited first, check the rails, then run the bring-up firmware.', 'main', 'B', 'all', kind='check',
     tips=['Base: 12 V on the DC jack from a supply limited to about 200 mA, NANO not fitted yet.', 'Beltpack: USB-C through a USB current meter, no pack fitted; then a pack.',
           'Bring-up firmware (Firmware/bringup) prints PASS/FAIL per part; I2C should show 0x18, 0x1A, 0x20, 0x21, 0x28, 0x36 and 0x3D on a beltpack.'],
     tasks=['Base TP4 reads about 5.0 V and TP5 3.3 V', 'Base idle current settles low; nothing hot after a minute', 'NANO fitted; base_test I2C scan, keys, dial and all 12 lights pass',
            'Beltpack TP1 about 5 V, TP2 (SYS) about 4.5-5 V, TP4 3.3 V', 'ESP32 enumerates on USB and flashes', 'beltpack_test: I2C scan, keys, dials, LEDs, OLED, codec loopback pass',
            'Pack fitted: battery reads on the gauge and charges from USB', 'Radio ping between a beltpack and the base'])
D['steps'] = S
# step index per ref
for i, s in enumerate(S):
    for g in s['groups']:
        for r in g['r']:
            p = P(g['board'], r); p['step'] = i
json.dump(D, open('guide_full.json','w'), separators=(',',':'))
print(len(S), 'steps', len(json.dumps(D, separators=(',',':'))), 'bytes')
for i,s in enumerate(S): print(i+1, s['t'], sum(len(g['r']) for g in s['groups']))
