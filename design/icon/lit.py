import math,re,sys
def squircle(e=336,h=.25):
    """straight sides that ease into the corners"""
    k=e*h; f=1024-e; g=1024-k
    return f"M{e} 0 H{f} C{g} 0 1024 {k} 1024 {e} V{f} C1024 {g} {g} 1024 {f} 1024 H{e} C{k} 1024 0 {g} 0 {f} V{e} C0 {k} {k} 0 {e} 0Z"
TILE=squircle()
class Art:
    def __init__(s): s.d=[]; s.b=[]; s.n=0; [s.blur(v) for v in (4,8,14,26,44,70)]; s.clip("tile",TILE)
    def blur(s,v): s.d.append(f'<filter id="b{v}" filterUnits="userSpaceOnUse" x="-300" y="-300" width="1624" height="1624"><feGaussianBlur stdDeviation="{v}"/></filter>')
    def clip(s,i,d): s.d.append(f'<clipPath id="{i}"><path d="{d}"/></clipPath>')
    def grad(s,*stops,x1=0,y1=0,x2=0,y2=1,box=None):
        s.n+=1; i=f"g{s.n}"; u='' if box is None else 'gradientUnits="userSpaceOnUse" '
        if box: x1,y1,x2,y2=box
        s.d.append(f'<linearGradient id="{i}" {u}x1="{x1}" y1="{y1}" x2="{x2}" y2="{y2}">'+"".join(f'<stop offset="{o}" stop-color="{c}" stop-opacity="{a}"/>' for o,c,a in stops)+'</linearGradient>'); return f"url(#{i})"
    def rad(s,cx,cy,r,*stops):
        s.n+=1; i=f"g{s.n}"; s.d.append(f'<radialGradient id="{i}" gradientUnits="userSpaceOnUse" cx="{cx}" cy="{cy}" r="{r}">'+"".join(f'<stop offset="{o}" stop-color="{c}" stop-opacity="{a}"/>' for o,c,a in stops)+'</radialGradient>'); return f"url(#{i})"
    def add(s,x): s.b.append(x)
    def fill(s,d,c,o=1,f=None,t=""): s.add(f'<path d="{d}" fill="{c}" opacity="{o}"'+(f' filter="url(#b{f})"' if f else '')+(f' transform="{t}"' if t else '')+'/>')
    def line(s,d,c,w,o=1,f=None,t=""): s.add(f'<path d="{d}" fill="none" stroke="{c}" stroke-width="{w}" stroke-linecap="round" stroke-linejoin="round" opacity="{o}"'+(f' filter="url(#b{f})"' if f else '')+(f' transform="{t}"' if t else '')+'/>')
    def inside(s,i,fn): s.add(f'<g clip-path="url(#{i})">'); fn(); s.add('</g>')
    def rim(s,top=.75,bottom=.28):
        """light caught by the edge of the tile"""
        s.line(TILE,s.grad((0,"#fff",top),(.22,"#fff",.10),(.7,"#fff",.05),(1,"#fff",bottom)),9)
        s.line(TILE,"#fff",26,.16,14); s.line(TILE,"#000",4,.22)
    def groove(s,d,w,bed,wall,lip,lo=.6):
        """a line pressed into something soft: a bed, a wall in shadow at the top, light on the lower lip"""
        s.n+=1; i=f"m{s.n}"
        s.d.append(f'<mask id="{i}" maskUnits="userSpaceOnUse" x="0" y="0" width="1024" height="1024"><path d="{d}" fill="none" stroke="#fff" stroke-width="{w}" stroke-linecap="round" stroke-linejoin="round"/></mask>')
        s.line(d,wall,w*1.25,.35,14); s.line(d,lip,w,lo,4,f"translate(0 {w*.15:.1f})")
        s.add(f'<g mask="url(#{i})">'); s.line(d,bed,w+4); s.line(d,wall,w*.75,.95,8,f"translate(0 {-w*.42:.1f})"); s.line(d,"#FF6A6E",w*.4,.55,8,f"translate(0 {w*.42:.1f})"); s.add('</g>')
    def svg(s): return f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1024 1024"><defs>{"".join(s.d)}</defs><g clip-path="url(#tile)">{"".join(s.b)}</g></svg>'

def tongue(a,cx,top,w,tip,i="tg",turn=0,ridge=1.0):
    n=w*.84; cy=tip-w*.98
    d=f"M{cx-n} {top} C{cx-n} {top+w*.5} {cx-w} {cy-w*.55} {cx-w} {cy} C{cx-w} {cy+w*.60} {cx-w*.55} {tip} {cx} {tip} C{cx+w*.55} {tip} {cx+w} {cy+w*.60} {cx+w} {cy} C{cx+w} {cy-w*.55} {cx+n} {top+w*.5} {cx+n} {top} Z"
    a.clip(i,d); a.add(f'<g transform="rotate({turn} {cx} {top})">')
    a.fill(d,"#000",.6,26,f"translate(0 {w*.11:.0f})")
    a.fill(d,a.rad(cx-w*.25,cy-w*.35,w*1.75,(0,"#FF8A74",1),(.38,"#FF5560",1),(.75,"#F22C52",1),(1,"#C70F40",1)))
    def body():
        a.line(d,"#7D0530",w*.22,.6,26); a.line(d,"#A80B3A",w*.05,.55,8)
        a.line(f"M{cx-w*.86} {cy+w*.12} C{cx-w*.82} {cy+w*.6} {cx-w*.45} {tip-w*.1} {cx} {tip-w*.1} C{cx+w*.45} {tip-w*.1} {cx+w*.82} {cy+w*.6} {cx+w*.86} {cy+w*.12}","#FFC9B8",w*.05,.6,8)
        o=w*.60; k=w*.215; s=w*.205*ridge; b=cy+w*.02
        big=f"M{cx+o} {b-w*.34} V{b} A{o} {o} 0 0 1 {cx-o} {b} V{b-w*.36} A{o} {o*.9} 0 0 1 {cx+o*.52} {b-w*.36-o*.77}"
        small=f"M{cx-k} {b+w*.14} V{b-w*.28} A{k} {k} 0 0 1 {cx+k} {b-w*.28} V{b+w*.02}"
        for q in (big,small): a.groove(q,s,"#C2164A","#5E0224","#FFC4B4")
        a.line(f"M{cx-w*.80} {cy-w*.42} C{cx-w*.86} {cy-w*.2} {cx-w*.86} {cy} {cx-w*.83} {cy+w*.2}","#fff",w*.055,.75,4)   # wet
        a.fill(f"M{cx-w*1.2} {top-10} H{cx+w*1.2} V{top+w*.34} H{cx-w*1.2}Z","#3A0218",.75,26)
    a.inside(i,body); a.add("</g>"); return d
def eye(a,x,y,r,lid,look,tilt=0):
    """half shut, and looking somewhere"""
    i=f"e{int(x)}"; d=f"M{x-r} {y+lid} A{r} {r} 0 0 0 {x+r} {y+lid} Q{x+r} {y+lid-14} {x+r-14} {y+lid-14} H{x-r+14} Q{x-r} {y+lid-14} {x-r} {y+lid} Z"
    a.clip(i,d); t=f'transform="rotate({tilt} {x} {y})"'
    a.add(f"<g {t}>"); a.fill(d,"#000",.5,14,"translate(0 10)"); a.fill(d,a.grad((0,"#CFCBD6",1),(.35,"#FFFFFF",1),(1,"#FFFFFF",1)))
    a.inside(i,lambda:a.add(f'<circle cx="{x+look[0]}" cy="{y+look[1]}" r="{r*.46}" fill="#141216"/>')); a.add("</g>")

def face():     # the tile is a deadpan face, and its tongue is a print
    a=Art(); a.fill(TILE,a.grad((0,"#3A3940",1),(.5,"#1D1C21",1),(1,"#0D0C10",1)))
    a.add(f'<ellipse cx="512" cy="90" rx="430" ry="190" fill="#fff" opacity=".13" filter="url(#b70)"/>')
    eye(a,316,206,122,0,(42,42),-5); eye(a,708,206,122,0,(42,42),5)
    m="M170 416 Q512 484 854 416"
    a.line(m,"#fff",40,.22,4,"translate(0 8)"); a.line(m,"#050406",42)
    tongue(a,552,440,252,952,turn=-3)
    a.line("M300 456 Q540 472 800 452","#000",44,.6,14); a.line(m,"#050406",36)
    a.rim(); return a.svg()
def mouth():    # the tile is an open mouth
    a=Art(); a.fill(TILE,a.grad((0,"#5A0A2C",1),(.55,"#2A0416",1),(1,"#14020B",1)))
    a.fill("M0 1024 V700 H1024 V1024Z","#C21648",.35,70)
    tongue(a,520,214,312,956,turn=-2)
    a.fill("M120 180 H904 V318 H120Z","#14020B",.6,44)
    for x,w in ((-90,250),(174,334),(522,334),(870,250)):
        t=f"M{x} -40 H{x+w} V190 A62 62 0 0 1 {x+w-62} 252 H{x+62} A62 62 0 0 1 {x} 190Z"
        a.fill(t,"#000",.5,14,"translate(0 18)"); a.fill(t,a.grad((0,"#F3EDF0",1),(.5,"#FFFFFF",1),(.8,"#FBF6F6",1),(1,"#CDBBC6",1)))
        i=f"t{x+99}"; a.clip(i,t); a.inside(i,lambda t=t:(a.line(t,"#7A5468",26,.45,14),a.fill(f"M{x+44} 60 H{x+74} V176 H{x+44}Z","#fff",.9,8)))
    a.rim(.95,.3); return a.svg()
def thumb():    # a thumb that has seen everything
    a=Art(); a.fill(TILE,a.grad((0,"#FF9A3D",1),(.55,"#FF5A3C",1),(1,"#F5245A",1)))
    a.add('<ellipse cx="330" cy="120" rx="420" ry="220" fill="#FFE0A0" opacity=".5" filter="url(#b70)"/>')
    d="M190 500 C190 270 330 132 512 132 C694 132 834 270 834 500 C834 660 776 760 772 880 L784 1100 H240 L252 880 C248 760 190 660 190 500Z"
    a.clip("th",d); a.fill(d,"#7A0A24",.55,44,"translate(0 34)"); a.fill(d,a.grad((0,"#3B2A33",1),(.4,"#1C1218",1),(1,"#0E080C",1)))
    def body():
        a.line(d,"#FFB37A",22,.65,14); a.line(d,"#fff",6,.35)
        g=a.grad((0,"#FFB057",1),(1,"#FF3D55",1),box=(0,200,0,560))
        for w,ry,l,r in ((226,240,560,500),(134,148,452,500)):
            q=f"M{512-w} {l} V450 A{w} {ry} 0 0 1 {512+w} 450 V{r}"; a.line(q,"#000",50,.6,8,"translate(0 -8)"); a.line(q,g,46)
        q="M512 474 V432"; a.line(q,g,46)
    a.inside("th",body)
    eye(a,400,640,90,0,(-32,30),-5); eye(a,624,640,90,0,(-32,30),5)
    a.rim(.95,.4); return a.svg()
for n,f in (("face",face),("mouth",mouth)): open(n+".svg","w").write(f())
