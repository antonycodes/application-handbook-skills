import unittest
import tempfile
import subprocess
import sys
import json
from pathlib import Path

ROOT=Path(__file__).resolve().parents[1]
SCRIPT=ROOT/'skills/hb-handbook/scripts/handbook.py'
INSTALL=ROOT/'install.py'
def run(*args, **kw):
    return subprocess.run([str(x) for x in args],capture_output=True,text=True,**kw)
class HandbookTest(unittest.TestCase):
    def setUp(self):
        self.tmp=tempfile.TemporaryDirectory()
        self.repo=Path(self.tmp.name)
        for args in [('init','-q'),('config','user.name','Fixture'),('config','user.email','fixture@example.invalid')]:
            self.assertEqual(run('git','-C',self.repo,*args).returncode,0)
        (self.repo/'service.py').write_text('def approve(role):\n    return role == "manager"\n')
        (self.repo/'unused.txt').write_text('test\n')
        self.commit('initial')
        self.sha=run('git','-C',self.repo,'rev-parse','HEAD').stdout.strip()
        self.hb=self.repo/'docs/application-handbook'
        self.assertEqual(self.cmd('init').returncode,0)
    def tearDown(self): self.tmp.cleanup()
    def commit(self,msg):
        self.assertEqual(run('git','-C',self.repo,'add','-A').returncode,0)
        self.assertEqual(run('git','-C',self.repo,'commit','-qm',msg).returncode,0)
    def cmd(self,mode,*args):
        return run(sys.executable,SCRIPT,mode,'--repo',self.repo,*args)
    def get(self): return json.loads((self.hb/'registry.json').read_text())
    def put(self,x): (self.hb/'registry.json').write_text(json.dumps(x))
    def sample(self):
        x=self.get()
        x['baseline']=self.sha
        x['evidence']=[dict(id='E-0001',kind='CODE',source='service.py',locator='L1-L2',revision=self.sha,excerpt='approve returns true for manager')]
        x['claims']=[dict(id='C-0001',title='Manager check in approve',view='AS_IS',status='VERIFIED',doc='04-user-roles.md',evidence=['E-0001'],related=[],note=''),dict(id='C-0002',title='Other callers unknown',view='AS_IS',status='UNKNOWN',doc='03-functional-specs.md',evidence=[],related=['C-0001'],note='Inspect callers')]
        for c in x['claims']:
            with (self.hb/c['doc']).open('a') as f: f.write('\n'+c['title']+' ['+c['id']+']\n')
        self.put(x); return x
    def test_empty_draft_warning(self):
        r=self.cmd('validate'); self.assertEqual(r.returncode,0); self.assertIn('no claims recorded',r.stdout)
    def test_no_overwrite(self): self.assertNotEqual(self.cmd('init').returncode,0)
    def test_traversal(self): self.assertNotEqual(self.cmd('init','--handbook','../outside').returncode,0)
    def test_valid_claims(self):
        self.sample(); r=self.cmd('validate'); self.assertEqual(r.returncode,0,r.stdout+r.stderr)
        self.assertEqual(json.loads(r.stdout)['counts']['claims'],2)
    def test_invalid_evidence_and_future(self):
        x=self.sample(); x['claims'][0]['view']='TO_BE'; x['claims'][0]['evidence']=['E-9999']; self.put(x)
        r=self.cmd('validate'); self.assertEqual(r.returncode,1); self.assertIn('future state cannot be VERIFIED',r.stdout); self.assertIn('missing evidence',r.stdout)
    def test_line_bounds(self):
        x=self.sample(); x['evidence'][0]['locator']='L1-L999'; self.put(x)
        self.assertIn('outside source lines', self.cmd('validate').stdout)
    def test_markers_and_duplicate(self):
        x=self.sample(); x['claims'].append(x['claims'][0]); self.put(x)
        (self.hb/'04-user-roles.md').write_text('[C-9999]')
        r=self.cmd('validate'); self.assertEqual(r.returncode,1); self.assertIn('duplicate claim',r.stdout); self.assertIn('unknown claim marker',r.stdout); self.assertIn('marker missing',r.stdout)
    def test_impact_worktree_and_unmapped(self):
        self.sample()
        (self.repo/'service.py').write_text('def approve(role):\n    return role == "admin"\n')
        (self.repo/'new.py').write_text('pass\n')
        r=self.cmd('impact'); self.assertEqual(r.returncode,0,r.stderr)
        report=json.loads(r.stdout)
        self.assertEqual(report['direct_claim_ids'],['C-0001'])
        self.assertEqual(report['impacted_claim_ids'],['C-0001','C-0002'])
        self.assertEqual(report['unmapped_paths'],['new.py'])
        self.assertIn('service.py',report['dirty_paths'])
        self.assertEqual(self.get()['baseline'],self.sha)
    def test_impact_rename_commit(self):
        self.sample(); (self.repo/'service.py').rename(self.repo/'renamed.py'); self.commit('rename')
        r=self.cmd('impact'); self.assertEqual(r.returncode,0,r.stderr); d=json.loads(r.stdout)
        self.assertEqual(d['changed_paths'],['renamed.py','service.py']); self.assertEqual(d['direct_claim_ids'],['C-0001'])
    def test_no_baseline_impact(self): self.assertEqual(self.cmd('impact').returncode,2)
    def test_install_and_conflict(self):
        a=run(sys.executable,INSTALL,'--project',self.repo,'--dry-run'); self.assertEqual(a.returncode,0); self.assertFalse((self.repo/'.agents').exists())
        a=run(sys.executable,INSTALL,'--project',self.repo); self.assertEqual(a.returncode,0,a.stderr)
        for path in ('.agents/skills','.claude/skills'):
            self.assertEqual(len(list((self.repo/path).glob('*/SKILL.md'))),11)
        self.assertEqual(run(sys.executable,INSTALL,'--project',self.repo).returncode,1)
    def test_stale_revision_source_missing(self):
        x=self.sample(); x['evidence'][0]['source']='does-not-exist.py'; self.put(x)
        self.assertIn('source missing at revision',self.cmd('validate').stdout)
    def test_conflict_requires_evidence(self):
        x=self.sample(); x['claims'][0]['status']='CONFLICT'; x['claims'][0]['note']='review'; self.put(x)
        self.assertIn('CONFLICT requires >=2',self.cmd('validate').stdout)
if __name__=='__main__': unittest.main()
