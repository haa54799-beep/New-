#!/usr/bin/env python3
import csv,json,re,hashlib
from pathlib import Path
import pymupdf as fitz
D=Path(__file__).resolve().parents[1]; ROOT=D.parent
pdf=fitz.open(ROOT/'25_Chemistry (1).pdf')
items=[]
for i,page in enumerate(pdf):
    text=page.get_text('text',sort=False)
    words=page.get_text('words')
    (D/'extraction'/f'page_{i+1:03d}_selectable.txt').write_text(text)
    item={'page':i+1,'width_pt':page.rect.width,'height_pt':page.rect.height,'selectable_characters':len(text.strip()),'replacement_characters':text.count('\ufffd'),'latin_letters':len(re.findall('[A-Za-z]',text)),'devanagari_characters':len(re.findall('[\u0900-\u097f]',text)),'embedded_images':len(page.get_images()),'text_sha256':hashlib.sha256(text.encode()).hexdigest(),'needs_visual_language_check':True}
    items.append(item)
with (D/'extraction/page_inventory.csv').open('w',newline='') as f:
    w=csv.DictWriter(f,fieldnames=items[0]);w.writeheader();w.writerows(items)
(D/'extraction/pdf_metadata.json').write_text(json.dumps({'page_count':len(pdf),'metadata':pdf.metadata,'dimensions':sorted({(p.rect.width,p.rect.height) for p in pdf}),'text_empty_pages':[p['page'] for p in items if p['selectable_characters']==0],'warning':'Selectable text may contain custom-font glyphs. Character script counts alone cannot determine visually printed language.'},indent=2))
# Header/footer/matching lines for boundary inspection; no question-level extraction here.
with (D/'extraction/boundary_signals.txt').open('w') as f:
    for i,page in enumerate(pdf):
        lines=page.get_text('text').splitlines()
        signals=[s for s in lines if re.search(r'CHEMISTRY|Chemistry|SECTION|Section|SET|Set|56/|Q\.P\.|Question Paper|GENERAL INSTRUCTIONS|General Instructions',s)]
        f.write(f'\n=== PDF PAGE {i+1} ===\n'+'\n'.join(lines[:12])+'\nSIGNALS: '+' | '.join(signals)+'\nFOOT: '+' | '.join(lines[-5:])+'\n')
for p in [1,2,3,4,5,6]:
    pdf[p-1].get_pixmap(matrix=fitz.Matrix(1.4,1.4)).save(D/'source_pages'/f'page_{p:03d}.png')
print(json.loads((D/'extraction/pdf_metadata.json').read_text()))
