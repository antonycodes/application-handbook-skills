#!/usr/bin/env python3
"""Offline handbook init, structural validation and conservative Git impact analysis."""
import argparse
import json
import re
import shutil
import subprocess
import sys
from pathlib import Path

TEMPLATES = Path(__file__).resolve().parent.parent / 'assets' / 'templates'
STATUSES = {'VERIFIED','CONFIRMED','INFERRED','UNKNOWN','CONFLICT','OUTDATED'}
KINDS = {'CODE','TEST','CONFIG','SCHEMA','DOC','RUNTIME','STAKEHOLDER'}
FILE_KINDS = KINDS - {'RUNTIME','STAKEHOLDER'}
COVERAGE = {'PENDING','PARTIAL','REVIEWED','NOT_APPLICABLE'}
CID = re.compile(r'C-\d{4,}\Z')
EID = re.compile(r'E-\d{4,}\Z')
MARKER = re.compile(r'\[(C-\d{4,})\]')
SHA = re.compile(r'[0-9a-f]{40}|[0-9a-f]{64}')

def git(repo, *args):
    return subprocess.run(['git','-C',str(repo),*args],capture_output=True,text=True,encoding='utf-8',errors='replace')

def head(repo):
    r = git(repo,'rev-parse','HEAD')
    return r.stdout.strip() if r.returncode == 0 else None

def safe_path(root, rel):
    if not isinstance(rel,str) or not rel or '\\' in rel or Path(rel).is_absolute() or ':' in rel or any(x in {'.','..',''} for x in rel.split('/')):
        raise ValueError(f'invalid relative path: {rel!r}')
    p = (root / rel).resolve()
    if not p.is_relative_to(root.resolve()):
        raise ValueError(f'path escapes root: {rel!r}')
    return p

def read_json(path):
    return json.loads(path.read_text(encoding='utf-8'))

def write_json(path,obj):
    path.write_text(json.dumps(obj,indent=2,ensure_ascii=False)+'\n',encoding='utf-8')

def init(repo,hb):
    if hb.exists() and (not hb.is_dir() or any(hb.iterdir())):
        raise ValueError(f'refusing existing nonempty handbook: {hb}')
    hb.mkdir(parents=True,exist_ok=True)
    for f in TEMPLATES.iterdir():
        shutil.copy2(f,hb/f.name)
    reg = read_json(hb/'registry.json')
    # An initialized draft has no reviewed baseline. Establish after review.
    reg['baseline'] = None
    write_json(hb/'registry.json',reg)
    print(f'Initialized draft: {hb}; source HEAD={head(repo)}; baseline=null')

def valid_string(x):
    return isinstance(x,str) and bool(x.strip())

def validate(repo,hb):
    errors=[]; warnings=[]
    def err(msg): errors.append(msg)
    def warn(msg): warnings.append(msg)
    reg=read_json(hb/'registry.json'); cov=read_json(hb/'coverage.json')
    if not isinstance(reg,dict) or not isinstance(cov,dict): raise ValueError('registry and coverage must be objects')
    if reg.get('schema_version') != 1 or cov.get('schema_version') != 1: err('unsupported schema_version')
    baseline=reg.get('baseline')
    if baseline is not None and (not isinstance(baseline,str) or not SHA.fullmatch(baseline)):
        err('invalid baseline SHA')
    elif baseline and git(repo,'cat-file','-e',baseline+'^{commit}').returncode: err('baseline commit unavailable')
    elif baseline is None: warn('baseline absent; no reviewed source revision')
    evidence={}; claims={}; docs={}
    def rows(obj,key):
        v=obj.get(key)
        if not isinstance(v,list):
            err(f'{key} must be array'); return []
        return v
    def get_ids(row,key,context):
        v=row.get(key)
        if not isinstance(v,list) or any(not isinstance(x,str) for x in v):
            err(f'{context}: {key} must contain strings'); return []
        if len(set(v)) != len(v): err(f'{context}: duplicate {key}')
        return v
    for row in rows(reg,'evidence'):
        if not isinstance(row,dict): err('evidence item must be object'); continue
        i=row.get('id')
        if not isinstance(i,str) or not EID.fullmatch(i): err(f'invalid evidence id: {i!r}'); continue
        if i in evidence: err(f'duplicate evidence {i}'); continue
        evidence[i]=row
        kind=row.get('kind')
        if not isinstance(kind,str) or kind not in KINDS: err(f'{i}: invalid kind'); continue
        for key in ('source','locator','excerpt'):
            if not valid_string(row.get(key)): err(f'{i}: missing {key}')
        rev=row.get('revision')
        if 'revision' not in row: err(f'{i}: missing revision')
        if rev is not None and (not isinstance(rev,str) or not SHA.fullmatch(rev)): err(f'{i}: bad revision'); continue
        if kind in FILE_KINDS:
            try: p=safe_path(repo,row.get('source'))
            except ValueError as e: err(f'{i}: {e}'); continue
            rel=row['source']
            if rev:
                result=git(repo,'show',rev+':'+rel)
                if result.returncode: err(f'{i}: source missing at revision {rev[:12]}: {rel}'); continue
                lines=result.stdout.splitlines()
            else:
                if not p.is_file(): err(f'{i}: working-tree source missing: {rel}'); continue
                warn(f'{i}: working-tree evidence not bound to commit')
                try: lines=p.read_text(encoding='utf-8').splitlines()
                except (UnicodeError,OSError): lines=None
            loc=row.get('locator')
            if isinstance(loc,str):
                m=re.fullmatch(r'L(\d+)(?:-L?(\d+))?',loc)
                if m and lines is not None:
                    a=int(m[1]); b=int(m[2] or m[1])
                    if not 1<=a<=b<=len(lines): err(f'{i}: locator outside source lines')
        elif rev is not None: warn(f'{i}: non-file evidence revision not checked')
    for row in rows(reg,'claims'):
        if not isinstance(row,dict): err('claim item must be object'); continue
        i=row.get('id')
        if not isinstance(i,str) or not CID.fullmatch(i): err(f'invalid claim id: {i!r}'); continue
        if i in claims: err(f'duplicate claim {i}'); continue
        claims[i]=row
        status=row.get('status'); view=row.get('view')
        if not valid_string(row.get('title')): err(f'{i}: missing title')
        if not isinstance(status,str) or status not in STATUSES: err(f'{i}: invalid status'); continue
        if view not in ('AS_IS','TO_BE'): err(f'{i}: invalid view')
        if view=='TO_BE' and status=='VERIFIED': err(f'{i}: future state cannot be VERIFIED')
        ids=get_ids(row,'evidence',i)
        for e in ids:
            if e not in evidence: err(f'{i}: missing evidence {e}')
        kinds={evidence[e].get('kind') for e in ids if e in evidence and isinstance(evidence[e].get('kind'),str)}
        if status=='VERIFIED' and not kinds.intersection({'CODE','CONFIG','SCHEMA','RUNTIME'}):
            err(f'{i}: VERIFIED requires direct implementation/runtime evidence')
        if status=='CONFIRMED' and 'STAKEHOLDER' not in kinds: err(f'{i}: CONFIRMED requires stakeholder evidence')
        if status=='CONFLICT' and len(set(ids))<2: err(f'{i}: CONFLICT requires >=2 evidence items')
        if not isinstance(row.get('note'),str): err(f'{i}: note must be string')
        elif status in {'UNKNOWN','INFERRED','CONFLICT','OUTDATED'} and not row['note'].strip(): err(f'{i}: {status} requires note')
        get_ids(row,'related',i)
        try: p=safe_path(hb,row.get('doc'))
        except ValueError as e: err(f'{i}: {e}'); continue
        if p.suffix!='.md' or not p.is_file(): err(f'{i}: owning Markdown absent'); continue
        if p not in docs: docs[p]=p.read_text(encoding='utf-8')
        if i not in MARKER.findall(docs[p]): err(f'{i}: marker missing in owning chapter')
    for i,row in claims.items():
        related=row.get('related')
        if isinstance(related,list):
            for c in related:
                if isinstance(c,str) and (c not in claims or c==i): err(f'{i}: invalid related claim {c}')
    seen=set()
    for row in rows(cov,'chapters'):
        if not isinstance(row,dict): err('coverage item must be object'); continue
        rel=row.get('path'); status=row.get('status')
        try: p=safe_path(hb,rel)
        except ValueError as e: err(str(e)); continue
        if rel in seen: err(f'duplicate coverage chapter {rel}')
        seen.add(rel)
        if p.suffix!='.md' or not p.is_file(): err(f'coverage missing chapter {rel}')
        if not isinstance(status,str) or status not in COVERAGE: err(f'{rel}: invalid coverage status')
        elif status in {'PENDING','PARTIAL','NOT_APPLICABLE'} and not valid_string(row.get('note')): err(f'{rel}: coverage requires note')
    required={p.name for p in TEMPLATES.glob('*.md') if p.name!='00-index.md'}
    for rel in sorted(required-seen): err(f'coverage missing required chapter {rel}')
    if not (hb/'00-index.md').is_file(): err('missing 00-index.md')
    for p in hb.rglob('*.md'):
        if not p.resolve().is_relative_to(hb.resolve()): err(f'chapter escapes handbook: {p.name}'); continue
        for i in MARKER.findall(p.read_text(encoding='utf-8')):
            if i not in claims: err(f'{p.relative_to(hb)}: unknown claim marker {i}')
    if not claims: warn('no claims recorded; empty draft is not a completed handbook')
    return {'errors':errors,'warnings':warnings,'counts':{'claims':len(claims),'evidence':len(evidence),'chapters':len(seen),'claim_statuses':{s:sum(1 for c in claims.values() if c.get('status')==s) for s in sorted(STATUSES)},'coverage_statuses':{s:sum(1 for c in cov.get('chapters',[]) if isinstance(c,dict) and c.get('status')==s) for s in sorted(COVERAGE)}}}

def run_git(repo,*args):
    r=git(repo,*args)
    if r.returncode: raise ValueError(f'Git command failed: {args[0]}: {r.stderr.strip()}')
    return r.stdout

def impact(repo,hb,base=None):
    git_root=git(repo,'rev-parse','--show-toplevel')
    if git_root.returncode or Path(git_root.stdout.strip()).resolve()!=repo:
        raise ValueError('impact requires --repo to be the Git repository root')
    reg=read_json(hb/'registry.json'); base=base or reg.get('baseline')
    if not isinstance(base,str) or not SHA.fullmatch(base): raise ValueError('reviewed baseline SHA required; perform broad survey')
    if git(repo,'cat-file','-e',base+'^{commit}').returncode or git(repo,'merge-base','--is-ancestor',base,'HEAD').returncode:
        raise ValueError('baseline unavailable/not ancestor; perform broad survey')
    committed=run_git(repo,'diff','--name-only','--no-renames','-z',base,'HEAD','--').split('\0')
    working=run_git(repo,'diff','--name-only','--no-renames','-z','HEAD','--').split('\0')
    untracked=run_git(repo,'ls-files','--others','--exclude-standard','-z').split('\0')
    prefix=hb.relative_to(repo).as_posix()+'/'
    changed={x for x in committed+working+untracked if x and not x.startswith(prefix)}
    paths={e['source'] for e in reg['evidence'] if e['kind'] in FILE_KINDS}
    affected_e={e['id'] for e in reg['evidence'] if e['kind'] in FILE_KINDS and e['source'] in changed}
    claims={c['id']:c for c in reg['claims']}
    direct={i for i,c in claims.items() if affected_e.intersection(c['evidence'])}
    affected=set(direct)
    # Close over relationships in both directions conservatively.
    while True:
        old=set(affected)
        for i,c in claims.items():
            if i in affected: affected.update(x for x in c['related'] if x in claims)
            elif affected.intersection(c['related']): affected.add(i)
        if old==affected: break
    return {'base':base,'head':head(repo),'changed_paths':sorted(changed),
            'dirty_paths':sorted({x for x in working+untracked if x and not x.startswith(prefix)}),
            'handbook_paths_changed':sorted({x for x in committed+working+untracked if x.startswith(prefix)}),
            'evidence_ids':sorted(affected_e),'direct_claim_ids':sorted(direct),
            'impacted_claim_ids':sorted(affected),'impacted_docs':sorted({claims[i]['doc'] for i in affected}),
            'unmapped_paths':sorted(changed-paths),
            'unlinked_evidence_ids':sorted(affected_e-{e for i in direct for e in claims[i]['evidence']}),
            'note':'Review unmapped paths, dirty sources, renamed/deleted paths and transitive dependencies manually. Not proof of no impact. Baseline is not updated.'}

def main():
    parser=argparse.ArgumentParser(description=__doc__)
    sub=parser.add_subparsers(dest='cmd',required=True)
    for mode in ('init','validate','impact'):
        p=sub.add_parser(mode)
        p.add_argument('--repo',default='.')
        p.add_argument('--handbook',default='docs/application-handbook')
        if mode=='impact': p.add_argument('--base')
    a=parser.parse_args(); repo=Path(a.repo).resolve()
    try:
        if not repo.is_dir(): raise ValueError('repo is not a directory')
        hb=safe_path(repo,a.handbook)
        if a.cmd=='init': init(repo,hb); return 0
        report=validate(repo,hb) if a.cmd=='validate' else impact(repo,hb,a.base)
        print(json.dumps(report,indent=2,ensure_ascii=False))
        return 1 if a.cmd=='validate' and report['errors'] else 0
    except (ValueError,OSError,KeyError,TypeError) as e:
        print(f'ERROR: {e}',file=sys.stderr); return 2

if __name__=='__main__': sys.exit(main())
