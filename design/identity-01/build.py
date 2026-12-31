"""Run with Python 3 to rebuild board and individual SVGs from the sketches."""
from pathlib import Path
from xml.etree import ElementTree as ET
root=Path(__file__).parent
(root/'marks').mkdir(exist_ok=True)
ink,blue,ice,white,sea='#0B2039','#004FF0','#E8F0F6','#FFFFFF','#62F5D6'
# Local coordinates: 180 units from tip to tip. Repeated strokes are vertical offsets.
sharp='M0 0 L45 -19 90 0 135 -19 180 0'
soft='M0 0 L37 -16 Q45 -20 53 -16 L82 -3 Q90 1 98 -3 L127 -16 Q135 -20 143 -16 L180 0'
wave='M0 0 Q45 -36 90 0 Q135 -36 180 0'
variants=[('Пролёт',sharp,7,13),('Бухта',soft,7,13),('Чайка',wave,7,13),('Пилоны','M0 0 L45 -19 Q90 13 135 -19 L180 0',6,12),('Прибой','M0 0 C35 -25 55 -25 90 0 S145 25 180 0',7,13),('Сопки',soft,10,15),('Курс','M0 -26 L90 24 180 -26',10,24),('Парус','M0 -8 L108 27 Q126 33 136 18 L180 -48',10,25)]
def mark(i,x,y,w,c):
    name,d,t,g=variants[i]
    body=''.join(f'<path d="{d}" transform="translate(0 {j*g})"/>' for j in [-1,0,1])
    if i==3: body+='<path d="M45 -39V18 M135 -39V18" stroke-width="4"/>'
    return f'<g transform="translate({x} {y}) scale({w/190}) translate(-90 {8 if i<4 or i==5 else 0})" fill="none" stroke="{c}" stroke-width="{t}" stroke-linejoin="round">{body}</g>'
def save(file,w,h,title,body):
    svg=f'''<?xml version="1.0" encoding="UTF-8"?>
<svg xmlns="http://www.w3.org/2000/svg" width="{w}" height="{h}" viewBox="0 0 {w} {h}"><title>{title}</title><desc>Владивосток.Транспорт — поисковый эскиз по рисункам Арсения</desc>{body}</svg>'''
    ET.fromstring(svg)
    (root/file).write_text(svg,encoding='utf8')
def text(x,y,label,size,c=ink,bold=0,center=False):
    return f'<text x="{x}" y="{y}" font-family="Liberation Sans, Arial, sans-serif" font-size="{size}" font-weight="{700 if bold else 400}" text-anchor="{"middle" if center else "start"}" fill="{c}">{label}</text>'
def rect(x,y,w,h,c,r=0): return f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="{r}" fill="{c}"/>'
def mode(label,c):
    return f'<path d="M6 8 L138 38 Q150 41 157 33 L194 2 M6 88 L145 119 L194 80" fill="none" stroke="{c}" stroke-width="7"/>'+text(105,83,label,37,c,1,True)
board=rect(0,0,1600,1780,ice)+rect(0,0,1600,380,blue)+mark(1,386,195,610,white)
board+=text(810,92,'TRAIN PROJECT    /    01                                      VL   •   43°07′ N',23,sea,1)+text(805,198,'Владивосток.',90,white,1)+text(805,282,'Транспорт',90,white,1)+text(810,339,'Поиск знака    /    По эскизам августа 2026',27,white)
for i,(name,d,t,g) in enumerate(variants):
    x=40+i%4*382;y=420+i//4*274
    board+=rect(x,y,374,266,white)+text(x+23,y+39,f'0{i+1}   /   '+name,23,blue,1)+mark(i,x+187,y+135,250 if i<6 else 184,ink)+text(x+23,y+243,f'Штрих {t}    ·    Шаг {g}',20)
    for key,c in [('mono','#000000'),('blue',blue)]:save(f'marks/0{i+1}-{key}.svg',240,160,name,mark(i,120,80,224,c))
board+=rect(40,978,750,223,ink)+text(65,1020,'02    /    Проверка в пикселях',24,white,1)
for x,w in zip([110,225,360,526,695],[16,24,32,64,128]):board+=mark(1,x,1100,w,white)+text(x,1170,str(w),20,sea,0,True)
board+=rect(798,978,762,223,white)+text(824,1020,'08    /    Вид транспорта',24,blue,1)
for x,label in [(914,'BUS'),(1240,'TRAIN')]:
    board+=f'<g transform="translate({x} 1046)">{mode(label,blue)}</g>'
    save('marks/'+label+'.svg',200,126,label,mode(label,blue))
board+=rect(40,1234,1520,474,ink)+text(68,1286,'02    /    На улице',27,sea,1)
# Stop flag and a side elevation, illustrative only.
board+=rect(240,1490,24,218,'#97B4CF')+rect(85,1348,342,196,white,8)+rect(86,1350,340,78,blue)+mark(1,144,1389,84,white)+text(207,1401,'Луговая',34,white,1)+text(111,1506,'31   54   77',52,ink,1)
board+=rect(499,1370,994,234,white,28)+rect(499,1496,994,108,blue,10)+rect(513,1384,966,102,ink,14)
for x in [524,688,852,1016,1180]:board+=rect(x,1394,154,82,'#36516E',6)
board+=text(1362,1453,'31',54,sea,1)+mark(1,985,1549,196,white)
for x in [695,1307]:board+=f'<circle cx="{x}" cy="1600" r="58" fill="{ink}" stroke="#375574" stroke-width="6"/><circle cx="{x}" cy="1600" r="26" fill="#BAD1E5"/>'
board+=text(40,1754,'Владивосток.Транспорт    /    Неофициальная концепция. Маршруты условные.',22)+text(1386,1754,'VL   /   01—08',22,blue,1)
save('board.svg',1600,1780,'Владивосток.Транспорт / 01',board)
