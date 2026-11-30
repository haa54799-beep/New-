#!/usr/bin/env python3
"""Push ONLY this session branch and persist verified remote-ref evidence.

The evidence records the checkpoint commit before the publication-receipt commit.
A second push publishes that receipt; its final ref is checked and printed.
"""
import json,subprocess,sys
from pathlib import Path
D=Path(__file__).resolve().parents[1];ROOT=D.parent;BRANCH='arena/c2c6fc2d-new'
def git(*args):
    cmd=['git',*args]
    if args[0]=='ls-remote':cmd=['timeout','--kill-after=5s','30s',*cmd]
    return subprocess.check_output(cmd,cwd=ROOT,text=True).strip()
def push():
    # Avoid the observed indefinitely stalled chunked HTTP push; bound the whole
    # process group, including remote-https/send-pack, rather than only Python.
    subprocess.run(['timeout','--kill-after=5s','90s','git',
                    '-c','http.version=HTTP/1.1','-c','http.postBuffer=52428800',
                    'push','origin',BRANCH],cwd=ROOT,check=True)
assert git('branch','--show-current')==BRANCH
assert not git('diff','--name-only','--',D.name), 'Commit project changes before publication'
assert not git('diff','--cached','--name-only'), 'Unexpected staged changes'
commit=git('rev-parse','HEAD')
push()
remote=git('ls-remote','origin','refs/heads/'+BRANCH).split()[0];assert remote==commit
included=[]
for p in sorted((D/'checkpoints').glob('*/persistence_receipt.json')):
    c=git('log','-1','--format=%H','--',p.relative_to(ROOT).as_posix())
    subprocess.run(['git','merge-base','--is-ancestor',c,remote],cwd=ROOT,check=True)
    included.append({'checkpoint':p.parent.name,'receipt_commit':c,'is_ancestor_of_verified_remote_head':True})
log={'published_checkpoint_commit':commit,'remote_ref':'refs/heads/'+BRANCH,'observed_remote_sha':remote,'ref_equality_verified':True,'checkpoint_receipts_in_published_history':included,'note':'This receipt is committed and pushed next; published_checkpoint_commit denotes the validated content/persistence state, not its own self-referential receipt.'}
p=D/'logs'/('remote_publication_'+commit[:12]+'.json')
with p.open('x') as f:json.dump(log,f,indent=2);f.write('\n')
m=json.loads((D/'progress_manifest.json').read_text());m['last_successful_remote_checkpoint']={'commit':commit,'remote_ref':'refs/heads/'+BRANCH,'remote_sha_verified':True,'evidence_log':p.relative_to(D).as_posix()};(D/'progress_manifest.json').write_text(json.dumps(m,ensure_ascii=False,indent=2)+'\n')
subprocess.run(['git','add','--',p.relative_to(ROOT).as_posix(),(D/'progress_manifest.json').relative_to(ROOT).as_posix()],cwd=ROOT,check=True)
subprocess.run(['git','commit','-m','Record verified remote reconstruction checkpoint '+commit[:12]],cwd=ROOT,check=True)
push()
receipt=git('rev-parse','HEAD');assert git('ls-remote','origin','refs/heads/'+BRANCH).split()[0]==receipt
print(json.dumps({'published_checkpoint_commit':commit,'publication_receipt_commit':receipt,'final_remote_ref_verified':True,'persisted_evidence':p.relative_to(ROOT).as_posix()},indent=2))
