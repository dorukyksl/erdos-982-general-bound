"""Denetim II. Tamsayı koordinatlar ve homojen kübiğin üçüncü sonlu farkları."""
import json
from pathlib import Path
from fractions import Fraction
from itertools import product
if not __debug__:raise SystemExit('Python -O kullanmayın')
# Ortak ölçek I. Katsayılarda hiçbir kayan nokta yok.
I=10**5*2**25;C=41410*I//100000; X=40738*I//100000
U=18524*I//100000
D=22214*I//100000
assert 2*X+U==I and D+U==X
def moment(col):
 E,L,T,Q=col
 r=X//4-E-(L-T)//2-Q
 j=3*L//2-U-E
 assert (L-T)%2==L%2==X%4==0
 return [I,E,L,T,Q,r,max(r,0),max(0,j)]
def pol(p,weights):
 # N_i = I * sıra çokluğu. F=20 I² * [69/20 (2r+−...)].
 N,E,L,T,Q,R,S,J=p
 assert N%I==0
 k=N//I
 d=C*k
 F=69*(2*R*S-S*S)
 # A,B,H üzerinden bağımsız, ilki W ikinci U ile.
 # Ham maliyeti H ve u'dan hesapla. Burada F'li artış sonradan eklenir.
 def raw(W,G):
  return -(G**2)+4*d*G-10*G*W+11*W**2+4*d*d-8*d*N+2*N*N+(8*N-16*d)*W
 own=k*U; inner=own+E; h=inner+L
 a=(raw(inner,h)+T*T+5*L*L-5*J*J)*5*N+(2*N-3*d-3*L)*F
 b=(raw(own,h)+10*own*(L+Q)-5*T*T)*5*N + (2*N-3*d-3*E-L//2+5*Q//2)*F
 c=((h-X*k)*20*N+F)*N
 return a*weights[0]+b*weights[1]+c*weights[2]
def run():
 tree=json.loads(Path(__file__).with_name('agac.json').read_text())
 stack=[(tree,[[0]*4,[D,0,0,0],[0,D,0,0],[0,D,D,0],[0,D,D,D]],0)]
 values=[]; hist=[0]*4;depth=0;volume=0
 while stack:
  node,P,k=stack.pop()
  if len(node)==4:
   i,j,left,right=node;assert 0<=i<j<=4
   mid=[(a+b)//2 for a,b in zip(P[i],P[j])]
   assert all(2*f==a+b for f,a,b in zip(mid,P[i],P[j]))
   for child,h in ((right,j),(left,i)):
    wit=P.copy();wit[h]=mid;stack.append((child,wit,k+1))
   continue
  assert len(node)==3 and min(node)>=0 and sum(node)>0 and all(type(m)==int for m in node)
  if node[0]:assert all(p[1]-p[0]<=U for p in P)
  cols=[moment(p)for p in P]
  hist[3 if max(node)<sum(node) else node.index(max(node))]+=1
  depth=max(k,depth);volume+=Fraction(1,2**k)
  def ev(*ind):
   return pol([sum(cols[i][j] for i in ind)for j in range(8)],node)
  for i,j,h in product(range(5),repeat=3):
   if i>j or j>h:continue
   v=ev(i,j,h)-ev(i,j)-ev(i,h)-ev(j,h)+ev(i)+ev(j)+ev(h)
   assert type(v)==int and v>0
   values.append(Fraction(v,120*I**3*sum(node)))
 assert volume==1
 return sum(hist),depth,tuple(hist),len(values),str(min(values)),str(max(values)),values
if __name__=='__main__':print(run()[:-1])
