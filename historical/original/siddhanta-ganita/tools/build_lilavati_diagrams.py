"""Reproducible, schematic SVGs based on the documented native examples.
No historical manuscript image or later commentary is represented.
Run from repository root: python tools/build_lilavati_diagrams.py.
"""
from pathlib import Path
from xml.sax.saxutils import escape
OUT=Path(__file__).resolve().parents[1]/'assets/images'
def text(x,y,s,size=19,anchor='middle'):
    return f'<text x="{x}" y="{y}" text-anchor="{anchor}" font-size="{size}" fill="#172d3d">{escape(str(s))}</text>'
def line(x,y,X,Y,color='#147e82',width=3,dash=''):
    return f'<path d="M{x} {y} L{X} {Y}" stroke="{color}" stroke-width="{width}" fill="none" {dash}/>'
def poly(points,fill='#d7ede8',stroke='#147e82'):
    return f'<polygon points="{points}" fill="{fill}" stroke="{stroke}" stroke-width="3"/>'
def save(name,title,sub,body,footer):
    (OUT/name).write_text(f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 840 420" font-family="sans-serif"><rect width="840" height="420" rx="14" fill="#faf9f4"/><path d="M30 92H810" stroke="#c1b7a2"/>{text(420,39,title,28)}{text(420,69,sub,17)}{body}{text(420,399,footer,17)}</svg>',encoding='utf-8')
save('lilavati-reverse.svg','Reverse operations','Līlāvatī • vyasta 23–24 • constructed example',''.join(f'<rect x="{x-60}" y="165" width="120" height="60" rx="8" fill="#d7ede8" stroke="#147e82"/>{text(x,203,v,26)}' for x,v in zip([105,315,525,735],[5,15,17,289]))+''.join(line(x+60,195,x+150,195) + text(x+105,151,s,16) for x,s in zip([105,315,525],['× 3','+ 2','square']))+text(420,290,'Reverse: 289 → 17 → 15 → 5',26),'Magnitude branch: exact square root; no ambiguous signed solution chosen.')
# correct exact scale: base 14*20=280; height 12*20=240; foot 5*20=100
save('lilavati-triangle.svg','Triangle measurement','Līlāvatī • kṣetra 16–17 • original 13, 14, 15 example',poly('180,340 460,340 280,100')+line(280,100,280,340,'#bc781b',3,'stroke-dasharray="6 4"')+text(210,205,'13',22)+text(395,205,'15',22)+text(293,228,'12',20,'start')+text(230,362,'5')+text(370,362,'9')+text(625,215,'Area = 84',23),'Base = 14; the two segments are 5 and 9.')
save('lilavati-quadrilateral.svg','Four sides do not fix area','Līlāvatī • kṣetra 18–19 • constructed counterexample',poly('100,130 300,130 300,330 100,330')+poly('470,210 670,210 830,330 630,330')+line(670,210,670,330,'#bc781b',3,'stroke-dasharray="6 4"')+text(200,235,'25',30)+text(635,276,'15',30)+text(200,354,'Square • each side 5')+text(650,354,'Rhombus • each side 5')+text(683,280,'3',17,'start'),'Identical side lengths, different heights and diagonals.')
# Two circumscribed arcs at equal normalized units, geometric schematic.
save('lilavati-chord.svg','Direct approximate chord','Līlāvatī • kṣetra arc rule 47 (UoH 210)', '<circle cx="245" cy="240" r="125" stroke="#147e82" stroke-width="2" fill="none"/><path d="M120 240 A125 125 0 0 1 245 115" stroke="#bc781b" stroke-width="5" fill="none"/>'+line(120,240,245,115,'#147e82',5)+line(120,240,370,240,'#73828c',2,'stroke-dasharray="5 5"')+text(171,143,'a',24)+text(184,196,'chord',17)+text(245,265,'D',19)+text(590,155,'P = a(C − a)',24)+text(590,209,'4DP',26)+line(470,225,710,225,'#172d3d',1.5)+text(590,260,'5C²/4 − P',26)+text(590,310,'Full chord • approximate',19),'Arc and circumference use the same scale; never overwrite canonical jya values.')
save('lilavati-excavation.svg','Excavation volume','Līlāvatī • khāta 50–51 • original example',poly('180,125 500,125 580,185 260,185','#d7ede8')+poly('260,185 580,185 460,345 300,345','#e7dcbd','#bc781b')+poly('180,125 260,185 300,345 260,315','#e8e7de','#bc781b')+line(260,315,420,315,'#73828c',2,'stroke-dasharray="5 4"')+line(420,315,460,345,'#73828c',2,'stroke-dasharray="5 4"')+text(340,118,'Top: 10 × 12')+text(380,367,'Bottom: 5 × 6')+text(660,185,'Depth: 7')+text(665,230,'Volume: 490',24),'Schematic linear changes in corresponding lengths and widths; not to scale.')
save('lilavati-lamp.svg','Lamp and shadow','Līlāvatī • chāyā before 59 and 59 • constructed example',line(75,340,765,340,'#73828c',2)+line(125,340,125,130,'#bc781b',5)+line(425,340,425,280,'#147e82',5)+line(125,130,545,340,'#bc781b',2)+line(425,340,545,340,'#147e82',6)+text(110,224,'H=7/2',20,'end')+text(438,310,'h=1',18,'start')+text(275,364,'d=3')+text(485,364,'s=6/5')+text(650,200,'s = hd/(H−h)',22),'Level ground; lamp higher than the gnomon. Horizontal and vertical scales differ.')
