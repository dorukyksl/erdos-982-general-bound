"""Recompile the arithmetic file with a prepared Mathlib checkout and Lean 4."""
from pathlib import Path
import argparse,hashlib,subprocess as sp,os,sys,shutil,tempfile
if not __debug__:raise SystemExit('Python -O kullanmayın')
cli=argparse.ArgumentParser(description=__doc__)
cli.add_argument('--mathlib',required=True,type=Path)
cli.add_argument('--bin',type=Path)
a=cli.parse_args()
M=a.mathlib.resolve()
src=Path(__file__).with_name('Numbers57.lean').resolve()
lean=str((a.bin/'lean').resolve()) if a.bin else shutil.which('lean')
if not lean:raise SystemExit('Lean is missing')
revision=sp.check_output(['git','-C',str(M),'rev-parse','HEAD'],text=True).strip()
assert revision=='fc4f59e577feb1a4956671bc04ac18aaaf8cd842'
env=os.environ.copy()
for key in ['LEAN_PATH','LEAN_SRC_PATH','LEAN_SYSROOT']:env.pop(key,None)
roots=[f/'.lake/build/lib/lean' for f in sorted((M/'.lake/packages').iterdir())]+[M/'.lake/build/lib/lean']
assert roots[-1].is_dir()
env['LEAN_PATH']=os.pathsep.join(str(p) for p in roots if p.is_dir())
version=sp.check_output([lean,'--version'],text=True,env=env).strip()
assert '4.36.0' in version
print(version,flush=True)
print('mathlib',revision,flush=True)
print('Numbers57.lean',hashlib.sha256(src.read_bytes()).hexdigest(),flush=True)
with tempfile.TemporaryDirectory() as w:
    p=Path(w)
    shutil.copyfile(src,p/src.name)
    r=sp.run([lean,'-j2',src.name],cwd=p,env=env,stdout=sp.PIPE,stderr=sp.STDOUT,text=True)
    print(r.stdout,end='',flush=True)
    assert r.returncode==0 and 'sorry' not in r.stdout.lower() and 'error:' not in r.stdout
    for name in ['small', 'gap', 'cutSquare', 'displaced', 'transfer', 'baseCombined', 'improve', 'cutLoss', 'ledger', 'bothCuts', 'signs', 'tangent', 'shortY', 'shortX', 'shortGap', 'circleCompression']:
        assert ("'Check57."+name+"' depends on axioms: [propext, Classical.choice, Quot.sound]") in r.stdout

    grid=src.with_name('Grid57.lean')
    shutil.copyfile(grid,p/grid.name)
    print(grid.name,hashlib.sha256(grid.read_bytes()).hexdigest(),flush=True)
    r=sp.run([lean,'-j2',grid.name],cwd=p,env=env,stdout=sp.PIPE,stderr=sp.STDOUT,text=True)
    print(r.stdout,end='',flush=True)
    assert r.returncode==0 and 'sorry' not in r.stdout.lower() and 'error:' not in r.stdout
    assert "'Grid57.allCells' depends on axioms: [propext]" in r.stdout
print('PASS')
