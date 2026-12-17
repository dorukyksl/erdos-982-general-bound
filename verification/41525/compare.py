"""Parse Lean certificates as written. Validate every theorem, branch box, path and witness against tree.json.
This script does not use or invoke the generator, renderer or Lean.
"""
from pathlib import Path
import collections,hashlib,json,re,sys
if not __debug__:raise SystemExit('Run without -O')
root=Path(sys.argv[1]).resolve()
S=10**6*2**24
width=S//4
chunks=list(root.glob('Node61x*.lean'))
assert {p.name for p in chunks}=={f'Node61x{i}.lean' for i in range(64)}
fixed='open Cells61 set_option maxHeartbeats 28000000 set_option maxRecDepth 8192'
def syntax(p):
    data=' '.join(p.read_text(encoding='utf-8').split())
    prefix='module public import PinnedProof.'
    assert data.startswith(prefix) and data.endswith(' end'),p
    data=data[len('module '):-4].replace('public import PinnedProof.', 'import ')
    assert data.count('@[expose] public section ')==1
    return data.replace('@[expose] public section ', '')
def digest(p):return hashlib.sha256(p.read_bytes()).hexdigest()
boxes={}
edges={}
trees={}
hashes=hashlib.sha256()
def group(pattern,m):
    r=re.fullmatch(pattern,m)
    assert r,(pattern,m[:110])
    return r.groups()
def read_box(s):
    v=tuple(map(int,s.split(',')))
    assert len(v)==7 and v[-1] in (0,1,2)
    return v
def read_leaf(t):
    # Grammar covers only nested ordered pairs of proofs and nonnegative integer 8-tuples.
    pos=0
    def accept(h):
        nonlocal pos
        assert t.startswith(h,pos),(t[pos:pos+50],h)
        pos+=len(h)
    def parse():
        nonlocal pos
        if t.startswith('(.node ',pos):
            accept('(.node ')
            first=parse()
            accept(' ')
            second=parse()
            accept(')')
            return (first,second)
        accept('(.leaf ')
        end=t.index(')',pos)
        fields=t[pos:end].split(' ')
        assert len(fields)==8 and all(f.isdecimal() for f in fields),fields
        pos=end+1
        return tuple(map(int,fields))
    ans=parse()
    assert pos==len(t)
    return ans
for p in sorted(chunks):
    hashes.update(p.name.encode()+bytes.fromhex(digest(p)))
    head,*definitions=syntax(p).split('theorem ')
    assert head.strip()=='import Cells61 '+fixed
    for m in definitions:
        tag,box,expr=group(r'(cell\d+) : Closed ⟨([0-9,]+)⟩ := by exact ⟨(.+),by decide \+kernel⟩',m.strip())
        assert tag not in boxes
        boxes[tag]=read_box(box)
        trees[tag]=read_leaf(expr)
joined=root/'All61.lean'
head,*blocks=syntax(joined).split('theorem ')
assert head.strip()==' '.join(f'import Node61x{i}' for i in range(64))+' '+fixed
for m in blocks[:-1]:
    tag,box,inside,left,right=group(r'(node\d+) : Closed ⟨([0-9,]+)⟩ := join \(b := ⟨([0-9,]+)⟩\) ((?:node|cell)\d+) ((?:node|cell)\d+)',m.strip())
    assert left in boxes and right in boxes and left!=right
    assert tag not in boxes and box==inside
    boxes[tag]=read_box(box)
    edges[tag]=(left,right)
top,=group(r'allBoxes61 : Cells61.Closed Integer59.root := (node\d+)',blocks[-1].strip())
source=Path(__file__).with_name('tree.json')
tree=json.loads(source.read_text())
counts=collections.Counter()
seen=set()
audit=hashlib.sha256()
# Exact direct dyadic positions follow from deinterleaving a root path,
# separately from the Lean-side recursive integer split.
def check(t,ref,box,path):
    level=len(path)
    if type(t)==str:
        assert t not in seen and boxes[t]==box,(t,box,boxes.get(t))
        seen.add(t)
        t=edges[t] if t in edges else trees[t]
    assert len(t)==len(ref)
    if len(t)==8:
        assert all(type(v)==int for v in ref) and tuple(ref)==t
        calc=[]
        for i in range(3):
            cuts=path[i::3]
            size,rem=divmod(width,2**len(cuts))
            assert rem==0 and size>0
            x=int('0'+cuts,2)
            calc.extend([x*size,(x+1)*size])
        assert tuple(calc)+(level%3,)==box
        counts['leaf']+=1
        counts['depth']=max(counts['depth'],level)
        counts['volume']+=(calc[1]-calc[0])*(calc[3]-calc[2])*(calc[5]-calc[4])
        audit.update((path+':'+','.join(map(str,box+t))+'\n').encode())
        return
    assert len(t)==2 and len(ref)==2
    counts['node']+=1
    i=box[-1]*2
    pivot=(box[i]+box[i+1])//2
    assert box[i]<pivot<box[i+1]
    for k in [0,1]:
        child=list(box)
        child[i+1-k]=pivot
        child[-1]=(box[-1]+1)%3
        check(t[k],ref[k],tuple(child),path+str(k))
check(top,tree,(0,width)*3+(0,),'')
assert len(seen)==len(boxes) and counts['leaf']==counts['node']+1==156929
assert counts['volume']*64==S**3
print('SHA256 tree.json',digest(source))
print('SHA256 All61.lean',digest(joined))
print('SHA256 concatenated Node61x*.lean names and binary file digests, sorted',hashes.hexdigest())
print('SHA256 leaf identities, paths, coordinates, axis and eight parameters',audit.hexdigest())
print('Node files',len(chunks),'cell theorems',len(trees),'join theorems',len(edges))
print('Matched nodes',counts['node'],'leaves',counts['leaf'],'depth',counts['depth'],'volume 1/64')
print('PASS')
