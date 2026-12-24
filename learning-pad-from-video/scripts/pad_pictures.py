"""Small shapes for learning pad pictures (dark, rounded style). Standard library only.
Use: from pad_pictures import *; save(folder, name, title, [parts]). Run it with a folder to draw a sample."""
import math, os
C=dict(s='#1c241a',band='#1a2218',ink='#e7ecdf',mut='#a3ad9b',line='#334030',leaf='#8cc47f',leafs='#25371f',seed='#ddb25e',seeds='#3a2f17',soil='#c79a6f',soils='#33261a',tom='#e57a62',toms='#3b211b',sky='#86b6d4',skys='#1b2c36',dk='#13210f')
F="'Bricolage Grotesque',ui-rounded,'SF Pro Rounded','Trebuchet MS',system-ui,sans-serif"
def t(x,y,s,size=34,fill='ink',a='middle',w=800): 
    return f'<text x="{x}" y="{y}" font-size="{size}" font-weight="{w}" fill="{C[fill]}" text-anchor="{a}">{s}</text>'
def p(d,stroke='ink',w=6,fill='none',extra=''):
    f=C.get(fill,fill); s=C.get(stroke,stroke)
    return f'<path d="{d}" fill="{f}" stroke="{s}" stroke-width="{w}" stroke-linecap="round" stroke-linejoin="round" {extra}/>'
def r(x,y,w,h,rx=12,fill='band',stroke='line',sw=4,extra=''):
    return f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="{rx}" fill="{C.get(fill,fill)}" stroke="{C.get(stroke,stroke)}" stroke-width="{sw}" {extra}/>'
def c(x,y,R,fill='leaf',stroke='none',sw=0,extra=''):
    return f'<circle cx="{x}" cy="{y}" r="{R}" fill="{C.get(fill,fill)}" stroke="{C.get(stroke,stroke)}" stroke-width="{sw}" {extra}/>'
def arrow(x1,y1,x2,y2,col='mut',w=6):
    a=math.atan2(y2-y1,x2-x1); L=18
    h=''.join(f'M{x2} {y2}L{x2-L*math.cos(a+s):.1f} {y2-L*math.sin(a+s):.1f}' for s in(.55,-.55))
    return p(f'M{x1} {y1}L{x2} {y2}{h}',col,w)
def g(inner,tr): return f'<g transform="{tr}">{inner}</g>'
def save(folder,name,title,body,h=440):
    svg=f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 960 {h}" role="img" font-family="{F}"><title>{title}</title><rect width="960" height="{h}" rx="28" fill="{C["s"]}"/>{"".join(body)}</svg>\n'
    open(os.path.join(folder,name+'.svg'),'w').write(svg)
def star(x,y,R,col='seed',extra='',ratio=.45,fill=None):
    pts=[]
    for i in range(10):
        q=R if i%2==0 else R*ratio; a=-math.pi/2+i*math.pi/5
        pts.append(f'{x+q*math.cos(a):.1f} {y+q*math.sin(a):.1f}')
    return p('M'+'L'.join(pts)+'Z',col,5,fill or C[col],extra)
def face(x,y,R,fill='soil',mood=0,dim=''):
    return c(x,y,R,fill,extra=dim)+c(x-R*.33,y-R*.1,R*.1,'dk')+c(x+R*.33,y-R*.1,R*.1,'dk')+p(f'M{x-R*.35} {y+R*.38}Q{x} {y+R*(.38+mood)} {x+R*.35} {y+R*.38}','dk',max(4,R*.08))
def phone(x,y,s=1,col='sky'):
    return g(r(-34,-60,68,120,14,'band',col,6)+c(0,44,6,col)+r(-20,-42,40,14,5,col,col,0)+r(-20,-18,28,10,5,'line','line',0)+r(-20,2,36,10,5,'line','line',0),f'translate({x} {y}) scale({s})')
def bubble(x,y,s=1,col='tom'):
    return g(p('M-60 -40H60Q74 -40 74 -26V22Q74 36 60 36H0L-28 62V36H-60Q-74 36 -74 22V-26Q-74 -40 -60 -40Z',col,6,'toms' if col=='tom' else 'skys')+p('M-14 -22V4',col,9)+c(-14,20,6,col)+p('M14 -22V4',col,9)+c(14,20,6,col),f'translate({x} {y}) scale({s})')
def play(x,y,s=1,col='tom'):
    return g(r(-62,-42,124,84,16,'toms',col,6)+p('M-14 -20L22 0L-14 20Z',col,5,col),f'translate({x} {y}) scale({s})')
def paper(x,y,s=1):
    return g(r(-46,-56,92,112,8,'band','seed',6)+r(-32,-40,64,18,4,'seed','seed',0)+''.join(p(f'M-30 {q}H{30 if q<40 else 6}','mut',5) for q in(-6,12,30)),f'translate({x} {y}) scale({s})')
def radio(x,y,s=1,col='seed',dial=30):
    a=math.radians(dial-90)
    return g(p('M60 -80L120 -160',col,7)+c(120,-160,8,col)+r(-140,-80,280,170,26,'band',col,7)+c(-70,5,50,'s',col,6)+''.join(c(-70+q*math.cos(k),5+q*math.sin(k),4.5,col) for q,n in((0,1),(16,6),(32,12)) for k in [2*math.pi*j/n for j in range(n)])+r(0,-54,112,46,10,'s',col,5)+''.join(p(f'M{16+16*j} -20V-32','mut',4) for j in range(6))+p('M66 -14V-46','tom',6)+c(34,46,22,'s',col,5)+p(f'M34 46L{34+17*math.cos(a):.1f} {46+17*math.sin(a):.1f}',col,5)+c(86,46,16,'s',col,5),f'translate({x} {y}) scale({s})')
def wave(x0,x1,y,A,L,ph=0,col='leaf',w=7,extra=''):
    pts=[f'{x:.0f} {y-A*math.sin(2*math.pi*(x-x0)/L+ph):.1f}' for x in range(int(x0),int(x1)+1,6)]
    return p('M'+'L'.join(pts),col,w,extra=extra)


if __name__=='__main__':
    import sys
    out=sys.argv[1] if len(sys.argv)>1 else '.'
    save(out,'sample','A steady wave next to a broken one',[
        wave(90,410,200,50,160), t(250,350,'One signal',32),
        ''.join(wave(550+i*80,600+i*80,200-(-1)**i*40,30,50,i,'tom') for i in range(4)), t(710,350,'Many fragments',32)])
    print('wrote',os.path.join(out,'sample.svg'))
