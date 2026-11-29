"""Reproducible vector diagrams: editorial arithmetic illustrations, not facsimiles."""
from pathlib import Path
from xml.sax.saxutils import escape
from itertools import permutations
import sys
sys.path.insert(0,str(Path(__file__).resolve().parents[1]))
from src.chakravala import chakravala
from src.prosody import prastara, lagakriya
OUT=Path(__file__).resolve().parents[1]/'assets/images'
INK='#172b3a'; TEAL='#087f83'; GOLD='#a76c16'; PALE='#e7f4f1'; BLUE='#305b86'
def text(x,y,s,size=19,fill=INK,anchor='start',bold=False):
    return f'<text x="{x}" y="{y}" font-size="{size}" fill="{fill}" text-anchor="{anchor}" font-weight="{"700" if bold else "400"}">{escape(str(s))}</text>'
def rect(x,y,w,h,fill=PALE,stroke=TEAL):
    return f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="7" fill="{fill}" stroke="{stroke}"/>'
def line(x,y,u,v,stroke=INK): return f'<path d="M{x} {y} L{u} {v}" stroke="{stroke}" stroke-width="2" fill="none"/>'
def write(name,title,sub,parts,h=460):
    header=text(28,40,title,27,bold=True)+text(28,69,sub,16,BLUE)
    (OUT/(name+'.svg')).write_text(f'<svg xmlns="http://www.w3.org/2000/svg" width="920" height="{h}" viewBox="0 0 920 {h}"><rect width="920" height="{h}" fill="#ffffff"/><g font-family="DejaVu Sans, sans-serif">{header}{"".join(parts)}</g></svg>',encoding='utf-8')
def table(headers,rows,widths=None,y=105):
    widths=widths or [860/len(headers)]*len(headers); parts=[]
    for i,row in enumerate([headers]+list(rows)):
        x=30
        for w,s in zip(widths,row):
            parts.extend([rect(x,y,w-4,36,'#edf4f7' if i==0 else '#ffffff','#c8d9de'),text(x+w/2-2,y+24,s,18,INK,'middle',i==0)])
            x+=w
        y+=40
    return parts
write('kuttaka-ladder','Kuttaka | quotient ladder','Lilavati 63–67 · worked native arithmetic',table(['Operation','Result'],[('Mutual division','221,195 → 195,26 → 26,13'),('Reduce by 13','17x + 5 = 15y'),('Quotients','1, 7'),('Start at bottom','(5, 0)'),('Rebuild, quotient 7','(35, 5)'),('Rebuild, quotient 1','(40, 35)'),('Normalize','x=5, y=6')]),450)
r=chakravala(61)
write('chakravala-61','Chakravala | prakriti 61','Bijaganita 70–75 · invariant x² − 61y² = k',table(['State','x','y','k','Next m'],[(i+1,s.x,s.y,s.k,r.multipliers[i] if i<len(r.multipliers) else 'bhavana') for i,s in enumerate(r.states)])+[text(30,458,'Composition: x = 1766319049; y = 226153980; k = 1',20,TEAL,bold=True)],490)
p=[rect(45,110,300,300,'#fff6df',GOLD),rect(45,110,100,100,'#e4f2f0',TEAL),rect(145,210,200,200,'#e4f2f0',TEAL),line(145,110,145,410),line(45,210,345,210),text(95,165,'2',24,TEAL,'middle'),text(245,320,'8',24,TEAL,'middle'),text(245,165,'4',24,GOLD,'middle'),text(95,320,'4',24,GOLD,'middle'),text(405,140,'Side lengths: √2 and √8',22,bold=True),text(405,190,'Cross rectangles: √(2 × 8) = 4',19),text(405,240,'Total square = 2 + 8 + 4 + 4 = 18',19),text(405,290,'√2 + √8 = √18',24,TEAL,bold=True),text(405,345,'Area ratios are exact; side lengths drawn to scale.',15)]
write('karani-construction','Karani | two root quantities','Bijaganita 34 · exact square construction',p,440)
rows=[''.join(map(str,z)) for z in sorted(set(permutations((3,9,8))))]
p=[]
for i,s in enumerate(rows):
    x=50+i%3*280; y=120+i//3*100;p.extend([rect(x,y,250,76),text(x+125,y+48,s,32,TEAL,'middle',True)])
p.extend([text(50,365,'6 distinct arrangements; sum = 4440',25,TEAL,bold=True),text(50,405,'Each digit occupies each place twice.',19)])
write('ankapasha','Ankapasha | arrangements of 3, 9, 8','Lilavati 76–79 · fixed nonzero digits',p,440)
p=table(['Row','First','Second','Third','L count'],[(i+1,*s,s.count('L')) for i,s in enumerate(prastara(3))]);p.append(text(30,498,'G = guru, L = laghu; first place changes fastest; row numbering begins at 1.',17))
write('prosody-prastara','Prastara | three places','Vrittaratnakara 6 · row construction, rank and recovery',p,525)
p=[]
for i,v in enumerate([2,6,18,54,162,486,1458]):
    x=33+i*125;p.extend([rect(x,160,110,75),text(x+55,203,v,23,TEAL,'middle',True)])
    if i<6:p.append(text(x+116,148,'×3',14,GOLD,'middle'))
p.extend([text(33,300,'First term = 2; multiplier = 3; terms = 7',20),text(33,350,'Total = 2(3⁷ − 1)/(3 − 1) = 2186',25,TEAL,bold=True)])
write('geometric-progression','Gunottara | geometric progression','Lilavati 55 · repeated multiplication and sum',p,390)
p=['<circle cx="230" cy="245" r="125" stroke="#087f83" fill="#e7f4f1" stroke-width="2"/>',line(105,245,355,245),line(230,120,230,370),line(155,145,305,145,GOLD),line(230,120,230,145,GOLD),text(230,138,'6',18,GOLD,'middle'),text(240,117,'s = 1',16,GOLD),text(230,270,'d = 10',22,TEAL,'middle'),text(430,130,'Full chord = 2√[s(d−s)]',24,bold=True),text(430,183,'For d=10, s=1: chord = 6',20),text(430,238,'Circumference = d × selected ratio',19),text(430,278,'Plane area = circumference × d / 4',19),text(430,318,'Globe surface = 4 × plane area',19),text(430,358,'Globe volume = surface × d / 6',19)]
write('globe-measures','Circle and globe measures','Lilavati 39–43 · chord drawn to scale, separate native ratios',p,410)
p=[]
for i in range(7):
    vals=lagakriya(i)
    for j,v in enumerate(vals):
        x=460+(j-i/2)*110-48;y=100+i*47;p.extend([rect(x,y,96,39),text(x+48,y+26,v,20,TEAL,'middle',True)])
p.append(text(30,456,'Row six: 1, 6, 15, 20, 15, 6, 1. Adjacent accumulation is a derived layout.',16))
write('choice-count','Counts by number of selected places','Cross-check by prosodic enumeration; not a historical facsimile',p,485)
