#!/usr/bin/env python3
"""Hand-positioned source-faithful diagrams for the P03 Q21–30 batch.

Rendering is NOT verification. The agent must inspect every generated preview
against source page61 before accepting the corresponding record.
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

begin(1170,390,'P03 Q22(b): three source reaction sequences')
text(12,73,'(i)');text(85,73,'CH₃CH = CH₂');arrow(280,65,520);text(369,40,'HBr');text(337,99,'Peroxide');text(537,73,'‘A’')
arrow(595,65,850);text(646,40,'aq. KOH');text(870,73,'‘B’')
text(12,205,'(ii)');text(85,205,'CH₃CH₂CHCH₃');line('M175 219 V245');text(166,272,'Cl')
arrow(305,197,565);text(350,174,'alc. KOH');text(427,231,'Δ');text(585,205,'‘A’');arrow(645,197,845);text(705,174,'HBr');text(867,205,'‘B’')
text(12,340,'(iii)');text(85,340,'‘A’');arrow(147,332,265);text(182,310,'Mg');text(286,340,'CH₃CH₂MgCl');arrow(475,332,635);text(520,308,'H₂O');text(527,365,'H⁺');text(656,340,'‘B’');text(628,381,'(Main product)')
finish('P03-Q022_sequences',61,[94,257,416,383])
print('Q22(b) three sequences generated; visual review required.')
