#!/usr/bin/env python3
"""Persist one already manually reviewed <=10-question batch; NOT a reviewer."""
from pathlib import Path
import csv,json,subprocess,sys,hashlib
D=Path(__file__).resolve().parents[1];ROOT=D.parent
arg=sys.argv[1];b=json.loads((D/arg).read_text());assert 1<=len(b['records'])<=10
ids={q['record_id'] for q in b['records']}
# Caller attests actual review through this explicit invocation; it is not inferred
# from a successful renderer or from extracted selectable text.
inv=D/'diagram_and_asset_inventory.csv';rows=list(csv.DictReader(inv.open()));fields=list(rows[0])
for r in rows:
    if r['record_id'] in ids:r['comparison_status']='verified_against_source_image'
with inv.open('w',newline='') as f:w=csv.DictWriter(f,fieldnames=fields);w.writeheader();w.writerows(rows)
def run(script,*args):subprocess.run([sys.executable,str(D/'scripts'/script),*args],cwd=ROOT,check=True)
run('apply_reviewed_batch.py',arg);run('update_status.py')
base=json.loads((D/'logs/resume_before_P02_011-020.json').read_text())
row=next(r for r in csv.DictReader((D/'question_ledger.csv').open()) if r['record_id']=='P01-Q033')
assert row==base['P01_Q033_before_batch']
assert hashlib.sha256((D/'reviews/P01-Q033.json').read_bytes()).hexdigest()==base['P01_Q033_review_sha256']
v=json.loads(subprocess.check_output([sys.executable,str(D/'scripts/check_resume.py')],text=True));v['P01_Q033_unchanged']=True
name=Path(arg).stem
(D/'logs'/(name+'_validation.json')).write_text(json.dumps(v,indent=2)+'\n')
(D/'logs'/(name+'.md')).write_text('# '+b['checkpoint']+'\n\n'+b['review_basis']+'\n\n'+str(len(ids))+' parent questions saved after actual source-image comparison. P01 Q33 row/review hash unchanged. Ledger CSV/JSON, all reviews, assets and existing backup chains reopened. Counts and exact next record are in paired validation JSON/manifest. No final-output audit or final-document claim.\n')
run('persist.py',b['checkpoint']);run('publish_checkpoint.py')
