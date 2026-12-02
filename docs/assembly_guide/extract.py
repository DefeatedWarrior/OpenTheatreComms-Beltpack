import sys, math, json, csv, os, re
sys.path.insert(0, '/home/claude/opentheatrecomms-beltpack/pcb/pcb_main')
from sexp import parse, find, first
R = '/home/claude/opentheatrecomms-beltpack'
BOARDS = {'main': 'main_pcb', 'top': 'top_pcb', 'base': 'base_pcb', 'lid': 'pack_lid_pcb', 'dock': 'dock_contact_pcb'}
def num(v): return float(v)
def xf(at, p):
    x, y = num(at[1]), num(at[2]); th = math.radians(num(at[3])) if len(at) > 3 else 0.0
    px, py = p
    return (x + px*math.cos(th) + py*math.sin(th), y - px*math.sin(th) + py*math.cos(th))
def sch_pins(name):
    f = f'{R}/kicad/{name}/{name}.kicad_sch'
    if not os.path.exists(f): return {}, {}
    t = parse(open(f).read())[0]
    libs = {}
    ls = first(t, 'lib_symbols')
    for sym in find(ls or [], 'symbol'):
        lid = sym[1]; pins = {}
        def walk(node):
            for e in node:
                if isinstance(e, list) and e:
                    if e[0] == 'pin':
                        nm = first(e, 'name'); nb = first(e, 'number')
                        if nb: pins[str(nb[1])] = str(nm[1]) if nm else ''
                    else: walk(e)
        walk(sym); libs[str(lid)] = pins
    refs = {}
    for sym in find(t, 'symbol'):
        lid = first(sym, 'lib_id'); props = {str(p[1]): str(p[2]) for p in find(sym, 'property')}
        if lid and 'Reference' in props:
            refs[props['Reference']] = dict(lib=str(lid[1]), props=props)
    return libs, refs
out = {}
for key, name in BOARDS.items():
    t = parse(open(f'{R}/kicad/{name}/{name}.kicad_pcb').read())[0]
    libs, srefs = sch_pins(name)
    edges = []
    for g in t:
        if not (isinstance(g, list) and g and str(g[0]).startswith('gr_')): continue
        lay = first(g, 'layer')
        if not lay or lay[1] != 'Edge.Cuts': continue
        kind = g[0]
        if kind == 'gr_line': edges.append(['L', *map(num, first(g,'start')[1:3]), *map(num, first(g,'end')[1:3])])
        elif kind == 'gr_arc': edges.append(['A', *map(num, first(g,'start')[1:3]), *map(num, first(g,'mid')[1:3]), *map(num, first(g,'end')[1:3])])
        elif kind == 'gr_circle': edges.append(['C', *map(num, first(g,'center')[1:3]), *map(num, first(g,'end')[1:3])])
        elif kind == 'gr_rect': edges.append(['R', *map(num, first(g,'start')[1:3]), *map(num, first(g,'end')[1:3])])
        elif kind == 'gr_poly':
            pts = [[num(p[1]), num(p[2])] for p in find(first(g,'pts'), 'xy')]; edges.append(['P', pts])
    fps = []
    for fp in find(t, 'footprint'):
        at = first(fp, 'at'); layer = str(first(fp, 'layer')[1])
        props = {str(p[1]): str(p[2]) for p in find(fp, 'property')}
        for tx in find(fp, 'fp_text'):
            if tx[1] in ('reference', 'value'): props.setdefault(tx[1].capitalize(), str(tx[2]))
        ref = props.get('Reference', '?')
        pads = []
        for pd in find(fp, 'pad'):
            pat = first(pd, 'at'); sz = first(pd, 'size'); net = first(pd, 'net')
            rot = (num(pat[3]) if len(pat) > 3 else 0.0)
            ax, ay = xf(at, (num(pat[1]), num(pat[2])))
            pads.append(dict(n=str(pd[1]), type=str(pd[2]), shape=str(pd[3]), x=round(ax,3), y=round(ay,3),
                             w=num(sz[1]), h=num(sz[2]), rot=rot, net=str(net[2]) if net and len(net) > 2 else ''))
        cy = []
        for ln in find(fp, 'fp_line') + find(fp, 'fp_rect') + find(fp, 'fp_poly') + find(fp, 'fp_circle') + find(fp, 'fp_arc'):
            lay = first(ln, 'layer')
            if lay and str(lay[1]).endswith('CrtYd'):
                for k in ('start', 'end', 'mid', 'center'):
                    e = first(ln, k)
                    if e: cy.append(xf(at, (num(e[1]), num(e[2]))))
                if ln[0] == 'fp_poly':
                    for p in find(first(ln, 'pts'), 'xy'): cy.append(xf(at, (num(p[1]), num(p[2]))))
                if ln[0] == 'fp_circle':
                    c = first(ln,'center'); e = first(ln,'end'); r = math.hypot(num(e[1])-num(c[1]), num(e[2])-num(c[2]))
                    cc = xf(at, (num(c[1]), num(c[2]))); cy += [(cc[0]-r, cc[1]-r), (cc[0]+r, cc[1]+r)]
        if not cy:
            for p in pads: cy += [(p['x']-p['w']/2, p['y']-p['h']/2), (p['x']+p['w']/2, p['y']+p['h']/2)]
        if not cy: cy = [(num(at[1]), num(at[2]))]
        xs = [c[0] for c in cy]; ys = [c[1] for c in cy]
        s = srefs.get(ref, {})
        pinnames = libs.get(s.get('lib', ''), {})
        fps.append(dict(ref=ref, value=props.get('Value', ''), fp=str(fp[1]).split(':')[-1], lib=str(fp[1]), layer=layer,
                        x=num(at[1]), y=num(at[2]), rot=num(at[3]) if len(at) > 3 else 0.0,
                        bb=[round(min(xs),3), round(min(ys),3), round(max(xs),3), round(max(ys),3)],
                        pads=pads, sym=s.get('lib', ''), pinnames=pinnames,
                        dnp=('dnp' in [str(x) for x in fp if not isinstance(x, list)]) or any(isinstance(x, list) and x and x[0]=='attr' and 'dnp' in x for x in fp),
                        props={k: v for k, v in props.items() if k not in ('Reference', 'Value', 'Footprint', 'Datasheet', 'Description')}))
    out[key] = dict(name=name, edges=edges, fps=fps)
    print(key, len(fps), 'footprints,', len(edges), 'edge items,', sum(1 for f in fps if f['pinnames']), 'with schematic pin names')
json.dump(out, open('boards_raw.json', 'w'))
