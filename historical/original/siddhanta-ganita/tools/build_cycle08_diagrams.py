"""Rebuild the cycle 08 explanatory SVGs; no manuscript-image claim."""
from pathlib import Path
from html import escape
ROOT=Path(__file__).resolve().parents[1]
OUT=ROOT/'assets/images'

def save(name,title,sub,body,w=1000,h=520):
    svg=f'''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} {h}" width="{w}" height="{h}">
<title>{escape(title)}</title><rect width="{w}" height="{h}" rx="18" fill="#f7f5ee"/>
<g font-family="DejaVu Sans, Noto Sans Devanagari, sans-serif" fill="#193b43">
<text x="42" y="54" font-size="28" font-weight="bold">{escape(title)}</text>
<text x="42" y="83" font-size="16" fill="#58636b">{escape(sub)}</text>{body}</g></svg>'''
    (OUT/name).write_text(svg,encoding='utf-8')

def text(x,y,s,size=18,anchor='start',color='#193b43'):
    return f'<text x="{x}" y="{y}" font-size="{size}" text-anchor="{anchor}" fill="{color}">{escape(str(s))}</text>'

def line(x1,y1,x2,y2,col='#193b43',width=2):
    return f'<path d="M{x1} {y1}L{x2} {y2}" stroke="{col}" stroke-width="{width}" fill="none"/>'

def poly(points,col='#187a76',fill='#d7e8e2'):
    return f'<polygon points="{points}" stroke="{col}" stroke-width="2" fill="{fill}"/>'

# Original progression: 18 terms 3 to 37. Equal width bars, ordinate scaled.
b=''; x0=57; y0=350
for i in range(18):
    v=3+2*i; x=x0+49*i; h=v*5.7
    b+=f'<rect x="{x}" y="{y0-h}" width="36" height="{h}" fill="#187a76" rx="2"/>'+text(x+18,y0-h-8,v,15,'middle')
    b+=text(x+18,y0+23,i+1,12,'middle')
b+=line(42,y0,958,y0)+text(500,406,'S = 360, first = 3, increment = 2',22,'middle')+text(500,450,'Q = 2×2×360 + (1−3)² = 1444; root = 38',23,'middle')+text(500,488,'Count = (38−3+1)/2 = 18',23,'middle','#187a76')
save('progression-count-18.svg','Recovering the number of terms','Līlāvatī 128–129 • original example; bars show the independently reconstructed terms',b)

# Class membership, not all patterns enumerated visually.
b=''; colors=['#187a76','#b98130','#486f9d']; names=['Sama: A A A A','Ardhasama: A B A B, A ≠ B','Vishama: all remaining quadruples']; formulas=['m','m² − m','m⁴ − m²']; nums=['256','65,280','4,294,901,760']
for i,(name,formula,num) in enumerate(zip(names,formulas,nums)):
    y=124+i*105
    b+=f'<rect x="42" y="{y}" width="916" height="85" rx="10" fill="white" stroke="{colors[i]}" stroke-width="2"/>'
    b+=text(65,y+34,name,21)+text(65,y+65,'Count = '+formula,19)+text(933,y+49,num,31,'end',colors[i])
b+=text(500,469,'m = 2⁸ = 256; total = m⁴ = 4,294,967,296',23,'middle')
save('metre-classes.svg','Three classes of four-pāda arrangements','Līlāvatī 133–134 • formal two-choice-per-position model; not a catalogue of accepted metres',b)

# Three actual formula input areas, same scale on plan view; depth separate.
b=''; k=12
for cx,cy,w,l,title,area in [(155,250,10,12,'Mouth',120),(425,250,5,6,'Bottom',30),(740,250,15,18,'Summed dimensions',270)]:
    b+=f'<rect x="{cx-l*k/2}" y="{cy-w*k/2}" width="{l*k}" height="{w*k}" fill="#d7e8e2" stroke="#187a76" stroke-width="2"/>'
    b+=text(cx,119,title,20,'middle')+text(cx,cy-5,f'{w} × {l}',21,'middle')+text(cx,cy+24,f'Area {area}',17,'middle')
b+=text(500,397,'Equalized area = (120 + 30 + 270)/6 = 70',22,'middle')+text(500,444,'Depth 7 × equalized area 70 = 490 cubic hasta',23,'middle','#187a76')+text(500,484,'The third rectangle is built from sums of dimensions, not sums of areas.',16,'middle')
save('excavation-sections.svg','Three areas for a tapered excavation','Līlāvatī 217–218 • exact plan rectangles at the same drawing scale',b)

# Brick volume conversion: schematic axonometric box and 24 stacked lines.
b=poly('90,178 330,178 410,135 170,135')+poly('90,178 330,178 330,218 90,218','#187a76','#a3d1c6')+poly('330,178 410,135 410,175 330,218','#187a76','#d7e8e2')
b+=text(250,253,'18 × 12 × 3 angula',22,'middle')+text(250,289,'3/4 × 1/2 × 1/8 hasta',22,'middle')+text(250,325,'Brick volume = 3/64',22,'middle','#187a76')
b+=f'<rect x="590" y="133" width="280" height="216" fill="#e2e9e7" stroke="#187a76" stroke-width="2"/>'
for i in range(1,24): b+=line(590,133+i*9,870,133+i*9,'#9baea9',1)
b+=text(730,119,'24 courses',21,'middle')+text(730,380,'Height = 3 hasta',20,'middle')+text(500,433,'Structure volume = 8×5×3 = 120 cubic hasta',22,'middle')+text(500,478,'Brick count = 120 ÷ (3/64) = 2560',23,'middle','#187a76')
save('brick-courses.svg','Volume and course calculation','Līlāvatī 220–222 • schematic volume model, not a brick-laying plan',b)
