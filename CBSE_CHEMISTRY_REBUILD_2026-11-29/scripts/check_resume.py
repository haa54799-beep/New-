#!/usr/bin/env python3
"""Read-only mechanical recovery validation. Does NOT certify question fidelity."""
import csv,hashlib,json,subprocess,sys,xml.etree.ElementTree as ET
from pathlib import Path
import persist
from recovery_archive import load
D=Path(__file__).resolve().parents[1];ROOT=D.parent
m,rows=persist.validate();saved=json.loads((D/'progress_manifest.json').read_text())
for k in ['questions_extracted','questions_source_checked','questions_fully_verified','questions_needing_review','unresolved_questions']:assert m[k]==saved[k],k
assert len(rows)==saved['total_question_occurrences_identified']==264
assert json.loads((D/'question_ledger.json').read_text())==rows, 'CSV/JSON ledger mirror differs'
assert len({r['paper_id'] for r in rows})==saved['total_papers_identified']==8
compiled=json.loads((D/'extraction/compiled_questions.json').read_text());lookup={r['record_id']:r for r in rows};assert len(compiled)==m['questions_extracted']
assert len({q['record_id'] for q in compiled})==len(compiled)
for q in compiled:
    text=q['stem']
    if q.get('after_asset_text'):text+='\n'+q['after_asset_text']
    if q.get('choices'):text+='\n'+'\n'.join('('+a+') '+t for a,t in q['choices'])
    if q.get('body_text'):text+='\n'+q['body_text']
    assert text==lookup[q['record_id']]['extracted_text'], q['record_id']
    review=json.loads((D/'reviews'/(q['record_id']+'.json')).read_text())
    assert hashlib.sha256(text.encode()).hexdigest()==review['question_text_sha256']
    for item in review['evidence_files']:assert persist.digest(D/item['path'])==item['sha256']
assets=list(csv.DictReader((D/'diagram_and_asset_inventory.csv').open()))
for a in assets:
    assert (D/a['filename']).is_file() and (D/a['fallback_filename']).is_file()
    if a['filename'].endswith('.svg'):ET.parse(D/a['filename'])
    if a['kind']=='table':
        table=json.loads((D/a['filename']).read_text())
        assert table['type']=='editable_table'
        assert all(len(row)==len(table['headers']) for row in table['rows'])
        text='\n'.join('\t'.join(row) for row in [table['headers']]+table['rows'])
        assert text in lookup[a['record_id']]['extracted_text'],a['asset_id']
assert saved['scientific_figure_groups_handled']==sum(a['kind']!='table' for a in assets)
assert saved['tables_handled']==sum(a['kind']=='table' for a in assets)
backups=[]
for p in sorted((D/'checkpoints').glob('*/persistence_receipt.json')):
    receipt=json.loads(p.read_text());outer=ROOT/receipt['external_backup'];inner=ROOT/receipt['project_backup']
    assert persist.digest(outer)==persist.digest(inner)==receipt['sha256']
    a=load(outer);b=load(inner);assert a==b
    assert len(a)==receipt['archive_members']
    backups.append({'checkpoint':receipt['checkpoint'],'logical_members':len(a),'both_copies_and_parent_chains_valid':True,'sha256':receipt['sha256']})
branch=subprocess.check_output(['git','branch','--show-current'],cwd=ROOT,text=True).strip();assert branch=='arena/c2c6fc2d-new'
result={'scope':'Mechanical source/persistence/record consistency only; not independent content or output audit','branch':branch,'ledger_rows':len(rows),'compiled_records':len(compiled),'verified':m['questions_fully_verified'],'needs_review':m['questions_needing_review'],'unresolved':m['unresolved_questions'],'scientific_figure_groups':sum(a['kind']!='table' for a in assets),'tables_handled':sum(a['kind']=='table' for a in assets),'verified_backup_pairs':backups,'next_unextracted_record':saved.get('next_unextracted_record'),'unresolved_ids':[r['record_id'] for r in rows if r['reviewer_status']=='unresolved'],'source_hashes_rechecked':True,'compiled_text_matches_ledger':True,'all_review_evidence_hashes_match':True,'final_files_present':{n:(D/n).exists() for n in ['final_question_collection.docx','final_question_collection.pdf']}}
print(json.dumps(result,indent=2))
