#!/usr/bin/env python3
"""Fresh structural label inventory only; never sets question content/verification."""
import csv,json,re
from pathlib import Path
D=Path(__file__).resolve().parents[1]
RANGES=[('56/1/1',1,24),('56/2/1',25,48),('56/4/1',49,71),('56/5/1',72,94),('56/6/1',95,117),('56/7/1',118,140),('56/S/1',141,163),('56(B)',164,187)]
# OCR dropped punctuation on 1/2, and the entire line for paper 2 Q22.
# All three labels confirmed from rendered source: p5 and p37.
OVERRIDES={(1,1):5,(1,2):5,(2,22):37}
rows=[];index=[];papers=[]
for k,(code,a,b) in enumerate(RANGES,1):
    labels={};english_pages=[];section_starts={}
    for p in range(a,b+1):
        if k<=2:
            if p<a+4 or p%2==0:continue
            english_pages.append(p)
            data=json.loads((D/'extraction'/f'page_{p:03d}_ocr.json').read_text())
            for r in data['lines']:
                m=re.match(r'^(\d{1,2})\s*[.]\s*',r['text'])
                if m and r['box'][0][0]<200 and 1<=int(m[1])<=33:
                    labels.setdefault(int(m[1]),[]).append(p)
            text='\n'.join(r['text'] for r in data['lines'])
        else:
            if k<8 and (p-a)%2!=0:continue
            if k==8 and (p%2!=0 or p<a+2):continue
            english_pages.append(p)
            text=(D/'extraction'/f'page_{p:03d}_selectable.txt').read_text()
            for m in re.finditer(r'^\s*(\d{1,2})\.\s',text,re.M):
                if 1<=int(m[1])<=33:labels.setdefault(int(m[1]),[]).append(p)
        for s in re.findall(r'SECTION\s*[–—-]?\s*([ABCDE])\b',text,re.I):
            section_starts.setdefault(s.upper(),p)
    for (paper,q),p in OVERRIDES.items():
        if paper==k:labels.setdefault(q,[]).append(p)
    assert set(labels)==set(range(1,34)), (k,labels)
    papers.append({'paper_id':f'P{k:02d}','qp_code':code,'start_pdf_page':a,'end_pdf_page':b,'english_question_pages':english_pages,'section_heading_pages':section_starts,'parent_labels_identified':len(labels),'status':'numbering inventory; not content verification'})
    for n in range(1,34):
        section='A' if n<=16 else 'B' if n<=21 else 'C' if n<=28 else 'D' if n<=30 else 'E'
        rid=f'P{k:02d}-Q{n:03d}';pages=sorted(set(labels[n]));method='OCR + source-image label confirmation' if (k,n) in OVERRIDES else 'raw OCR label inventory' if k<=2 else 'selectable-text label inventory'
        index.append({'record_id':rid,'paper_id':f'P{k:02d}','qp_code':code,'question_number':n,'label_pages':pages,'section':section,'method':method,'warning':'Label pages only; actual question continuation span must be established during extraction. Repeated alternative labels inside one parent remain within that parent.'})
        rows.append({'record_id':rid,'paper_id':f'P{k:02d}','source_pages':';'.join(map(str,pages)),'original_section':section,'original_question_number':str(n),'subquestion_labels':'','extracted_text':'','extraction_method':method,'asset_references':'','source_comparison_status':'not_checked','reviewer_status':'needs_review','uncertainty_notes':'Inventory-only row. Question content, complete page span, subparts, alternatives, assets and scientific notation not yet extracted or checked.','final_document_location':'','checkpoint_id':'checkpoint_inventory_source_labels','commit_id':'','marks':str(1 if n<=16 else 2 if n<=21 else 3 if n<=28 else 4 if n<=30 else 5),'marks_source':'paper section declaration; confirm during question review'})
assert len(rows)==264
if any(r['extracted_text'] for r in csv.DictReader((D/'question_ledger.csv').open())):raise SystemExit('Refusing to overwrite extracted content')
with (D/'question_ledger.csv').open('w',newline='') as f:
    w=csv.DictWriter(f,fieldnames=rows[0]);w.writeheader();w.writerows(rows)
(D/'extraction/occurrence_index.json').write_text(json.dumps(index,ensure_ascii=False,indent=2)+'\n')
(D/'extraction/paper_inventory.json').write_text(json.dumps(papers,ensure_ascii=False,indent=2)+'\n')
m=json.loads((D/'progress_manifest.json').read_text());m.update(phase='2_source_inventory_established',total_papers_identified=len(papers),total_question_occurrences_identified=len(rows),questions_needing_review=len(rows),source_page_count=187,occurrence_count_basis='Fresh 1–33 label inventory in each of eight source papers, with three OCR label omissions visually resolved; not a fidelity/completeness claim for extracted text.')
(D/'progress_manifest.json').write_text(json.dumps(m,indent=2)+'\n')
print('Fresh numbering inventory:',len(papers),'papers;',len(rows),'parent occurrences; zero content verified.')
