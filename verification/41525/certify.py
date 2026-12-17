"""Generate a closed binary box cover, using integer dual witnesses instead of a root-finding program in Lean."""
from functools import lru_cache
from math import isqrt
from pathlib import Path
import json
S=10**6*2**24
c=415250*2**24
x=415312*2**24
m=S-2*x
n=35
def sq(t):return max(0,t)**2
@lru_cache(None)
def terms(p,q):
    a=x-q-4*p
    b=2*S-4*c-4*p
    r=4*x-4*c-2*q
    g=a+r
    t=6*(b+r)-g
    allterms=[(a,1,24),(b,2,48),(g,1,20),(t,5,1)]
    parts=[v for v in allterms if v[0]>0]
    while True:
        N=sum(w*h*j for h,j,w in parts); H=480+sum(w*j*j for _,j,w in parts)
        active=[(h,j,w) for h,j,w in parts if H*h>N*j]
        if len(active)==len(parts):break
        parts=active
    weights=[max(0,(h*H-j*N+H//2)//H) for h,j,w in allterms]
    score=sum(w*u*(2*h-u) for (h,j,w),u in zip(allterms,weights))
    D=sum(w*u*j for (h,j,w),u in zip(allterms,weights))
    return (480*(score-96*q*(4*c-2*x+q))-D*D,weights)

def shift(q,e,L):
    A=S-2*c-L
    D=c-x
    e+=q
    if A<=0:return 0,0
    if A<=2*D:t=A//2
    elif A<=2*D+3*e:t=(A+D)//3
    else:t=(A+2*D+e)//4
    t=max(0,min(t,S//25))
    return t, (2*t*(A-t)-sq(t-D)+sq(-D)-sq(t-D-e)+sq(-D-e))
def witness(p,e,L):
    lo,hi=0,S//20
    for _ in range(20):
        q=(lo+hi)//2
        g=terms(p,q)[0]
        if g+92160*shift(q,e,L)[1]>0:lo=q
        else:hi=q
    return (lo,terms(p,lo)[1]+[shift(lo,e,L)[0]] if lo else [0]*5)

def f(u,d):return 4*c*c-8*c*S+2*S*S+4*(2*S-3*c)*u+4*(c-3*u)*d-d*d
def leaf(e,E,l,L,z,Z):
    if z>L or m+e+l>x:return [0]*8
    q,ws=witness(E+Z,e,L)
    def good(t=0):return [q,*ws,t,gam]
    gam=0
    u=m+q
    w=u+e
    if w+l>x:return good()
    L=min(L,x-w)
    if z>L:return good()
    D=min(x-u,E+L)
    N=min(2*S,n*(x-w-l))
    W=4*f(w,0)+min(16*l*l+16*(c-3*w)*l,16*L*L+16*(c-3*w)*L,16*l*L+8*(c-3*w)*(l+L))
    V=n*n*(W-5*sq(3*L-2*w))+min(0,2*N*(2*n*(8*w-4*L-S+2*(2*S-3*c-3*L))-7*S))
    if V>0:return good()
    U=4*n*n*f(u,D)+min(0,4*N*(n*(8*u+6*e-4*L-S+2*(2*S-3*c-3*D))-6*S))
    Uold=U
    U+=4*n*n*(f(u,min(x-u,E+l))-f(u,D))
    J=max(0,e+2*z-L) if z else 0
    T=min(L,isqrt(-V)//(2*n)+1)
    assert T==L or V+4*n*n*T*T>=0
    if T<2*z-L:return good(T)
    def H(t):return U+4*n*n*max(J,t-E)**2+20*n*n*(2*u*l-t*t)
    if H(T)>0 or Uold+4*n*n*J*J+80*n*n*u*z>0:return good(T)
    if not(z>0 and E<=u):return None
    d=2*u-3*L+2*e+z
    a=min(z*d,Z*d)
    b=min(z*(2*u-2*L+2*z),Z*(2*u-2*L+2*z))
    F=U+4*n*n*J*J+40*n*n*u*l
    tn=min(T,L-2*z)

    if tn>=0 and max(H(tn),F+20*n*n*max(min(0,tn*(2*e+2*z-L)),a+min(0,tn*(2*e-Z-L))))<=0:
        slope=2*e-Z-L
        A0=F+20*n*n*a
        B=2*e+2*z-L
        low=max(0,A0//(-20*n*n*slope)) if slope<0 else 0
        for g0 in [B,e,e-tn//2,e-low//2]:
            if g0<0 or 2*E+g0+tn>2*u or n*(16*u+6*S-12*c-20*g0-10*tn)<S:continue
            base=F+20*n*n*g0*(2*e-g0)
            m0=B-g0
            if base+20*n*n*min(0,m0*tn)>0 or (slope<0<m0 and m0*A0>slope*base):
                gam=g0
                break
        else: return None
    mid=max(z//2,2*z-L)
    if H(mid)>0 or mid==2*z-L:a+=max(0,mid*(z+l-2*E))
    if F+20*n*n*min(a,b)<=0:return None
    t=F+20*n*n*(b-sq(T-z))
    if t>0:return good(T)
    if min(F+20*n*n*b-4*n*n*J*J,t+n*n*(4*((T+e)**2-J**2)-sq(2*(T+e)-5*max(0,T-Z))))>0:return good(T)
    return None

def q0(b):
    return witness(b[1]+b[5],b[0],b[3])
def build(box,k=0):
    global cnt,vol,depth
    a=leaf(*box)
    if a is not None:
        cnt+=1;depth=max(k,depth)
        vol+=(box[1]-box[0])*(box[3]-box[2])*(box[5]-box[4])
        return a
    assert k<67,([t/S for t in box],q0(box))
    i=2*(k%3)
    split=(box[i]+box[i+1])//2
    assert box[i]<split<box[i+1]
    aa=box[:];bb=box[:];aa[i+1]=bb[i]=split
    return [build(aa,k+1),build(bb,k+1)]

def show(t):
    if len(t)==2:return '(.node '+show(t[0])+'\n'+show(t[1])+')'
    return '(.leaf '+' '.join(str(v) for v in t)+')'
def paths(box,t,k=0):
    if k==6 or len(t)>2:yield box,t,k;return
    i=2*(k%3)
    aa=box[:];bb=box[:];aa[i+1]=bb[i]=(box[i]+box[i+1])//2
    yield from paths(aa,t[0],k+1)
    yield from paths(bb,t[1],k+1)
if __name__=='__main__':
    dest=Path(__file__).resolve().parent
    cnt=vol=depth=0
    root=[0,S//4]*3
    tree=build(root)
    assert vol==(S//4)**3
    print('Leaves',cnt,'depth',depth,'volume 1/64',flush=True)
    (dest/'tree.json').write_text(json.dumps(tree,separators=(',',':'))+'\n')
    print('First six levels',[(k,len(show(t))) for _,t,k in paths(root,tree) if len(show(t))>5000],flush=True)
