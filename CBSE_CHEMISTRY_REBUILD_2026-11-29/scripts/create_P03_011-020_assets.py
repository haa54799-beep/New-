#!/usr/bin/env python3
"""Hand-positioned source-faithful diagrams for the P03 Q11–20 batch.

Rendering is NOT verification. The agent must inspect every generated preview
against source page59 before accepting the corresponding record.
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

begin(1100,340,'P03 Q20: two source reaction prompts')
text(12,116,'(a)')
line('M95 100 L135 77 L175 100 V146 L135 169 L95 146 Z M132 77 V53 M139 77 V53 M175 100 L200 86')
# Position each functional-group atom explicitly: C=O must not migrate under O.
text(129,49,'O');text(203,89,'CH₂CH₂');line('M305 82 H328');text(337,89,'C')
line('M342 94 V118 M349 94 V118 M363 82 H389 M422 82 H447')
text(337,142,'O');text(399,89,'O');text(457,89,'CH₃')
arrow(550,82,720);text(570,57,'NaBH₄')
text(12,260,'(b)');text(95,260,'6CH₃');line('M169 252 H191 M221 252 H245')
text(199,260,'C');text(253,260,'OH');text(300,260,'+ 2Al')
text(198,207,'CH₃');text(196,315,'CH₃')
line('M206 239 V214 M206 270 V293');arrow(400,252,520)
finish('P03-Q020_reactions',59,[59,470,343,606])
# Exact data retained separately as editable JSON; this is only a source fallback.
pdf[58].get_pixmap(matrix=fitz.Matrix(4,4),clip=fitz.Rect(135,104,297,212)).save(D/'assets/fallbacks/P03-Q017_data_table_source.png')
print('Q20 reaction SVG and Q17 table fallback saved; direct comparison required.')
