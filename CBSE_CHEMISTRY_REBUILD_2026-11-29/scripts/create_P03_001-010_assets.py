#!/usr/bin/env python3
"""Hand-positioned source-faithful diagrams for the P03 Q1–10 batch.

Rendering is NOT verification. The agent must inspect every generated preview
against source pages 53/55 before accepting the corresponding record.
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

begin(440,290,'P03 Q4: original numbered Haworth carbohydrate projection')
# Separate paths around the O glyph: explicitly return C4 to C5, not O.
line('M130 70 H227 M247 79 L295 135 L237 200 H130 L72 135 L130 70')
text(230,78,'O')
line('M130 70 V37 M130 70 V103 M295 135 V105 M295 135 V168 M237 200 V168 M237 200 V232 M130 200 V168 M130 200 V232 M72 135 V105 M72 135 V168')
text(121,30,'CH₂OH');text(121,125,'H');text(287,99,'OH');text(287,189,'H')
text(228,160,'H');text(228,255,'OH');text(120,160,'OH');text(120,255,'H')
text(62,99,'H');text(44,189,'HO')
for x,y,n in [(273,141,'1'),(219,194,'2'),(134,194,'3'),(81,141,'4'),(133,92,'5')]:text(x,y,n,22)
finish('P03-Q004_haworth',53,[94,182,247,313])

# One panel retains sequence and all four labelled structural choices in place.
begin(1000,530,'P03 Q8: reaction sequence with all four original structural answer choices')
def benz(cx,cy):
 line(f'M{cx} {cy-42} L{cx+36} {cy-21} V{cy+21} L{cx} {cy+42} L{cx-36} {cy+21} V{cy-21} Z')
 line(f'M{cx+1} {cy-33} L{cx+28} {cy-17} M{cx-28} {cy-15} V{cy+17} M{cx+1} {cy+33} L{cx+28} {cy+17}')
benz(100,80);line('M136 59 L159 44');text(163,48,'NH₂');text(55,151,'(Aniline)')
arrow(230,80,425);text(253,58,'NaNO₂');text(275,106,'HCl');text(247,135,'0 – 5°C')
text(442,88,'X');arrow(480,80,680);text(507,58,'C₂H₅OH');text(698,88,'Y')
text(40,275,'(A)');benz(155,265);line('M191 244 L214 230');text(218,234,'OH')
text(570,275,'(B)');benz(685,265)
text(40,440,'(C)');benz(155,430);line('M191 409 L214 395');text(218,399,'NO₂')
text(570,440,'(D)');benz(685,430);line('M721 409 L744 395');text(748,399,'N₂⁺Cl⁻')
finish('P03-Q008_sequence_choices',55,[57,183,407,365])
print('P03 Q4/Q8 assets generated; source-vs-preview visual review required.')
