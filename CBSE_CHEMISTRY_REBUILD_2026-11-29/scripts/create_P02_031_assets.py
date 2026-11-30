#!/usr/bin/env python3
"""Hand-positioned source-faithful diagrams for the P02 Q31 batch.

Rendering is NOT verification. The agent must inspect every generated preview
against source pages 43/45 before accepting the corresponding record.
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

# p43: the first two synthesis prompts.
begin(900,290,'P02 Q31(B), synthesis prompts (a) and (b)')
text(15,90,'(a)')
line('M85 105 V60 L125 32 L165 60 V105 Z M165 60 L191 43 M168 64 L195 47')
text(192,42,'O');text(214,86,'+ HO — NH₂');arrow(395,78,505);text(430,56,'H⁺')
# Source (b) has a plain condition line with no visible arrowhead; do not repair it.
text(15,220,'(b)');text(85,220,'?');line('M120 214 H375');text(155,188,'(i) O₃');text(146,249,'(ii) Zn – H₂O');text(397,220,'2')
line('M466 186 H501 L521 217 L501 248 H466 L446 217 Z M529 213 H548 M529 220 H548')
text(557,227,'O')
finish('P02-Q031_syntheses_ab',43,[116,574,329,686])

# p45: source continuation (c)–(e), keep blank product positions.
begin(900,510,'P02 Q31(B), synthesis prompts (c), (d) and (e)')
text(15,95,'(c)')
line('M90 70 L130 47 L170 70 V116 L130 139 L90 116 Z M170 70 L210 47 M170 116 L210 139 M208 47 V20 M213 47 V20 M210 47 L245 67 M210 139 L244 119 M207 135 L241 115 M210 139 V165')
text(203,18,'O');text(249,78,'OH');text(246,120,'O');text(200,189,'OH')
arrow(335,95,510);text(368,73,'SOCl₂');text(410,127,'Δ')
text(15,285,'(d)')
line('M90 254 L130 231 L170 254 V300 L130 323 L90 300 Z M170 254 L191 242 M170 300 L191 312')
text(197,247,'CHO');text(197,325,'COOH');arrow(330,280,540);text(359,258,'NaCN/HCl')
text(15,437,'(e)')
for cx in [130,430]:
 line(f'M{cx} 388 L{cx+35} 408 L{cx+35} 448 L{cx} 468 L{cx-35} 448 L{cx-35} 408 Z')
 line(f'M{cx+1} 397 L{cx+28} 412 M{cx-27} 413 V444 M{cx+1} 460 L{cx+28} 444')
arrow(180,428,360)
line('M465 408 L489 394 M499 375 V349 M505 375 V349 M516 394 L541 408')
text(493,344,'O');text(493,399,'C');text(546,419,'CH₃')
finish('P02-Q031_syntheses_cde',45,[144,130,367,366])
print('Q31 two SVG panels and original fallbacks generated; inspect previews before acceptance.')
