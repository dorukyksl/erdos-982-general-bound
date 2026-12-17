"""Recheck the rational arithmetic and, optionally, the modular Lean certificate."""
from pathlib import Path
import argparse,sys,subprocess,hashlib,shutil,tempfile
if not __debug__:raise SystemExit('Run with assertions enabled.')
here=Path(__file__).resolve().parent
cli=argparse.ArgumentParser(description=__doc__)
cli.add_argument('--lean',type=Path,help='Path to the companion Lean v1.2 checkout.')
cli.add_argument('--regenerate',action='store_true',help='Also reconstruct the witness tree from scratch.')
args=cli.parse_args()
def run(script,*extra):
    print('Running',script,flush=True)
    subprocess.run([sys.executable,'-B',here/script,*extra],check=True)
tree=here/'tree.json'
assert hashlib.sha256(tree.read_bytes()).hexdigest()=='3533e2769578c90ee8f12865868ed4f21882a7fbc964faef33e667f88447018c'
if args.lean:
    proof=args.lean.resolve()/'PinnedProof'
    assert (proof/'Hull61.lean').is_file()
    run('compare.py',proof)
    run('negative.py',proof)
run('matrix.py')
run('rounding.py')
run('audit.py',tree)
if args.regenerate:
    with tempfile.TemporaryDirectory() as w:
        tmp=Path(w)
        shutil.copyfile(here/'certify.py',tmp/'certify.py')
        subprocess.run([sys.executable,'-B',tmp/'certify.py'],cwd=tmp,check=True)
        assert tree.read_bytes()==(tmp/'tree.json').read_bytes()
    print('Regenerated the identical witness tree.')
print('PASS')
