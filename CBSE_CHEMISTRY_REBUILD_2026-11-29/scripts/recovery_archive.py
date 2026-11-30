#!/usr/bin/env python3
"""Incremental ZIP snapshots with complete logical-state verification.

Old full ZIPs are supported as chain roots. New ZIPs contain changed members and
an authenticated-by-receipt snapshot manifest. Retain ALL named parent archives.
CLI restoration is exclusive into a NEW directory; never into the active project.
"""
import hashlib,json,sys,zipfile
from pathlib import Path,PurePosixPath
META='_recovery_manifest.json'
def h(data):return hashlib.sha256(data).hexdigest()
def safe_name(name):
    p=PurePosixPath(name)
    if p.is_absolute() or '..' in p.parts or '\\' in name:raise ValueError('Unsafe archive member: '+name)
    return p

def load(archive,seen=None):
    archive=Path(archive).resolve();seen=set() if seen is None else seen
    if archive in seen:raise ValueError('Cyclic backup chain')
    seen.add(archive)
    with zipfile.ZipFile(archive) as z:
        if z.testzip() is not None:raise ValueError('ZIP CRC failure')
        names=z.namelist()
        if len(names)!=len(set(names)):raise ValueError('Duplicate members')
        for name in names:safe_name(name)
        if META not in names:return {n:z.read(n) for n in names if not n.endswith('/')}
        meta=json.loads(z.read(META))
        parent=meta.get('parent_archive')
        if parent:
            if Path(parent).name!=parent:raise ValueError('Unsafe parent name')
            pp=archive.parent/parent
            if h(pp.read_bytes())!=meta['parent_sha256']:raise ValueError('Parent backup hash mismatch')
            state=load(pp,seen)
        else:state={}
        state={n:b for n,b in state.items() if n in meta['snapshot_sha256']}
        for n in names:
            if n!=META and not n.endswith('/'):state[n]=z.read(n)
        if set(state)!=set(meta['snapshot_sha256']):raise ValueError('Incomplete snapshot state')
        for n,sha in meta['snapshot_sha256'].items():
            if h(state[n])!=sha:raise ValueError('Snapshot member hash mismatch: '+n)
        return state

def create(archive,files,root,parent=None,content_commit=None):
    archive=Path(archive);root=Path(root)
    if archive.exists():raise FileExistsError(archive)
    state={p.relative_to(root).as_posix():p.read_bytes() for p in files}
    previous=load(parent) if parent else {}
    changed={n:data for n,data in state.items() if n not in previous or h(previous[n])!=h(data)}
    meta={'schema':1,'format':'incremental_zip','content_commit':content_commit,'parent_archive':Path(parent).name if parent else None,'parent_sha256':h(Path(parent).read_bytes()) if parent else None,'snapshot_sha256':{n:h(b) for n,b in state.items()},'changed_member_count':len(changed),'logical_member_count':len(state),'warning':'This ZIP is incremental; retain its parent chain. Restore only into a new directory.'}
    with zipfile.ZipFile(archive,'x',compression=zipfile.ZIP_DEFLATED) as z:
        z.writestr(META,json.dumps(meta,indent=2)+'\n')
        for n,b in changed.items():z.writestr(n,b)
    restored=load(archive)
    assert restored==state, 'Logical recovery state differs from saved files'
    return meta

def main():
    archive=Path(sys.argv[1]);state=load(archive)
    if len(sys.argv)==2:
        print(json.dumps({'archive':str(archive),'validated_logical_members':len(state),'sha256':h(archive.read_bytes())},indent=2));return
    destination=Path(sys.argv[2])
    if destination.exists():raise SystemExit('Refusing overwrite: recovery destination already exists')
    destination.mkdir(parents=True)
    for n,data in state.items():
        p=destination.joinpath(*safe_name(n).parts);p.parent.mkdir(parents=True,exist_ok=True)
        with p.open('xb') as f:f.write(data)
        assert h(p.read_bytes())==h(data)
    print('Restored and reread',len(state),'files into new destination',destination)
if __name__=='__main__':main()
