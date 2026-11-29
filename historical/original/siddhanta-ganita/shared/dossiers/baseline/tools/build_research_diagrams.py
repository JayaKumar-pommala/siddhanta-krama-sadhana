"""Generate reproducible SVG illustrations of source-led geometry.

These are newly authored mathematical illustrations, not manuscript images.
All numerical labels use the native library or exact illustrative inputs.
SVG ellipse/rotation is drawing notation only, never a production astronomy
formula. English drawing labels map to Sanskrit terminology in the Markdown.
Run from the repository root with python tools/build_research_diagrams.py.
No external dependencies.
"""
from pathlib import Path
from html import escape
from fractions import Fraction
from math import sqrt
import sys
ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))
from src.jya import jya, koti_jya, inverse_jya
from src.astronomy_math import local_rising_periods, eclipse_geometry
OUT = ROOT / 'assets' / 'images'
OUT.mkdir(exist_ok=True, parents=True)
INK='#172b3d'; MUTED='#536579'; GOLD='#a66b13'; TEAL='#087d79'; BLUE='#356bb2'; FAINT='#d8e0e6'; BG='#ffffff'; LIGHT='#f3f7fa'
class Diagram:
    def __init__(self, title, subtitle, h=500):
        self.h=h; self.a=[f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 900 {h}" role="img">',f'<title>{escape(title)}</title><desc>{escape(subtitle)}</desc>',f'<rect width="900" height="{h}" rx="16" fill="{BG}"/>']
        self.text(32,41,title,25,INK,bold=True); self.text(32,67,subtitle,14,MUTED); self.line(32,84,868,84,FAINT,1)
    def text(self,x,y,s,size=15,c=INK,anchor='start',bold=False): self.a.append(f'<text x="{x}" y="{y}" font-family="DejaVu Sans, Arial, sans-serif" font-size="{size}" fill="{c}" text-anchor="{anchor}" font-weight="{600 if bold else 400}">{escape(str(s))}</text>')
    def line(self,x1,y1,x2,y2,c=INK,w=2,dash=None): self.a.append(f'<line x1="{x1}" y1="{y1}" x2="{x2}" y2="{y2}" stroke="{c}" stroke-width="{w}" stroke-linecap="round"'+(f' stroke-dasharray="{dash}"' if dash else '')+'/>')
    def circle(self,x,y,r,c=INK,w=2,fill='none',dash=None): self.a.append(f'<circle cx="{x}" cy="{y}" r="{r}" stroke="{c}" stroke-width="{w}" fill="{fill}"'+(f' stroke-dasharray="{dash}"' if dash else '')+'/>')
    def ellipse(self,x,y,rx,ry,c=INK,w=2,rotate=0,dash=None): self.a.append(f'<ellipse cx="{x}" cy="{y}" rx="{rx}" ry="{ry}" fill="none" stroke="{c}" stroke-width="{w}" transform="rotate({rotate} {x} {y})"'+(f' stroke-dasharray="{dash}"' if dash else '')+'/>')
    def rect(self,x,y,w,h,fill=LIGHT,c=FAINT): self.a.append(f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="7" fill="{fill}" stroke="{c}"/>')
    def path(self,d,c=INK,w=2,fill='none',dash=None): self.a.append(f'<path d="{d}" stroke="{c}" stroke-width="{w}" fill="{fill}" stroke-linecap="round" stroke-linejoin="round"'+(f' stroke-dasharray="{dash}"' if dash else '')+'/>')
    def dot(self,x,y,c=INK): self.circle(x,y,3.8,c,0,c)
    def panel(self,x,y,w,heading,lines):
        self.rect(x,y,w,48+27*len(lines)); self.text(x+17,y+27,heading,17,INK,bold=True)
        for i,line in enumerate(lines): self.text(x+17,y+56+27*i,line,14,MUTED)
    def save(self,name,foot):
        self.line(32,self.h-37,868,self.h-37,FAINT,1); self.text(32,self.h-15,foot,12,MUTED); self.a.append('</svg>'); (OUT/(name+'.svg')).write_text('\n'.join(self.a),encoding='utf-8')

def sagitta():
    d=Diagram('Two sagittas and the half-chord','AB 2.17 | exact illustrative circle: R = 5, V1 = 2, V2 = 8')
    x,y,r=260,275,150; cy=y-90; l=x-120; rr=x+120
    d.circle(x,y,r,FAINT,2); d.path(f'M{l} {cy} A150 150 0 0 1 {rr} {cy}',GOLD,4)
    d.line(l,cy,rr,cy,INK,2); d.line(x,cy,rr,cy,BLUE,4); d.line(x,y-r,x,cy,GOLD,5); d.line(x,cy,x,y+r,TEAL,4); d.line(x,y,rr,cy,INK,2); d.dot(x,y); d.dot(x,cy); d.text(x+8,y+20,'O'); d.text(x+8,cy-7,'M'); d.text(394,cy+4,'B'); d.text(126,cy+4,'A'); d.text(273,151,'V1 = 2',15,GOLD); d.text(273,375,'V2 = 8',15,TEAL); d.text(315,cy-12,'J = 4',15,BLUE); d.text(330,244,'R = 5',14); d.text(244,246,'K = 3',14,INK,'end'); d.path(f'M{x+12} {cy} v12 h-12',INK,1)
    d.panel(480,145,375,'Exact closure',['J² + K² = R²','16 + 9 = 25','J² = V1 × V2 = 16','V1 + V2 = 2R = 10'])
    d.save('sagitta-proof','AB 2.17: source identity; annotated construction and labels are derived.')

def interpolation():
    d=Diagram('Interpolation and its inverse','SS 2.31–33 | A = 1440 kala; preceding node n = 6',490)
    x0,y0=110,335; x1,y1=505,130; xi=x0+(x1-x0)*.4; yi=y0+(y1-y0)*.4
    d.line(x0,380,x1+30,380,INK); d.line(x0,380,x0,110,INK); d.line(x0,y0,x1,y1,TEAL,4); d.line(xi,380,xi,yi,BLUE,2,'5 4'); d.line(x0,yi,xi,yi,BLUE,2,'5 4'); d.line(x1,380,x1,y1,FAINT,1,'4 4'); d.line(x0,y1,x1,y1,FAINT,1,'4 4');
    for x,y in [(x0,y0),(xi,yi),(x1,y1)]: d.dot(x,y,TEAL)
    for x,s in [(x0,'1350'),(xi,'1440'),(x1,'1575')]: d.text(x,404,s,14,INK,'middle')
    for y,s in [(y0,'1315'),(yi,'1397'),(y1,'1520')]: d.text(x0-10,y+5,s,14,INK,'end')
    d.text(310,429,'Arc A (kala)',15,INK,'middle'); d.text(34,104,'J',15,INK); d.panel(563,130,300,'Forward / inverse',['Step = 225','Remainder = 90','Difference = 205','Addition = 82','1397 → 1440 kala'])
    d.save('jya-interpolation','Local plot uses exactly the linear table segment; not a continuous geometric arc.')

def daycircle():
    d=Diagram('Day-circle radius and declination','SS 2.60–63 | cross-section, illustrated with J = 1719 and K = 2978')
    x,y,r=255,270,160; j=160*1719/3438; k=160*2978/3438
    d.circle(x,y,r,FAINT,2); d.line(x-r-8,y,x+r+8,y,INK,2); d.line(x,y-r-8,x,y+r+8,INK,1.5,'5 4'); d.line(x-k,y-j,x+k,y-j,TEAL,4); d.line(x,y,x+k,y-j,GOLD,3); d.line(x,y,x,y-j,BLUE,3); d.dot(x,y); d.dot(x,y-j); d.dot(x+k,y-j); d.text(x+10,y+20,'O'); d.text(x+9,y-j-10,'Day-circle section',15,TEAL); d.text(x+42,y-j+21,'H = K',14,TEAL); d.text(x-10,y-j/2,'J',15,BLUE,'end'); d.text(x+k/2+10,y-j/2+23,'R',15,GOLD); d.text(43,y+24,'Equinoctial reference',13,MUTED)
    d.panel(480,125,380,'Native quantities',['R = 3438','Declination ordinate J = 1719','Versed ordinate V = 460','H = R − V = 2978'])
    d.text(480,322,'Rounded table ordinates shown;',14,MUTED); d.text(480,344,'geometric circle is schematic.',14,MUTED); d.text(480,383,'Char arc is a separate inverse lookup.',14,INK)
    d.save('day-circle','Source: SS 2.60; cross-section is a derived explanatory drawing, not a manuscript figure.')

def shadow():
    d=Diagram('Gnomon, shadow and hypotenuse','SS 3.8, 3.12–14, 3.20–22 | exact 12 : 9 : 15 triangle',460)
    x,y,scale=160,368,20; top=y-12*scale; end=x+9*scale
    d.line(55,y,435,y,FAINT,2); d.line(x,y,x,top,GOLD,5); d.line(x,y,end,y,TEAL,5); d.line(x,top,end,y,BLUE,3); d.path(f'M{x} {y-15} h15 v15',INK,1.5); d.text(x-14,top+120,'g = 12',15,GOLD,'end'); d.text(x+90,y+26,'s = 9',15,TEAL,'middle'); d.text(x+96,top+102,'H = 15',15,BLUE); d.dot(x,y); d.dot(end,y); d.dot(x,top)
    d.panel(465,128,390,'Equinoctial construction',['H² = g² + s² = 225','R s / H = 2062.8 (aksa-jya)','R g / H = 2750.4 (lamba-jya)','Inverse lookup yields latitude arc.']); d.text(465,340,'Shadow direction must also be supplied.',14,MUTED)
    d.save('shadow-latitude','Same length unit throughout; equinoctial noon condition is essential for latitude.')

def rising():
    d=Diagram('Reference and local rising periods','SS 3.43–48 | illustrative northern latitude 1800 kala',500)
    vals=local_rising_periods(1800); base=[1670,1795,1935,1935,1795,1670]*2; names=['Mesa','Vrsabha','Mithuna','Karkata','Simha','Kanya','Tula','Vrscika','Dhanus','Makara','Kumbha','Mina']; scale=0.115; y=380
    d.line(45,y,865,y,INK,1); d.rect(45,100,17,13,'#cad8e8','#cad8e8'); d.text(70,111,'Reference Lanka',13); d.rect(238,100,17,13,TEAL,TEAL); d.text(263,111,'Local duration',13)
    for i,(r,v,n) in enumerate(zip(base,vals,names)):
        x=48+i*68; a=r*scale; b=float(v)*scale
        d.rect(x,y-a,20,a,'#cad8e8','#cad8e8'); d.rect(x+22,y-b,20,b,TEAL,TEAL); d.text(x+21,y-b-7,f'{float(v):.0f}',12,TEAL,'middle'); d.text(x+20,y+20,n,10,INK,'middle')
    d.text(45,438,'Sum of 12 durations = 21600 prana in both profiles.',15,INK,bold=True)
    d.save('local-rising-periods','Bars are from src.astronomy_math.local_rising_periods; native input is kala.')

def contacts():
    d=Diagram('Eclipse contact geometry','SS 4.10–13 | diameters 30 and 50 kala, transverse departure 6 kala',510)
    # Center of obscured body O, center of obscurer at external contact.
    # At midpoint (0,6), at contact (sqrt(40²−6²),6). y positive up.
    x,y,s=245,300,5.2; b=6; h=sqrt(40*40-b*b); cx=x+h*s; cy=y-b*s
    d.circle(x,y,15*s,GOLD,3,'#fff3d8'); d.circle(cx,cy,25*s,TEAL,2,'none'); d.circle(x,y,40*s,FAINT,1,'none','5 5'); d.line(x-100,cy,cx+150,cy,MUTED,1.5,'5 5'); d.line(x,y,x,cy,BLUE,3); d.line(x,cy,cx,cy,TEAL,3); d.line(x,y,cx,cy,INK,2); d.dot(x,y); d.dot(cx,cy); d.text(x-10,y+21,'O',14); d.text(cx+9,cy-8,'C',14); d.text(x-10,cy+17,'b = 6',14,BLUE,'end'); d.text((cx+x)/2,cy-12,'outer root',14,TEAL,'middle'); d.text(30,106,'Obscured disc radius = 15',14,GOLD); d.text(30,127,'Obscurer radius = 25',14,TEAL)
    d.panel(596,310,265,'Contact roots',['Half-sum = 40','Half-difference = 10','Outer: √1564','Inner: √64 = 8'])
    d.save('eclipse-contacts','Fixed supplied geometry. Not a dated eclipse or obscured-area calculation.')

def projection():
    d=Diagram('Three reference circles','SS 6.2–3 | fixed reference, illustrative diameters 30 and 50 at scale 1',480)
    x,y=250,270; scale=3.45
    d.circle(x,y,49*scale,MUTED,2,'none','5 4'); d.circle(x,y,40*scale,GOLD,3); d.circle(x,y,15*scale,TEAL,3); d.line(x-49*scale,y,x+49*scale,y,FAINT,1); d.line(x,y-49*scale,x,y+49*scale,FAINT,1); d.dot(x,y); d.text(x+8,y+18,'O')
    for r,c,yy,label in [(49,MUTED,151,'49 — valana reference'),(40,GOLD,235,'40 — samasa'),(15,TEAL,323,'15 — grahya')]:
        xx=x+r*scale*.70710678; yp=y-r*scale*.70710678 if r!=15 else y+r*scale*.70710678
        d.line(xx,yp,488,yy,c,1.5); d.text(498,yy+5,label,16,c)
    d.text(498,379,'Radii share the same center.',14,MUTED)
    d.save('projection-circles','The source prescribes the three measures; full valana orientation is not implemented.')

def matsya():
    d=Diagram('Matsya construction: a circle through three points','SS 6.14–16 | two perpendicular bisectors locate the center',505)
    x,y,r=280,280,100; pts=[(x,y-r),(x+r,y),(x,y+r)]; radius=85
    d.circle(x,y,r,INK,2); d.path(f'M{x} {y-r} A100 100 0 0 1 {x} {y+r}',GOLD,4)
    for a,b,c in [(pts[0],pts[1],BLUE),(pts[1],pts[2],TEAL)]:
        d.line(*a,*b,c,1.5); d.circle(*a,radius,c,1,'none','5 4'); d.circle(*b,radius,c,1,'none','5 4')
        mx,my=(a[0]+b[0])/2,(a[1]+b[1])/2; dx,dy=b[0]-a[0],b[1]-a[1]; length=sqrt(dx*dx+dy*dy); t=sqrt(radius*radius-(length/2)**2); nx,ny=-dy/length,dx/length
        p=(mx+t*nx,my+t*ny); q=(mx-t*nx,my-t*ny); d.dot(*p,c); d.dot(*q,c); d.line(mx-115*nx,my-115*ny,mx+115*nx,my+115*ny,c,2,'4 3')
    for (xx,yy),label in zip(pts,['P1','P2','P3']): d.dot(xx,yy,GOLD); d.text(xx+9,yy-8,label,14,GOLD)
    d.dot(x,y); d.text(x-12,y+20,'O',15,INK,'end'); d.panel(590,145,270,'Construction',['1. Mark three points.','2. Intersect equal circles.','3. Join their intersections.','4. Meet at center O.','5. Draw through P1–P3.'])
    d.save('matsya-construction','Exact planar example; circles and bisectors represent the derived compass-and-string construction.')

def rings():
    d=Diagram('Sphere and reference rings','SS 13.3–15 | schematic relationships, not a dimensioned reconstruction',505)
    x,y,r=285,275,150; d.circle(x,y,r,FAINT,1.5); d.ellipse(x,y,150,47,TEAL,3); d.ellipse(x,y,150,42,GOLD,3,-24); d.ellipse(x,y,65,150,BLUE,2); d.ellipse(x,y,150,61,MUTED,2,19,'6 4'); d.line(x,y-185,x,y+185,INK,3); d.circle(x,y,31,INK,2,'#e4edf3'); d.dot(x,y); d.text(x+10,116,'Axis / Meru',14,INK); d.text(x+48,y+23,'Earth model',14,INK); d.panel(520,132,340,'Ring key',['Blue: supporting plane (schematic)','Teal: equinoctial reference','Gold: inclined solar-path ring','Dashed: illustrative local horizon','Other displaced rings not dimensioned.'])
    d.save('sphere-rings','Illustrative SVG projection; angles and hardware dimensions are not adopted from this drawing.')

def water():
    d=Diagram('Kapālaka: water-vessel timing','SS 13.23 | a calibrated count of sixty sinkings in one ahoratra',460)
    d.path('M105 162 L125 360 Q300 397 475 360 L495 162',INK,3); d.path('M117 240 Q300 229 483 240 L475 360 Q300 397 125 360 Z',BLUE,1,'#dfeffb'); d.path('M207 196 Q300 174 393 196 L372 255 Q300 296 228 255 Z',GOLD,3,'#fff2d5'); d.circle(300,273,4,INK,1,BG); d.line(300,325,300,280,BLUE,2); d.path('M294 286 L300 278 L306 286',BLUE,2); d.text(300,159,'Copper vessel',16,GOLD,'middle'); d.text(300,344,'Water enters through lower hole',13,BLUE,'middle'); d.panel(535,140,325,'Count calibration',['60 sinkings = 1 ahoratra','1 sinking = 1 nadi','5 sinkings = 5 nadi','No hydraulic dimensions specified.'])
    d.save('water-clock','Schematic only; count relationship is stated, fabrication and physical calibration remain open.')

def planetary():
    d=Diagram('Mean position and correction stages','SS 1.53–54; 2.29, 2.38–39 | implemented and outstanding stages',460)
    items=[('Elapsed days','Explicit origin + cycle counts'),('Mean arc','Multiply, divide, reduce turn'),('Kendra','High point minus body arc'),('Manda magnitude','Periphery × J / 360; inverse'),('Full corrected graha','Sign / sighra / motion: open')]
    for i,(a,b) in enumerate(items):
        yy=102+i*64; d.rect(55,yy,790,48,'#f0f7f6' if i<4 else '#fff6e7',TEAL if i<4 else GOLD); d.text(72,yy+20,a,16,INK,bold=True); d.text(290,yy+29,b,15,MUTED)
        if i<4: d.line(450,yy+49,450,yy+64,MUTED,1.5)
    d.save('planetary-stages','Flow is an explanatory dependency map; no full planetary ephemeris or correction sequence claimed.')

if __name__ == '__main__':
    for fn in [sagitta,interpolation,daycircle,shadow,rising,contacts,projection,matsya,rings,water,planetary]: fn()
    print('Generated 11 source-led SVG diagrams.')
