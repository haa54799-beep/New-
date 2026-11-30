#!/usr/bin/env python3
"""Persist manually source-compared records. Does not perform visual review itself."""
import csv,hashlib,json,subprocess,sys
from pathlib import Path
D=Path(__file__).resolve().parents[1]
def sha(p):return hashlib.sha256(p.read_bytes()).hexdigest()
batchpath=D/sys.argv[1];b=json.loads(batchpath.read_text());assert 1<=len(b['records'])<=10
assert 'visual comparison' in b['review_basis']
rows=list(csv.DictReader((D/'question_ledger.csv').open()));lookup={r['record_id']:r for r in rows}
commit=subprocess.check_output(['git','rev-parse','HEAD'],cwd=D.parent,text=True).strip()
for q in b['records']:
    rid=q['record_id'];r=lookup[rid]
    assert not r['extracted_text'], 'Refusing to overwrite reviewed content'
    assert q['review_notes'] and q['source_pages']
    # Structured assets retain in-flow position in batch JSON; never emit asset labels as source wording.
    text=q['stem']
    if q.get('after_asset_text'):text+='\n'+q['after_asset_text']
    if q.get('choices'):text+='\n'+'\n'.join('('+a+') '+t for a,t in q['choices'])
    if q.get('body_text'):text+='\n'+q['body_text']
    assets=list(q.get('body_assets',[]))
    evidence=[batchpath]+[D/'assets/source_evidence'/f'page_{n:03d}.png' for n in q['source_pages']]
    evidence+= [D/a for a in assets] + [D/a for a in q.get('extra_evidence',[])]
    assert q.get('reviewer_status','verified') in {'verified','source_checked','needs_review','unresolved'}
    for p in evidence:assert p.is_file(),p
    review={'record_id':rid,'reviewer':'single execution agent, direct source-image review; not an independent second person','checkpoint':b['checkpoint'],'complete_source_image_comparison':True,'review_basis':b['review_basis'],'notes':q['review_notes'],'checked_fields':['complete wording','original question number','subparts and OR alternatives if present','all choices','marks source','punctuation and answer blanks','scientific signs/formulas/charges/indices','table/diagram presence and fidelity','page span'],'question_text_sha256':hashlib.sha256(text.encode()).hexdigest(),'evidence_files':[{'path':str(p.relative_to(D)),'sha256':sha(p)} for p in evidence],'batch_source':str(batchpath.relative_to(D)),'final_export_visual_check':'pending; no final export yet'}
    (D/'reviews'/(rid+'.json')).write_text(json.dumps(review,ensure_ascii=False,indent=2)+'\n')
    r.update(source_pages=';'.join(map(str,q['source_pages'])),extracted_text=text,extraction_method=q.get('extraction_method',b.get('extraction_method','raw OCR draft + manual source-image transcription and complete visual comparison')),subquestion_labels=q.get('subquestion_labels',''),asset_references=';'.join(assets),source_comparison_status='source_checked',reviewer_status=q.get('reviewer_status','verified'),uncertainty_notes=q.get('uncertainty_notes',''),final_document_location='',checkpoint_id=b['checkpoint'],commit_id=commit,marks_source=q.get('marks_source',b.get('default_marks_source','source p5 section A descriptor: each question carries 1 mark')))
    q['ledger_text_sha256']=review['question_text_sha256']
with (D/'question_ledger.csv').open('w',newline='') as f:
    w=csv.DictWriter(f,fieldnames=rows[0]);w.writeheader();w.writerows(rows)
# Save compiled structured question records with the very same provenance.
compiled=D/'extraction/compiled_questions.json';previous=json.loads(compiled.read_text()) if compiled.exists() else []
assert not {q['record_id'] for q in previous}.intersection(q['record_id'] for q in b['records'])
previous.extend(b['records']);compiled.write_text(json.dumps(previous,ensure_ascii=False,indent=2)+'\n')
m=json.loads((D/'progress_manifest.json').read_text());m['phase']='4_question_source_verification_in_progress';m['next_record']=next((r['record_id'] for r in rows if r['reviewer_status']!='verified'),None)
m['questions_extracted']=sum(bool(r['extracted_text']) for r in rows);m['questions_source_checked']=sum(r['source_comparison_status']=='source_checked' for r in rows);m['questions_fully_verified']=sum(r['reviewer_status']=='verified' for r in rows);m['questions_needing_review']=sum(r['reviewer_status']=='needs_review' for r in rows);m['unresolved_questions']=sum(r['reviewer_status']=='unresolved' for r in rows)
(D/'progress_manifest.json').write_text(json.dumps(m,indent=2)+'\n')
print('Saved',len(b['records']),'source-compared questions; total verified',m['questions_fully_verified'],'next',m['next_record'])
