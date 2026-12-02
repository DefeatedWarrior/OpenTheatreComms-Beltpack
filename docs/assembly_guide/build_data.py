import json, csv, math, collections
d = json.load(open('boards_raw.json'))
R = '/home/claude/opentheatrecomms-beltpack/order/JLC order/'
HF = {'main':'Beltpack main/main_pcb_hand_fit.csv','top':'Beltpack top/top_pcb_hand_fit.csv','base':'Base station/base_pcb_hand_fit.csv','lid':'Beltpack pack lid/pack_lid_pcb_hand_fit.csv','dock':'Beltpack dock contacts/dock_contact_pcb_hand_fit.csv'}
cart = {r['LCSC Part Number']: r for r in csv.DictReader(open(R+'LCSC_cart_hand_parts.csv'))}
# ---------- edges per board/side, as compass directions on the map (B side is drawn mirrored, seen from the back)
EDGE = {
 'main': {'F': {'N':'the tab (top) edge','S':'the connector (bottom) edge','W':'the ESP32 end','E':'the radio end'},
          'B': {'N':'the tab (top) edge','S':'the connector (bottom) edge','W':'the radio end','E':'the ESP32 end'}},
 'top':  {'F': {'N':'the back edge (OLED notch)','S':'the front edge','W':'the key 1 end','E':'the key 4 end'},
          'B': {'N':'the back edge (OLED notch)','S':'the front edge','W':'the key 4 end','E':'the key 1 end'}},
 'base': {'F': {'N':'the rear edge (SMA jacks)','S':'the front edge (keys)','W':'the NANO end','E':'the radio end'}},
 'lid':  {'F': {'N':'the top edge','S':'the bottom edge','W':'the BAT+ end','E':'the BAT- end'}},
 'dock': {'F': {'N':'the top edge','S':'the bottom edge','W':'the GND end','E':'the VBUS end'},
          'B': {'N':'the top edge','S':'the bottom edge','W':'the VBUS end','E':'the GND end'}},
}
# ---------- unfitted parts and why
DNP = {
 'main': {**{r:'RF match shunt: leave empty until the antenna is tuned with a VNA.' for r in ('C14','C15')},
          **{r:'2.4 GHz radio port: unfitted in v1.' for r in ('C20','L2','J7')},
          **{r:'Optional mic preamp (OPA365): fit U9, C31-C34, R21-R26 and remove R20 only for low-output mics.' for r in ('U9','C31','C32','C33','C34','R21','R22','R23','R24','R25','R26')},
          'R29':'Option for headsets with earpiece minus tied to mic common. Leave empty; after reflow check its pads are not bridged (a bridge shorts the earpiece).',
          **{r:'I2C/INT pull-ups live on the top PCB. Fit only to run the main board without the top board.' for r in ('R39','R40','R41')},
          'R5':'Fit ONLY if your cell has no 10k NTC (plain 2-wire cell): it turns the charger temperature check off. Leave empty for a 3-wire cell with NTC.',
          'J11':'JST XH battery socket: 7 mm tall, but the rev B case only clears 5.6 mm. Bench use only; leave it off.'},
 'top': {},
 'base': {**{r:'Radio 2 (spare): unfitted in v1.' for r in ('U10','J6','C38','C39','C40','C41','C42','C43','FB2','L4','R15','R16','R17','R18','R19')},
          **{r:'Radio 3 (spare): unfitted in v1.' for r in ('U11','J7','C47','C48','C49','C50','C51','C52','FB3','L6','R21','R22','R23','R24','R25')},
          **{r:'RF match shunt: leave empty until tuned.' for r in ('C12','C13')},
          **{r:'2.4 GHz radio port: unfitted in v1.' for r in ('C18','L3','J4')},
          **{r:'I2C pull-ups: the NANO already has them. Fit only if the bus misbehaves.' for r in ('R1','R2')}},
 'lid': {}, 'dock': {},
}
OTHER = {  # parts bought outside LCSC, by ref
 ('main','U6'): ('Elecrow LR2021 module (LMM16121D)', None),
 ('base','U4'): ('Elecrow LR2021 module (LMM16121D)', None),
 ('main','M1'): ('8 mm coin vibration motor, 3 V, flying leads', None),
 ('main','J3'): ('REAN 4-pin XLR male panel connector (headset), wired to these pads', None),
 ('main','J5'): ('U.FL socket; antenna A: EBYTE TX915-FPC-4510 45 x 10 mm flex (rev B case)', 'C88374'),
 ('main','J6'): ('U.FL socket; antenna B: EBYTE TX915-FPC-4510 45 x 10 mm flex (rev B case)', 'C88374'),
 ('top','J2'): ('1.3 in SH1106 OLED panel, 30-pin 0.7 mm solder tail (AliExpress 1005006789720033)', None),
 ('lid','J4'): ('Cell + lead (red), after the protection board', None),
 ('lid','J5'): ('NTC lead: 10k B3435 thermistor taped to the cell (3-wire cells)', None),
 ('lid','J6'): ('Cell - lead (black), after the protection board', None),
}
SKIP_PREFIX = ('H', 'REF', 'TP')
# ---------- shared parts (with Ghostlight Node / DMX Tester / Ghost Relay)
SAME = {  # LCSC -> Ghostlight refs/qty
 'C1591': ('Ghostlight Node', 10, 'C2 C4 C10-C13 C15 C21 C30 C40'),
 'C25804': ('Ghostlight Node', 8, 'R1 R5 R8-R11 R30 R40'),
 'C25803': ('Ghostlight Node', 2, 'R33 R43'),
 'C21190': ('Ghostlight Node', 2, 'R35 R45'),
 'C23186': ('Ghostlight Node', 2, 'R3 R4'),
 'C1589':  ('Ghostlight Node', 1, 'C23'),
 'C2480':  ('Ghostlight Node', 3, 'D3 D4 D5'),
 'C7519':  ('Ghostlight Node', 1, 'U6'),
 'C165948':('Ghostlight Node', 1, 'J4'),
}
SIMILAR = {  # (board, ref-prefix or LCSC) -> text: same job, different part
 'C2913201': 'Same job as Ghostlight U1 (ESP32-S3-WROOM-1-N8, C2913198) but a different variant: this is the N8R8 with 8 MB PSRAM. Keep the reels apart.',
 'C22371519': 'Same job as Ghostlight LED1 (WS2812B 5050, C114586) and the Ghost Relay strip WS2812B, but a different package (3.5 mm Mini-V3J).',
 'C485517': 'Same job as Ghostlight U5 (AMS1117-3.3, C6186): a different 3.3 V regulator and pinout.',
 'C19702': 'Same value as Ghostlight\'s 10 uF (C15850, 0805) but 0603: different part.',
 'C15849': 'Same value as Ghostlight C3 (1 uF 25 V, C29936) but a different part (10 V X5R).',
 'C125098': 'Same job as Ghostlight D30/D40 (green 0603, C12065) but a different LED.',
 'C2689510': 'Same job as Ghostlight SW1/SW2 (TS5215A, C412369) but a different switch.',
 'C19330': 'Same job as Ghostlight L1 (BLM18AG121, 120 ohm, C76892) but 600 ohm: different value, do not mix.',
}
def shared_info(lcsc):
    if lcsc in SAME: return {'kind':'same','with':['Ghostlight Node'],'text':f'Same part as Ghostlight Node {SAME[lcsc][2]} ({SAME[lcsc][1]} per board).'}
    if lcsc in SIMILAR:
        w=['Ghostlight Node'] + (['Ghost Relay'] if lcsc=='C22371519' else [])
        return {'kind':'similar','with':w,'text':SIMILAR[lcsc]}
    return None
def ang_dir(dx, dy, diag=False):
    a = math.degrees(math.atan2(-dy, dx)) % 360   # map: y down
    if diag:
        dirs = ['E','NE','N','NW','W','SW','S','SE']; return dirs[int(((a+22.5)%360)//45)]
    return ['E','N','W','S'][int(((a+45)%360)//90)]
WORD = {'N':'up','S':'down','E':'right','W':'left','NE':'the top-right corner','NW':'the top-left corner','SE':'the bottom-right corner','SW':'the bottom-left corner'}
unconf = []
def polarity(bk, f, side_mirror):
    pins = f['pinnames']; sym = f['sym']; ref = f['ref']
    cx = (f['bb'][0]+f['bb'][2])/2; cy = (f['bb'][1]+f['bb'][3])/2
    pads = {p['n']: p for p in f['pads']}
    def vec(n):
        p = pads[n]; dx = p['x']-cx; dy = p['y']-cy
        return (-dx if side_mirror else dx), dy
    kind = None; pin = None; note = ''; confirm = True
    if sym in ('Device:D_Schottky','Diode:SS14','Diode:SS34'):
        kind='diode'; pin='1'; note='Cathode band on the pad marked K (schematic pin 1 = K).'
    elif sym == 'Device:D_TVS' and f['value'].upper().startswith('SMAJ') and not f['value'].upper().endswith('CA'):
        # drawn bidirectional, but SMAJ26A is unidirectional: cathode to the positive net
        n1 = pads['1']['net']; n2 = pads['2']['net']
        pin = '2' if 'GND' in n1.upper() else '1'
        kind='diode'; note=f'The schematic symbol is bidirectional, but the SMAJ26A is one-way: band (cathode) on the {pads[pin]["net"].strip("/")} pad, anode to GND.'
    elif sym == 'Device:D_TVS':
        return {'kind':'none','text':'Bidirectional TVS: either way round.'}
    elif sym == 'Device:LED':
        kind='led'; pin='1'; note='Cathode (green mark on 0603 LEDs; flat side and short leg on the 3 mm LED) on pad 1, K.'
        if '3.0mm' in f['fp']: kind='led3'
    elif sym == 'Device:LED_RGBA':
        kind='rgb'; pin='1'; note='Pin 1 is the red cathode (RK); pin 4 is the common anode.'; confirm=False
    elif sym == 'LED:WS2812B':
        kind='ws'; pin='1'; note='Pad 1 is VDD; pad 3 is VSS (GND).'; confirm=False
    elif sym == 'Motor:Motor_DC':
        kind='motor'; pin='1'; note='Red (+) lead to pad 1 (+), black to pad 2.'
    elif ref.startswith('U') and '1' in pads and f['fp'] not in ('ESP32-P4-NANO_Sockets',):
        kind='ic'; pin='1'
        fp=f['fp']
        if fp.startswith(('SOT-23-6','SOT-363','TSOT-23-6')):
            note='Pin 1 dot on the part to pad 1. This 6-pin package also fits turned round, so the dot is the only guide.'; confirm=False
        elif fp.startswith('SOT-23-5'):
            note='Pin 1 dot to pad 1. Two pins on one side and three on the other, so it only fits one way up.'
        elif fp.startswith('ESP32-S3-WROOM'):
            note='Antenna end toward the board end with no copper; pin 1 as shown.'
        elif fp.startswith('LR2021'):
            note='Castellated module: pin 1 (VDD) corner as shown. Check the module\'s pin-1 mark against the Elecrow drawing.'; confirm=False
        elif fp.startswith('LGA'):
            note='Pin 1 dot on the part to the pad-1 corner. No visible joints: align carefully.'
        else:
            note='Pin 1 dot/notch on the part to pad 1.'
    elif sym.startswith('Connector_Generic:Conn_01x02') and 'XH' in f['fp']:
        kind='conn'; pin='1'; note='Pin 1 is battery +.'
    else:
        return None
    if pin not in pads: return None
    dx, dy = vec(pin)
    diag = kind in ('ic','rgb','ws')
    if diag and abs(dx) < 0.25*max(abs(dy),0.01): diag=False
    if diag and abs(dy) < 0.25*max(abs(dx),0.01): diag=False
    dr = ang_dir(dx, dy, diag)
    side = 'B' if side_mirror else 'F'
    edge = ''
    for c in dr:
        pass
    edges = EDGE[bk].get(side, EDGE[bk]['F'])
    if len(dr)==1: edge = 'toward ' + edges[dr]
    else: edge = 'toward the corner between ' + edges[dr[0]] + ' and ' + edges[dr[1]]
    if not confirm: unconf.append((bk, ref, f['value'], kind))
    return {'kind':kind,'pin':pin,'pinname':pins.get(pin,pin),'dir':dr,'edge':edge,'word':WORD[dr],'text':note,'confirm':confirm}
OUT = {'boards':{}}
for bk, b in d.items():
    hf = {r['Designator']: r for r in csv.DictReader(open(R+HF[bk]))}
    # outline in raw kicad coords
    ex=[];ey=[]
    for it in b['edges']:
        if it[0]=='P':
            for p in it[1]: ex.append(p[0]); ey.append(p[1])
        else:
            v=it[1:]; ex+=v[0::2]; ey+=v[1::2]
    x0,x1,y0,y1 = min(ex),max(ex),min(ey),max(ey)
    parts=[]; tps=[]
    for f in b['fps']:
        ref=f['ref']
        if ref.startswith(('H','REF')): continue
        side='B' if f['layer']=='B.Cu' else 'F'
        if ref.startswith('TP'):
            p=f['pads'][0]; tps.append({'ref':ref,'net':f['value'],'x':round(p['x']-x0,2),'y':round(p['y']-y0,2),'side':side}); continue
        r=hf.get(ref,{})
        lcsc=r.get('LCSC Part #','') or ''
        other=OTHER.get((bk,ref))
        if other and other[1]: lcsc=other[1]
        mpn=cart.get(lcsc,{}).get('Manufacturer Part','') if lcsc else ''
        desc=r.get('Part','') or (cart.get(lcsc,{}).get('Description','') if lcsc else '')
        if other: desc=other[0]
        note=r.get('Note','')
        dnp=DNP[bk].get(ref)
        fitted = bool(r) or bool(other) or (bk in ('lid','dock'))
        if not fitted and not dnp: dnp='Unfitted in v1.'
        mirror = side=='B'
        pol = polarity(bk, f, mirror)
        def T(x,y): return (round((x1-(x-x0)-x0) if False else x-x0,2), round(y-y0,2))
        pads=[[round(p['x']-x0,2),round(p['y']-y0,2),round(p['w'],2),round(p['h'],2),round((p['rot']-f['rot'])%180,1) if False else round(p['rot'],1),1 if p['shape'] in ('circle','oval') else 0,p['n']] for p in f['pads']]
        parts.append(dict(ref=ref,v=r.get('Value') or f['value'],desc=desc,lcsc=lcsc,mpn=mpn,fp=f['fp'],side=side,
            bb=[round(f['bb'][0]-x0,2),round(f['bb'][1]-y0,2),round(f['bb'][2]-x0,2),round(f['bb'][3]-y0,2)],
            rot=f['rot'],pads=pads,note=note,dnp=dnp,pol=pol,shared=shared_info(lcsc) if lcsc else None,
            tht=any(p['type']=='thru_hole' for p in f['pads'])))
    # outline as svg path (offset)
    segs=[]
    for it in b['edges']:
        k=it[0]
        if k=='L': segs.append(f"M{it[1]-x0:.2f} {it[2]-y0:.2f}L{it[3]-x0:.2f} {it[4]-y0:.2f}")
        elif k=='A':
            (sx,sy,mx,my,ex_,ey_)=it[1:]
            # circle through 3 points
            ax,ay,bx,by,cx_,cy_=sx,sy,mx,my,ex_,ey_
            dd=2*(ax*(by-cy_)+bx*(cy_-ay)+cx_*(ay-by))
            ux=((ax*ax+ay*ay)*(by-cy_)+(bx*bx+by*by)*(cy_-ay)+(cx_*cx_+cy_*cy_)*(ay-by))/dd
            uy=((ax*ax+ay*ay)*(cx_-bx)+(bx*bx+by*by)*(ax-cx_)+(cx_*cx_+cy_*cy_)*(bx-ax))/dd
            rr=math.hypot(ax-ux,ay-uy)
            cross=(mx-sx)*(ey_-sy)-(my-sy)*(ex_-sx)
            sweep=1 if cross>0 else 0
            segs.append(f"M{sx-x0:.2f} {sy-y0:.2f}A{rr:.2f} {rr:.2f} 0 0 {sweep} {ex_-x0:.2f} {ey_-y0:.2f}")
        elif k=='C':
            cxx,cyy,exx,eyy=it[1:]; rr=math.hypot(exx-cxx,eyy-cyy)
            segs.append(f"M{cxx-rr-x0:.2f} {cyy-y0:.2f}a{rr:.2f} {rr:.2f} 0 1 0 {2*rr:.2f} 0a{rr:.2f} {rr:.2f} 0 1 0 {-2*rr:.2f} 0")
        elif k=='R':
            segs.append(f"M{it[1]-x0:.2f} {it[2]-y0:.2f}H{it[3]-x0:.2f}V{it[4]-y0:.2f}H{it[1]-x0:.2f}Z")
        elif k=='P':
            pts=it[1]; segs.append('M'+'L'.join(f"{p[0]-x0:.2f} {p[1]-y0:.2f}" for p in pts)+'Z')
    holes=[]
    for f in b['fps']:
        if f['ref'].startswith('H') and f['pads']:
            p=f['pads'][0]; holes.append([round(p['x']-x0,2),round(p['y']-y0,2),round(p['w']/2,2)])
    OUT['boards'][bk]=dict(w=round(x1-x0,2),h=round(y1-y0,2),outline=' '.join(segs),parts=parts,tps=tps,holes=holes,edges=EDGE[bk])
json.dump(OUT,open('guide_data.json','w'),separators=(',',':'))
print('size',len(json.dumps(OUT,separators=(',',':'))))
for bk,b in OUT['boards'].items():
    fit=[p for p in b['parts'] if not p['dnp']]; print(bk,'parts',len(b['parts']),'fitted',len(fit),'dnp',len(b['parts'])-len(fit),'F',sum(p['side']=='F' for p in fit),'B',sum(p['side']=='B' for p in fit))
print('UNCONFIRMED', unconf)
