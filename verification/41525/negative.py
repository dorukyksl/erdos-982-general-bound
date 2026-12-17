"""Integrity negative controls for compare.py, in a temporary directory."""
import subprocess as sp, tempfile,sys,re,shutil
from pathlib import Path
if not __debug__:raise SystemExit('Run without -O')
src=Path(sys.argv[1]).resolve()
app=Path(__file__).resolve().parent/'compare.py'
checks=[]
for name,edit in [('Node61x0.lean',lambda s:re.sub(r'\(\.leaf (\d+)',lambda m:'(.leaf '+str(int(m[1])+1),s,count=1)),
                  ('All61.lean',lambda s:re.sub(r':= join \(b := (⟨[^⟩]+⟩)\) (\w+) (\w+)',lambda m:':= join (b := '+m[1]+') '+m[3]+' '+m[2],s,count=1))]:
    with tempfile.TemporaryDirectory() as d:
        wd=Path(d)
        files=list(src.glob('Node61x*.lean'))+[src/'All61.lean']
        for f in files:
            if f.name!=name:shutil.copyfile(f,wd/f.name)
        old=(src/name).read_text()
        new=edit(old)
        assert old!=new
        (wd/name).write_text(new)
        p=sp.run([sys.executable,'-B',app,d],stdout=sp.PIPE,stderr=sp.STDOUT,text=True)
        assert p.returncode!=0 and 'AssertionError' in p.stdout
        print('Rejected changed file',name)
print('PASS')
