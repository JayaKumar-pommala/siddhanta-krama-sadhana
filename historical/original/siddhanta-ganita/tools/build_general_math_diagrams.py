"""Generate three exact-coordinate, self-contained SVG teaching diagrams."""
from pathlib import Path
from html import escape
OUT=Path(__file__).resolve().parents[1]/'assets/images'
def text(x,y,t,size=19,weight='normal',color='#203344',align='start'):
    return f'<text x="{x}" y="{y}" font-family="DejaVu Sans, sans-serif" font-size="{size}" font-weight="{weight}" fill="{color}" text-anchor="{align}">{escape(str(t))}</text>'
def rect(x,y,w,h,fill='#f4f6f5',stroke='#8d9ba4'):
    return f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="5" fill="{fill}" stroke="{stroke}"/>'
def write(name,title,subtitle,body):
    OUT.joinpath(name+'.svg').write_text('<svg xmlns="http://www.w3.org/2000/svg" width="900" height="430" viewBox="0 0 900 430"><rect width="900" height="430" fill="#fffdf8"/>'+text(36,48,title,28,'bold')+text(36,81,subtitle,17)+body+'</svg>',encoding='utf8')
body=''
for i,(group,base,avail,digit,cost,rem) in enumerate([(1,0,1,1,1,0),(56,10,56,2,44,12),(25,120,1225,5,1225,0)]):
    x=36+i*280; body+=rect(x,112,260,245)+text(x+18,146,f'Step {i+1}: group {group:02}',21,'bold','#126b68')
    for j,line in enumerate([f'Base root b = {base}',f'Available = {avail}',f'New digit d = {digit}',f'2bd + d² = {cost}',f'Remainder = {rem}']): body+=text(x+18,180+j*32,line,18)
body+=text(450,395,'Digits 1, 2, 5 → root 125; 125² = 15,625',21,'bold',align='middle')
write('root-extraction','Place-by-place square-root extraction','AB 2.4 · derived execution trace · decimal groups: 1 | 56 | 25',body)
body='<path d="M105 335 H385 V125 Z" stroke="#243b4b" stroke-width="3" fill="#dcebe7"/>'
# triangle legs 280 and 210 => 350 exact scaled 3,4,5
body+='<path d="M369 335 V319 H385" fill="none" stroke="#243b4b" stroke-width="2"/>'+text(245,364,'4',22,'bold',align='middle')+text(404,235,'3',22,'bold')+text(226,205,'5',22,'bold','#a66c15')
body+=rect(482,120,382,230)+text(505,157,'Side-cord areas',22,'bold')+text(505,200,'4² + 3² = 16 + 9',23)+text(505,243,'Diagonal-cord area = 25',21,'bold','#126b68')+text(505,290,'For doubling: 577/408',19)+text(505,320,'577² − 2 × 408² = 1',19)
write('rope-geometry','Rope geometry and area relations','Baudhayana 0.12, 1.12 · Apastamba 1.6 · illustrative construction',body)
body=''
for i,n in enumerate([3,7,11,15,19]):
    x=90+i*145; h=n*9; body+=rect(x,330-h,95,h,'#cce5df','#126b68')+text(x+47,318-h,n,21,'bold',align='middle')
body+='<path d="M65 231 H810" stroke="#b67c26" stroke-width="2" stroke-dasharray="6 4"/>'+text(810,218,'Mean = 11',18,'bold','#99651c',align='end')+text(450,395,'Five terms × mean 11 = 55; first + last = 22',21,'bold',align='middle')
write('progression','Accumulation of equally increasing terms','AB 2.19 · first 3, increment 4, count 5',body)
