from lit import *
def popsicle(bg=("#4A0B2C","#22030F"),glow=("#FF3D66",.26),shade=("#000",.6),small=False):
    """`small` is for 16 points: the same thing, larger, with fewer and thicker ridges"""
    a=Art(); a.fill(TILE,a.grad((0,bg[0],1),(1,bg[1],1)))
    a.add('<ellipse cx="512" cy="430" rx="430" ry="400" fill="'+glow[0]+'" opacity="'+str(glow[1])+'" filter="url(#b70)"/>')
    a.add('<g transform="rotate(8 512 520)'+(' translate(512 516) scale(1.1) translate(-512 -516)' if small else '')+'">')
    st="M444 700 H580 V904 A68 68 0 0 1 444 904Z"; a.clip("st",st)
    a.fill(st,"#000",.5,26,"translate(0 20)"); a.fill(st,a.grad((0,"#B98A5E",1),(.25,"#F2D2A4",1),(1,"#E3B985",1)))
    a.inside("st",lambda:(a.line(st,"#8A5A33",26,.55,14),a.line("M476 776 V900","#FFF3DC",12,.7,4),a.fill("M400 690 H620 V776 H400Z","#5A2A1A",.7,14)))
    L,R,T,B=222,802,74,752; r=290; c=T+r
    bite="A72 72 0 0 0 664 226 A78 78 0 0 0 740 316 A82 82 0 0 0 802 430"
    d=f"M{L} {c} A{r} {r} 0 0 1 626 97 {bite} V{B-86} A86 86 0 0 1 {R-86} {B} H{L+86} A86 86 0 0 1 {L} {B-86}Z"
    a.clip("po",d)
    a.fill(d,shade[0],shade[1],26,"translate(0 30)")
    a.fill(d,a.rad(420,330,560,(0,"#FF9478",1),(.4,"#FF5A60",1),(.78,"#F42E54",1),(1,"#CF1242",1)))
    def body():
        a.line(d,"#7D0530",56,.6,26); a.line(d,"#A80B3A",12,.5,8)
        a.line("M626 97 "+bite,"#FFD9CC",26,.95,4)      # where it was bitten
        a.line("M626 97 "+bite,"#FFFFFF",10,.8)
        x,b=500,518; o=170; k=61; s=58
        big=f"M{x+o} {b-64} V{b} A{o} {o} 0 0 1 {x-o} {b} V{b-152} A{o} {o} 0 0 1 {x+52} {b-152-162}"
        inner=f"M{x-k} {b+34} V{b-128} A{k} {k} 0 0 1 {x+k} {b-128} V{b+4}"
        if small:
            s=78; inner=f"M{x} {b-120} V{b-20}"
        for q in (big,inner): a.groove(q,s,"#8E0A38" if small else "#C2164A","#5E0224","#FFC4B4")
        a.line(f"M{L+34} 480 V372 C{L+36} 270 318 158 400 126","#fff",15,.8,4); a.line(f"M{L+34} 572 V552","#fff",15,.8,4)
        a.line(f"M{L+40} {B-60} Q{L+50} {B-26} {L+90} {B-24} H{R-90} Q{R-46} {B-26} {R-32} {B-70}","#FFC9B8",14,.55,8)
    a.inside("po",body); a.add('</g>'); a.rim(.6,.3); return a.svg()
MENU=("M2.8 7 A6.2 6.2 0 0 1 11.7 1.42 A1.75 1.75 0 0 0 12.9 4.1 A1.9 1.9 0 0 0 15.2 6.6 V11 A1.8 1.8 0 0 1 13.4 12.8 H4.6 A1.8 1.8 0 0 1 2.8 11Z",
      "M12.25 7.4 V8 A3.35 3.35 0 0 1 5.55 8 V6.9 A3.35 3.35 0 0 1 9.4 3.6 M8.9 6.9 V8", "M7.6 13.8 H10.4 V16.2 A1.4 1.4 0 0 1 7.6 16.2Z")
def menu():
    """18 by 18 points for the menu bar, which only uses how opaque it is: a wider body, a larger bite, one ridge"""
    body,ridges,stick=MENU
    return ('<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 18 18"><mask id="ridges"><rect width="18" height="18" fill="#fff"/>'
            f'<path d="{ridges}" fill="none" stroke="#000" stroke-width="1.3" stroke-linecap="round"/></mask><path d="{body}" mask="url(#ridges)"/><path d="{stick}"/></svg>')
if __name__=="__main__":
    # The vectors. `export.swift` makes the pictures from them, because sips does not draw blurs.
    for name,art in (("icon",popsicle()),("icon-small",popsicle(small=True)),("menu",menu())): open(sys.argv[1]+f"/{name}.svg","w").write(art)
