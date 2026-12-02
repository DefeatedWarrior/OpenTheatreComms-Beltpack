import json
D = json.load(open('guide_full.json'))
same = [
 dict(lcsc='C1591', mpn='Samsung CL10B104KB8NNNC', name='100 nF 0603 X7R 50 V', gl=10, glRefs='C2 C4 C10-C13 C15 C21 C30 C40'),
 dict(lcsc='C25804', mpn='UNI-ROYAL 0603WAF1002T5E', name='10 k 0603 1 %', gl=8, glRefs='R1 R5 R8-R11 R30 R40'),
 dict(lcsc='C25803', mpn='UNI-ROYAL 0603WAF1003T5E', name='100 k 0603 1 %', gl=2, glRefs='R33 R43'),
 dict(lcsc='C21190', mpn='UNI-ROYAL 0603WAF1001T5E', name='1 k 0603 1 %', gl=2, glRefs='R35 R45'),
 dict(lcsc='C23186', mpn='UNI-ROYAL 0603WAF5101T5E', name='5.1 k 0603 1 % (USB-C CC pull-downs in both)', gl=2, glRefs='R3 R4'),
 dict(lcsc='C1589', mpn='Samsung CL10B103KB8NNNC', name='10 nF 0603 X7R', gl=1, glRefs='C23'),
 dict(lcsc='C2480', mpn='MDD SS14', name='SS14 Schottky diode, SMA', gl=3, glRefs='D3 D4 D5'),
 dict(lcsc='C7519', mpn='ST USBLC6-2SC6', name='USBLC6-2SC6 USB ESD array, SOT-23-6', gl=1, glRefs='U6'),
 dict(lcsc='C165948', mpn='HRO TYPE-C-31-M-12', name='USB-C receptacle, 16-pin', gl=1, glRefs='J4'),
]
for r in same: r.update(dmx=0, relay=0)
similar = [
 dict(job='ESP32-S3', otc='Beltpack main U5: ESP32-S3-WROOM-1-N8R8 (C2913201), 1 per beltpack. The base uses an ESP32-P4-NANO board.', gl='U1: ESP32-S3-WROOM-1-N8 (C2913198), 1. No PSRAM: not the beltpack part.', dmx='LCDWIKI ES3C28P display board (ESP32-S3 on board), 1', relay='ESP32-PICO-KIT V4.1 (classic ESP32), 1'),
 dict(job='Addressable status LED', otc='Base LED1-LED12: WS2812B-Mini-V3J 3.5 mm (C22371519), 12', gl='LED1: WS2812B 5050 (C114586), 1', dmx='', relay='1 x WS2812B cut from 30 LED/m strip'),
 dict(job='USB-C', otc='Beltpack main J1: HRO TYPE-C-31-M-12 (C165948): the same part as Ghostlight (in the table above)', gl='J4: HRO TYPE-C-31-M-12 (C165948)', dmx='On the display board', relay='USB-C panel socket, 20 x 7 mm plate: a different part'),
 dict(job='RS-485 transceiver', otc='None', gl='U3, U4: TI SN65HVD72DR (C48125), 2', dmx='MAX3485 3.3 V modules with DE and RE, 2', relay='MAX485 screw-terminal module, 1 (5 V part; RO through a 1.2k/2.2k divider)'),
 dict(job='3.3 V regulator', otc='TLV75733PDBVR (C485517): beltpack main U3 and base U3', gl='AMS1117-3.3, SOT-223 (C6186), 1', dmx='On the display board', relay='On the PICO-KIT'),
 dict(job='Panel XLR', otc='REAN 4-pin XLR male, 1 per beltpack: the headset connector, not DMX', gl='DMX in and out per port: 2 male + 2 female (wired from the screw terminals; not in the BOM; docs allow 3- or 5-pin)', dmx='1 male + 1 female (pin count not stated)', relay='3-pin PCB-mount pair now; 5-pin recommended'),
 dict(job='Heat-set inserts', otc='M2 (the beltpack front shell holds the main PCB on 5); base case not designed yet', gl='4 x M3 mounting holes, but no enclosure yet: insert count unknown', dmx='Not specified', relay='M3 in 4 mm holes, 6 (4 lid, 2 guard)'),
 dict(job='Green indicator LED, 0603', otc='Base D4: Lite-On LTST-C191KGKT (C125098)', gl='D30, D40: Lite-On LTST-C193TGKT-5A (C12065)', dmx='', relay=''),
 dict(job='Tactile switches', otc='C&K PTS815 (C2689510): main 3, top 4 per beltpack; base 12 mm K2-1103DP x4 and 6 mm KH-6X6X13H x2', gl='Shou Han TS5215A (C412369), 2', dmx='', relay=''),
 dict(job='Ferrite bead, 0603', otc='Murata BLM18 600 ohm (C19330), beltpack FB1', gl='Murata BLM18AG121 120 ohm (C76892), L1: different value, do not mix', dmx='', relay=''),
 dict(job='10 uF and 1 uF ceramics', otc='10 uF 0603 (C19702), 1 uF 10 V 0603 (C15849)', gl='10 uF 0805 (C15850), 1 uF 25 V 0603 (C29936)', dmx='', relay=''),
]
checked = [
 dict(claim='5-pin panel XLR: Ghostlight 2 male + 2 female, DMX tester 1 + 1, relay node 3-pin now with 5-pin recommended.',
      found='Ghostlight\'s BOM has no XLRs: its docs say to wire the screw terminals to panel XLRs, 3- or 5-pin. With an IN and an OUT per port, 2 male + 2 female fits, but there is no part number. The tester notes say 1 male + 1 female with no pin count, though it has two ports. The relay case uses a 3-pin PCB-mount pair, with 5-pin recommended. This build has no DMX XLR: the beltpack\'s REAN XLR is a 4-pin headset connector.',
      v=['m','Mostly right; no shared part number, and not in this build']),
 dict(claim='WS2812B status LED: Ghostlight LED1 (C114586, 5050 PLCC4); relay node uses one cut from strip.',
      found='Both confirmed. This build\'s base station uses twelve WS2812B-Mini-V3J (C22371519): the same job in a smaller package, so a different part.',
      v=['y','Right; the base\'s Minis are a different part']),
 dict(claim='USB-C: Ghostlight J4 (HRO TYPE-C-31-M-12, C165948); relay node uses a panel socket.',
      found='Both confirmed. The beltpack main board\'s J1 is the same C165948, so this one is shared with this build too (1 per beltpack).',
      v=['y','Right, and shared with the beltpack']),
 dict(claim='M3 heat-set inserts (4 mm holes) for case lids and board mounts, the same in all.',
      found='The relay case uses 6 x M3 in 4 mm holes: confirmed. Ghostlight has 4 x M3 board holes but no enclosure yet, so no insert count. The tester notes don\'t mention inserts. The beltpack case uses M2 inserts, not M3.',
      v=['n','Not in this build (M2); unconfirmed for Ghostlight and the tester']),
 dict(claim='ESP32-S3: Ghostlight U1 is ESP32-S3-WROOM-1-N8 (C2913198); the tester uses an ESP32-S3 display board.',
      found='Both confirmed. The beltpack\'s U5 is a third part: ESP32-S3-WROOM-1-N8R8 (C2913201), the same footprint with 8 MB PSRAM. Don\'t swap it with Ghostlight\'s N8.',
      v=['m','Right; the beltpack adds a third, different part']),
 dict(claim='RS-485: Ghostlight SN65HVD72DR, tester MAX3485 modules, relay MAX485 module. Same job, different parts.',
      found='All three confirmed (Ghostlight U3/U4 C48125; tester 2 x MAX3485; relay 1 x MAX485). This build has no RS-485.',
      v=['y','Right; not in this build']),
 dict(claim='Shared firmware base (Ghostlight firmware repo), not a part.',
      found='Agreed. The beltpack firmware brief does not use it; the tester and relay node do.',
      v=['y','Nothing to buy']),
 dict(claim='(Not on your list)',
      found='Nine parts share an exact LCSC number with Ghostlight: 100 nF, 10 k, 100 k, 1 k, 5.1 k and 10 nF 0603 parts, the SS14 diode, the USBLC6-2SC6 and the USB-C socket. See the first table.',
      v=['y','New overlaps found']),
]
SH = dict(same=same, similar=similar, checked=checked)
t = open('template.html').read()
t = t.replace('/*DATA*/', json.dumps(D, separators=(',',':')), 1).replace('/*SHARED*/', json.dumps(SH, separators=(',',':')), 1)
open('index.html', 'w').write(t)
print(len(t))
