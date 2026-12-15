"""Reproduce the exact arithmetic of this public research note without a network."""
from pathlib import Path
import tempfile,hashlib,sys,subprocess,shutil,re,json
if not __debug__:raise SystemExit('Run without -O')
root=Path(__file__).resolve().parent
def sha(f):return hashlib.sha256(f.read_bytes()).hexdigest()
for line in (root/'SHA256SUMS').read_text().splitlines():
    digest,item=line.split('  ',1)
    if sha(root/item)!=digest:raise ArithmeticError('File mismatch: '+item)
for folder in ('paralel57','paralel57g','paralel57h','paralel57i','paralel57j','paralel58','paralel58g','paralel58son'):
    p=root/'outputs'/folder
    with tempfile.TemporaryDirectory() as work:
        for f in [*p.glob('*.py'),*p.glob('*.json')]:shutil.copyfile(f,Path(work)/f.name)
        data=subprocess.check_output([sys.executable,'-B','tekrar.py'],cwd=work)
        if data.splitlines()!=(p/'denetim.log').read_bytes().splitlines():raise ArithmeticError(p.name)
    print(p.name,'exact checks reproduced')
p=root/'outputs/paralel57'
def tree(s):
    if len(s)==3:return '(.leaf '+' '.join(str(x) for x in s)+')'
    i,j,a,b=s
    return '(.split %s %s %s %s)'%(i,j,tree(a),tree(b))
lean=(p/'Grid57.lean').read_text().split('def certificate : Cert :=')[1].split('theorem allCells')[0]
assert ' '.join(lean.split())==tree(json.loads((p/'agac.json').read_text()))
log=(p/'lean.log').read_text()
for f in ('Grid57.lean','Numbers57.lean'):assert sha(p/f) in log
assert log.rstrip().endswith('PASS') and 'sorry' not in log and 'error:' not in log
p=root/'outputs/paralel58son'
log=(p/'lean.log').read_text()
assert sha(p/'Outside58.lean') in log and log.rstrip().endswith('PASS')
assert log.count('depends on axioms:')==13 and 'sorry' not in log and 'error:' not in log
print('PASS. Tree and Lean hashes match. This command does not compile Lean or verify the geometric arguments.')
