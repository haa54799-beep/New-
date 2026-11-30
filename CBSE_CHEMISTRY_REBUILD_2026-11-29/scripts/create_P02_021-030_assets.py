#!/usr/bin/env python3
"""Hand-positioned source-faithful diagrams for the P02 Q21–30 batch.

Rendering is NOT verification. The agent must inspect every generated preview
against source pages 35/39/41 before accepting the corresponding record.
"""
from pathlib import Path
import re,html
import pymupdf as fitz
D=Path(__file__).resolve().parents[1]
pdf=fitz.open(D.parent/'25_Chemistry (1).pdf')
SUB=str.maketrans('₀₁₂₃₄₅₆₇₈₉','0123456789')
parts=[]
def begin(w,h,title):
    global parts
    parts=[f'<svg xmlns="http://www.w3.org/2000/svg" width="{w}" height="{h}" viewBox="0 0 {w} {h}"><title>{html.escape(title)}</title><rect width="{w}" height="{h}" fill="white"/>']
def line(d):parts.append(f'<path d="{d}" fill="none" stroke="black" stroke-width="1.4"/>')
def text(x,y,s,size=24):
    spans=[]
    for t in re.split(r'([₀₁₂₃₄₅₆₇₈₉]+)',s):
        if not t:continue
        sub=t[0] in '₀₁₂₃₄₅₆₇₈₉'
        spans.append(f'<tspan y="{y+6 if sub else y}" font-size="{int(size*.7) if sub else size}">{html.escape(t.translate(SUB) if sub else t)}</tspan>')
    parts.append(f'<text x="{x}" y="{y}" fill="black" font-family="Times New Roman, Liberation Serif, serif">'+''.join(spans)+'</text>')
def arrow(x,y,end):line(f'M{x} {y} H{end} M{end-7} {y-4} L{end} {y} L{end-7} {y+4}')
def finish(stem,page,clip):
    parts.append('</svg>');p=D/'assets'/(stem+'.svg');p.write_text(''.join(parts))
    svg=fitz.open(stream=p.read_bytes(),filetype='svg');converted=fitz.open('pdf',svg.convert_to_pdf())
    converted[0].get_pixmap(matrix=fitz.Matrix(1.2,1.2)).save(D/'assets'/(stem+'_render.png'))
    pdf[page-1].get_pixmap(matrix=fitz.Matrix(3,3),clip=fitz.Rect(*clip)).save(D/'assets/fallbacks'/(stem+'_source.png'))

# Source 35, Q21(a): tertiary skeletal chloride and secondary skeletal chloride.
begin(700,180,'P02 Q21(a): source pair of skeletal halogen compounds')
line('M150 75 V39 M150 75 V132 M150 75 L90 115 M150 75 L210 115')
text(140,30,'Cl');text(300,88,'and')
line('M430 85 L475 130 L520 85 L565 130 L610 85 M520 85 V45')
text(510,35,'Cl')
finish('P02-Q021_halogen_pair',35,[202,590,366,647])

# Source 39, Q27(B): reagents above/below arrows, no products inferred.
begin(1120,230,'P02 Q27(B): two source reaction sequences')
text(12,72,'(a)');text(64,72,'CH₃COOH');arrow(205,64,340);text(225,42,'SOCl₂');text(352,72,'A')
arrow(400,64,700);text(425,42,'H₂, Pd-BaSO₄');text(716,72,'B')
arrow(758,64,1035);text(800,42,'H₂N–NH₂');text(1054,72,'C')
text(12,170,'(b)');text(64,170,'CH₃CN');arrow(180,162,420)
text(195,138,'1.(DIBAL–H)');text(244,201,'2. H₂O');text(435,170,'A')
arrow(480,162,735);text(510,140,'Dil. NaOH');text(750,170,'B')
arrow(800,162,1005);text(883,140,'Δ');text(1025,170,'C')
finish('P02-Q027_sequences',39,[116,283,485,359])

# Source 41, Q30(a): retain even the third non-amine structure exactly.
begin(630,220,'P02 Q30(a): three source aromatic structures, in original order')
for cx in [100,300,500]:
    line(f'M{cx} 65 L{cx+35} 85 L{cx+35} 125 L{cx} 145 L{cx-35} 125 L{cx-35} 85 Z')
    line(f'M{cx-28} 88 L{cx-2} 73 M{cx+28} 89 V121 M{cx-28} 122 L{cx-2} 137')
    line(f'M{cx} 65 V42')
    if cx!=100:line(f'M{cx} 145 V169')
text(88,30,'NH₂');text(288,30,'NH₂');text(488,30,'NO₂')
text(288,197,'NO₂');text(488,197,'CH₃');text(151,132,',');text(351,132,',')
finish('P02-Q030_aromatic_group',41,[205,596,363,689])
print('Generated 3 SVGs, 3 previews, and 3 original-source fallback crops; visual review still required.')
