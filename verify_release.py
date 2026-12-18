"""Verify archived metrics and pipeline with networking disabled and original evidence untouched."""
from pathlib import Path
import os
import shutil
import subprocess
import sys
from tempfile import TemporaryDirectory

ROOT=Path(__file__).resolve().parent
CHECKS=[
    ('verify_suite.py',),('analyze_query_study.py',),('analyze_fusion.py',),
    ('analyze_review.py',),('analyze_citations.py',),('pipeline.py','--verify-all'),
    ('scoring/audit.py','all'),('scoring/audit.py','summary'),('scoring/verify.py',),
    ('results_table.py','--check'),('diagnostics.py','--check'),('replay.py','--check'),('span_flow.py','--check'),
]
LAUNCH="""import runpy,sys,os
def block(event,args):
    if event in ('socket.connect','socket.getaddrinfo'):
        raise RuntimeError('Network disabled during offline verification')
sys.addaudithook(block)
sys.argv=sys.argv[1:]
sys.path.insert(0,os.path.dirname(os.path.abspath(sys.argv[0])))
runpy.run_path(sys.argv[0],run_name='__main__')
"""


if __name__=='__main__':
    if not (ROOT/'.cache/static-retrieval-en/model.safetensors').is_file():
        sys.exit('First install requirements.txt and run python prepare_assets.py.')
    with TemporaryDirectory() as tmp:
        work=Path(tmp)
        for f in ROOT.glob('*.py'):
            shutil.copy2(f,work/f.name)
        for folder in ('evaluation','pilots','docs','scoring'):
            shutil.copytree(ROOT/folder,work/folder)
        (work/'.cache').symlink_to(ROOT/'.cache',target_is_directory=True)
        shutil.copy2(ROOT/'ablation.csv',work/'ablation.csv')
        shutil.copy2(ROOT/'diagnostics.json',work/'diagnostics.json')
        shutil.copy2(ROOT/'span_flow.csv',work/'span_flow.csv')
        for check in CHECKS:
            # Prior stages seal their input files byte-for-byte. Give each verifier
            # a new copy so regenerated timing/JSON formatting cannot affect later checks.
            runs=work/'runs'
            if runs.exists():
                shutil.rmtree(runs)
            shutil.copytree(ROOT/'runs',runs)
            env={**os.environ,'OPENBLAS_NUM_THREADS':'1','VECLIB_MAXIMUM_THREADS':'1'}
            for name in ('DEEPSEEK_API_KEY','D10_KEY_CLIPPING'):
                env.pop(name,None)
            result=subprocess.run([sys.executable,'-c',LAUNCH,*check],cwd=work,env=env,
                                  capture_output=True,text=True)
            if result.returncode:
                sys.exit(result.stdout+result.stderr)
            if check[0]=='scoring/verify.py':
                for f in (ROOT/'scoring').iterdir():
                    if f.suffix in ('.csv','.json'):
                        assert (work/'scoring'/f.name).read_bytes()==f.read_bytes(), f.name
            print('Verified',' '.join(check),flush=True)
