import json, math
raw = json.load(open('boards_raw.json')); D = json.load(open('guide_full.json'))
def arc_cmd(sx,sy,mx,my,ex,ey):
    ax,ay,bx,by,cx,cy=sx,sy,mx,my,ex,ey
    dd=2*(ax*(by-cy)+bx*(cy-ay)+cx*(ay-by))
    ux=((ax*ax+ay*ay)*(by-cy)+(bx*bx+by*by)*(cy-ay)+(cx*cx+cy*cy)*(ay-by))/dd
    uy=((ax*ax+ay*ay)*(cx-bx)+(bx*bx+by*by)*(ax-cx)+(cx*cx+cy*cy)*(bx-ax))/dd
    r=math.hypot(ax-ux,ay-uy)
    a1=math.atan2(sy-uy,sx-ux); a2=math.atan2(my-uy,mx-ux); a3=math.atan2(ey-uy,ex-ux)
    def ccw(a,b): return (b-a)%(2*math.pi)
    sweep_ccw = ccw(a1,a2) < ccw(a1,a3)          # going a1->a2->a3 increasing angle
    span = ccw(a1,a3) if sweep_ccw else ccw(a3,a1)
    large = 1 if span > math.pi else 0
    sweep = 1 if sweep_ccw else 0                 # SVG: sweep 1 = increasing angle (y down)
    return r, large, sweep
for bk, b in raw.items():
    ex=[];ey=[]
    for it in b['edges']:
        if it[0]=='P':
            for p in it[1]: ex.append(p[0]); ey.append(p[1])
        else:
            v=it[1:]; ex+=v[0::2]; ey+=v[1::2]
    x0,y0=min(ex),min(ey)
    segs=[]; closed=[]
    for it in b['edges']:
        k=it[0]
        if k=='L': segs.append(dict(a=(it[1],it[2]),b=(it[3],it[4]),cmd=lambda e,s=None:f"L{e[0]-x0:.3f} {e[1]-y0:.3f}",kind='L'))
        elif k=='A':
            s=(it[1],it[2]); m=(it[3],it[4]); e=(it[5],it[6]); r,large,sw=arc_cmd(*s,*m,*e)
            segs.append(dict(a=s,b=e,kind='A',r=r,large=large,sw=sw))
        elif k=='C':
            cx,cy,exx,eyy=it[1:]; r=math.hypot(exx-cx,eyy-cy)
            closed.append(f"M{cx-r-x0:.3f} {cy-y0:.3f}a{r:.3f} {r:.3f} 0 1 0 {2*r:.3f} 0a{r:.3f} {r:.3f} 0 1 0 {-2*r:.3f} 0Z")
        elif k=='R':
            closed.append(f"M{it[1]-x0:.3f} {it[2]-y0:.3f}H{it[3]-x0:.3f}V{it[4]-y0:.3f}H{it[1]-x0:.3f}Z")
        elif k=='P':
            closed.append('M'+'L'.join(f"{p[0]-x0:.3f} {p[1]-y0:.3f}" for p in it[1])+'Z')
    def close(p,q): return math.hypot(p[0]-q[0],p[1]-q[1])<0.02
    def emit(s, rev):
        a,b_=(s['b'],s['a']) if rev else (s['a'],s['b'])
        if s['kind']=='L': return f"L{b_[0]-x0:.3f} {b_[1]-y0:.3f}"
        sw=s['sw'] if not rev else 1-s['sw']
        return f"A{s['r']:.3f} {s['r']:.3f} 0 {s['large']} {sw} {b_[0]-x0:.3f} {b_[1]-y0:.3f}"
    left=segs[:]; loops=0
    while left:
        s=left.pop(0); start=s['a']; cur=s['b']; path=f"M{start[0]-x0:.3f} {start[1]-y0:.3f}"+emit(s,False)
        while not close(cur,start):
            for i,t in enumerate(left):
                if close(t['a'],cur): path+=emit(t,False); cur=t['b']; left.pop(i); break
                if close(t['b'],cur): path+=emit(t,True); cur=t['a']; left.pop(i); break
            else: print(bk,'open loop'); break
        closed.append(path+'Z'); loops+=1
    D['boards'][bk]['outline']=' '.join(closed)
    print(bk,'loops',loops+len(closed)-loops)
json.dump(D,open('guide_full.json','w'),separators=(',',':'))
