"""Denetim I. Rasyonel 4-simpleksin köşelerinde homojen kübiğin simetrik kutuplaşması."""
from fractions import Fraction as Q
import json
from itertools import combinations_with_replacement
from pathlib import Path
from math import gcd
if not __debug__:raise SystemExit('Python -O kullanmayın')
c=Q(4141,10000); x=Q(40738,100000); k=Q(69,20); m=1-2*x; a=2-3*c; b=c*c-2*c+Q(1,2)
D=x-m
root=((0,0,0,0),(D,0,0,0),(0,D,0,0),(0,D,D,0),(0,D,D,D))
def lift(v):
 e,l,t,q=map(Q,v)
 assert 0<=q<=t<=l and e>=0 and e+l<=D
 R=x/4-e-(l-t)/2-q
 return e,l,t,q,R,max(R,Q(0)), max(Q(3,2)*l-m-e,Q(0)),a-3*l,a-3*e-l/2+5*q/2
def leaf(P,wt):
 assert len(wt)==3 and min(wt)>=0 and sum(wt)>0 and all(type(i)==int for i in wt)
 if wt[0]:assert all(l<=m+e for e,l,t,q in P)
 Z=list(map(lift,P)); A,B,C=[Q(i,sum(wt))for i in wt]
 def coeff(i,j):
  e,l,t,q,p,r,s,ca,cb=Z[i]
  f,h,g,z,v,w,u,da,db=Z[j]
  F=k*(p*w+v*r-r*w)
  a2=b+c*(l+h)/2+(ca*(m+f)+da*(m+e))/2+l*h+t*g/4-5*s*u/4
  b2=b+c*(e+f+h+l)/2-(e+l)*(f+h)/4+(cb+db)*m/2-5*t*g/4
  return A*a2+B*b2+C*((e+f+h+l)/2-D),F
 pairs={(i,j):coeff(i,j) for i in range(5) for j in range(5)}
 mul=[A*v[-2]+B*v[-1]+C for v in Z]
 assert all(r>0 for r in mul)
 def sym(i,j,h):
  v,w=pairs[i,j]
  return v+w*mul[h]
 out=[]
 for i,j,h in combinations_with_replacement(range(5),3):
  v=(sym(i,j,h)+sym(j,h,i)+sym(h,i,j))/3
  assert type(v)==Q and v>0
  out.append(v)
 return out
def run():
 tr=json.loads(Path(__file__).with_name('agac.json').read_text())
 data=[]; results=[]; widths=[0]*4
 def walk(node,P,depth):
  assert type(node)==list
  if len(node)==3:
   results.extend(leaf(P,node))
   widths[3 if sum(bool(i)for i in node)>1 else next(j for j in range(3) if node[j])]+=1
   data.append(depth)
   return
  i,j,a,b=node
  assert type(i)==type(j)==int and 0<=i<j<5
  half=tuple((Q(s)+Q(t))/2 for s,t in zip(P[i],P[j]))
  walk(a, P[:i]+(half,)+P[i+1:],depth+1)
  walk(b, P[:j]+(half,)+P[j+1:],depth+1)
 walk(tr,root,0)
 assert sum(Q(1,2**v) for v in data)==1
 return len(data),max(data),tuple(widths),len(results),str(min(results)),str(max(results)),results
if __name__=='__main__':print(run()[:-1])
