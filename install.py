#!/usr/bin/env python3
"""Install the portable skill folders without touching other project files."""
from pathlib import Path
import argparse
import shutil
import sys
import tempfile

def main():
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument('--target',choices=['claude','codex','both'],default='both')
    p.add_argument('--scope',choices=['project','user'],default='project')
    p.add_argument('--project',default='.')
    p.add_argument('--dry-run',action='store_true')
    a=p.parse_args()
    root=Path(__file__).resolve().parent
    base=Path.home() if a.scope=='user' else Path(a.project).resolve()
    if not base.is_dir(): p.error('project directory does not exist')
    source=sorted(x for x in (root/'skills').iterdir() if x.is_dir() and (x/'SKILL.md').is_file())
    if not source: p.error('no skill folders found')
    targets=[base/'.claude'/'skills'] if a.target=='claude' else [base/'.agents'/'skills'] if a.target=='codex' else [base/'.claude'/'skills',base/'.agents'/'skills']
    jobs=[(s,t/s.name) for t in targets for s in source]
    conflicts=[str(dest) for _,dest in jobs if dest.exists() or dest.is_symlink()]
    if conflicts:
        print('No changes. Existing skill folders (backup/review manually):\n'+'\n'.join(conflicts),file=sys.stderr); return 1
    for _,dest in jobs: print(('Would install ' if a.dry_run else 'Install ')+str(dest))
    if a.dry_run: return 0
    created=[]
    try:
        for s,d in jobs:
            d.parent.mkdir(parents=True,exist_ok=True)
            if d.exists() or d.is_symlink(): raise FileExistsError(str(d))
            with tempfile.TemporaryDirectory(prefix='.hb-install-',dir=d.parent) as tmp:
                staging=Path(tmp)/s.name
                shutil.copytree(s,staging)
                if d.exists() or d.is_symlink(): raise FileExistsError(str(d))
                staging.rename(d); created.append(d)
    except OSError as e:
        print(f'Installation interrupted: {e}. Installed before failure: {created}',file=sys.stderr); return 2
    print(f'Installed {len(jobs)} skill folders.')
    return 0
if __name__=='__main__': sys.exit(main())
