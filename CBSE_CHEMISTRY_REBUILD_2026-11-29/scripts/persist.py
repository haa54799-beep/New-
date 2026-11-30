#!/usr/bin/env python3
"""Validate, commit, and preserve a fresh-rebuild checkpoint. Run from any cwd."""
import csv, hashlib, json, re, subprocess, sys, zipfile, shutil
from pathlib import Path
D = Path(__file__).resolve().parents[1]
ROOT = D.parent
BACK = ROOT / 'CBSE_CHEMISTRY_RECOVERY_BACKUPS'
def git(*args):
    return subprocess.check_output(['git', *args], cwd=ROOT, text=True).strip()
def digest(p): return hashlib.sha256(p.read_bytes()).hexdigest()
def save(p, data): p.write_text(json.dumps(data, ensure_ascii=False, indent=2)+'\n')
def validate():
    sources = list(csv.DictReader((D/'source_inventory.csv').open()))
    for row in sources:
        p=ROOT/row['filename']
        assert p.stat().st_size==int(row['size_bytes']) and digest(p)==row['sha256'], p
    rows=list(csv.DictReader((D/'question_ledger.csv').open()))
    assert len({r['record_id'] for r in rows})==len(rows), 'Duplicate IDs'
    for r in rows:
        assert r['reviewer_status'] in {'extracted','source_checked','verified','needs_review','unresolved'}
        assert r['source_pages'] and r['paper_id'] and r['original_question_number']
        if r['reviewer_status']=='verified':
            assert r['source_comparison_status']=='source_checked'
            review=D/'reviews'/(r['record_id']+'.json')
            evidence=json.loads(review.read_text())
            assert evidence['complete_source_image_comparison'] is True
            assert evidence['question_text_sha256']==hashlib.sha256(r['extracted_text'].encode()).hexdigest()
            for item in evidence['evidence_files']:
                p=D/item['path']; assert p.is_file() and digest(p)==item['sha256']
    # All JSON/CSV files are reopened, not merely checked for existence.
    for p in D.rglob('*.json'):
        if not any(x in p.parts for x in ['.venv','working','source_pages','__pycache__']): json.loads(p.read_text())
    m=json.loads((D/'progress_manifest.json').read_text())
    m['questions_extracted']=sum(bool(r['extracted_text']) for r in rows)
    m['questions_source_checked']=sum(r['source_comparison_status']=='source_checked' for r in rows)
    m['questions_fully_verified']=sum(r['reviewer_status']=='verified' for r in rows)
    m['questions_needing_review']=sum(r['reviewer_status']=='needs_review' for r in rows)
    m['unresolved_questions']=sum(r['reviewer_status']=='unresolved' for r in rows)
    return m, rows

def main():
    label=sys.argv[1]
    assert re.fullmatch(r'[a-zA-Z0-9_-]+',label)
    assert git('branch','--show-current')=='arena/c2c6fc2d-new'
    cp=D/'checkpoints'/label
    if cp.exists(): raise SystemExit('Checkpoint exists; choose a new name, never overwrite a checkpoint')
    cp.mkdir(parents=True)
    m,rows=validate()
    previous_backup=m.get('last_successful_backup')
    m['last_successfully_saved_checkpoint']=label
    m['last_successful_backup']=None # Set only after verified copies exist.
    save(D/'progress_manifest.json',m)
    save(cp/'state.json',{'checkpoint':label,'ledger_rows':len(rows),'verified':m['questions_fully_verified'],'source_checked':m['questions_source_checked'],'notes':'Content commit and verified archive receipt follow separately.'})
    subprocess.run(['git','add','--',D.name],cwd=ROOT,check=True)
    subprocess.run(['git','commit','-m',label+': save validated reconstruction state'],cwd=ROOT,check=True)
    commit=git('rev-parse','HEAD')
    m['last_successful_git_commit']=commit
    save(D/'progress_manifest.json',m)
    exclusions={'.venv','__pycache__','backups','working','source_pages'}
    files=[p for p in sorted(D.rglob('*')) if p.is_file() and not exclusions.intersection(p.relative_to(D).parts)]
    archive=BACK/(label+'.zip')
    if archive.exists():raise SystemExit('Backup exists; refusing overwrite')
    from recovery_archive import create, load
    parent=ROOT/previous_backup['external_backup'] if previous_backup else None
    snapshot=create(archive,files,ROOT,parent=parent,content_commit=commit)
    copy=D/'backups'/archive.name
    with copy.open('xb') as f:f.write(archive.read_bytes())
    assert digest(copy)==digest(archive)
    assert load(copy)==load(archive), 'Separate recovery-copy chain failed'
    # Compare the complete logically restored snapshot, not only changed members.
    restored=load(archive)
    for p in files:assert restored[p.relative_to(ROOT).as_posix()]==p.read_bytes()
    receipt={'checkpoint':label,'content_commit':commit,'external_backup':str(archive.relative_to(ROOT)),'project_backup':str(copy.relative_to(ROOT)),'sha256':digest(archive),'size_bytes':archive.stat().st_size,'archive_members':len(files),'format':'incremental_zip','parent_archive':snapshot['parent_archive'],'changed_member_count':snapshot['changed_member_count'],'archive_reopened_and_all_members_compared':True,'sources':'Originals remain in repository; identity manifest included. Archives omit caches/environments/recursive backups.','remote':'not yet attempted'}
    m['last_successful_backup']={k:receipt[k] for k in ['external_backup','project_backup','sha256']}
    save(D/'progress_manifest.json',m)
    save(cp/'persistence_receipt.json',receipt)
    subprocess.run(['git','add','--',D.name,BACK.name],cwd=ROOT,check=True)
    subprocess.run(['git','commit','-m',label+': record verified recovery copies'],cwd=ROOT,check=True)
    validate()
    print(json.dumps(receipt,indent=2))
    print('Persistence receipt commit:',git('rev-parse','HEAD'))
if __name__=='__main__':main()
