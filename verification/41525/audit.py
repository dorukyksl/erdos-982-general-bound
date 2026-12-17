"""Reconstruct the projected box proof by rational minimization. No calls to the witness generator."""
from fractions import Fraction as R
from pathlib import Path
from collections import Counter
import json,sys,hashlib
if not __debug__: raise SystemExit('Run without -O')
root=Path(__file__).resolve().parent
scale=10**6*2**24
c=R('0.41525'); x=R('0.415312'); m=1-2*x
zero=R(0)
def qp(z):return max(zero,z)**2

def profile(y,h):
    t=y+h
    return (1-c)**2-R(1,2)+c*t-t*t/4+y*(2-4*c-R(5,2)*t+R(11,4)*y)
def dual(q,p,e,L,i,j,k,v,r):
    assert q<=R(1,20) and r<=R(1,25)
    u=(x-q)/4-p
    y=R(1,2)-c-p
    shift=x-c-q/2
    terms=((u,1,1,i/4),(y,2,2,j/4),(u+shift,1,R(5,6),k/4),
           (y+shift-(u+shift)/6,R(5,6),R(3,2),v/24))
    # Stationary point of the sum of affine minorants plus the square.
    alpha=-sum(h*coef*w for _,coef,w,h in terms)/20
    base=20*alpha**2+sum(w*(2*(a+coef*alpha)*h-h*h) for a,coef,w,h in terms)
    # Integrate the derivative of (r-a)_+^2 from 0 to r.
    def g(a):
        if a>=r:return zero
        if a<=0:return r*(r-2*a)
        return (r-a)**2
    bonus=r*(1-2*c-L-r)-(g(c-x)+g(c-x+q+e))/2
    assert base+bonus>=q*(c-x/2+q/4),(q,p,e,L,base,bonus)
def maxmin(lines,t):
    # A convex piecewise linear function attains its minimum at a boundary or a kink.
    xs=[zero,t]
    for i,(a,u) in enumerate(lines):
        for b,v in lines[:i]:
            if v!=u:
                at=(a-b)/(v-u)
                if 0<at<t: xs.append(at)
    return min(max(a+b*h for a,b in lines) for h in xs)

def prove(box,proof,aux):
    (e,E),(l,L),(z,Z)=box
    assert len(proof)==8 and all(type(a)==int and a>=0 for a in proof)
    q,i,j,k,v,r,t,h=map(lambda a:R(a,scale),proof)
    if q:dual(q,E+Z,e,L,i,j,k,v,r)
    u=m+q
    w=u+e
    L=min(L,x-w)
    if max(z,l)>L:return 'empty'
    # Bernstein coefficients from three values on [l,L].
    def g(b):return profile(w,b)+5*b*b/4
    a=g(l);b=g(L)
    bern=min(a,b,2*g((l+L)/2)-(a+b)/2)
    nu=min(R(2,35),x-w-l)
    V=bern-5*qp(3*L/2-w)/4+min(zero,nu*(2*w-5*L/2+R(3,4)-3*c/2-R(1,40)))
    if V>0:return 'V'
    assert t<=L and (t==L or V+t*t/4>=0),(V,t,L)
    if t<2*z-L:return 'offset'
    up=min(x-u,E+L)
    corr=min(zero,nu*(8*u+6*e-4*L+3-6*c-6*up-R(6,35)))
    old=4*profile(u,up)+corr
    U=4*profile(u,min(x-u,E+l))+corr
    J=max(zero,e+2*z-L) if z else zero
    F=U+J**2+10*u*l
    def H(y):return U+10*u*l+max(J,y-E)**2-5*y*y
    if H(t)>0 or old+J*J+20*u*z>0:return 'common'
    assert z>0 and E<=u
    A=min(s*(2*u-3*L+2*e+z) for s in (z,Z))
    B=min(s*(2*u-2*L+2*z) for s in (z,Z))
    if L>=2*z:
        hmax=min(t,L-2*z)
        if H(hmax)<=0:
            # At negative asymmetry use the true maximum of the lines.
            lines=[(F,5*(2*e+2*z-L)),(F+5*A,5*(2*e-Z-L))]
            if maxmin(lines,hmax)<=0:
                assert 2*E+h+hmax<=2*u
                assert 16*u+6-12*c-20*h-10*hmax>=R(1,35)
                lines.append((F+5*h*(2*e-h),5*(2*e+2*z-L-h)))
                aux['shifted']+=1
                assert maxmin(lines,hmax)>0,(lines,hmax)
    g0=max(2*z-L,R((z*scale)//2,scale))
    if H(g0)<=0 and g0>2*z-L:g0=zero
    assert min(A+max(zero,g0*(z+l-2*E)),B)*5+F>0
    if F+5*(B-qp(t-z))>0:return 'right'
    # Minimize (t+e-2p)^2 + 10p(t-Z)_+ directly over p>=0.
    slope=max(zero,t-Z)
    p=max(zero,(t+e)/2-5*slope/4)
    assert F-J**2+5*B>0
    assert F-J**2+5*(B-qp(t-z))+(t+e-2*p)**2+10*p*slope>0
    return 'energy'

def main():
    raw=(root/'tree.json').read_bytes() if len(sys.argv)==1 else Path(sys.argv[1]).read_bytes()
    print('SHA256',hashlib.sha256(raw).hexdigest(),flush=True)
    branches=[(json.loads(raw),((zero,R(1,4)),)*3,0)]
    hist=Counter();aux=Counter()
    volume=zero;depth=0;splits=0
    while branches:
        node,box,d=branches.pop()
        assert type(node)==list
        if len(node)==2:
            a=d%3;l,r=box[a]
            mid=(l+r)/2
            assert l<mid<r and (mid*scale).denominator==1
            splits+=1
            for child,pair in zip(node,((l,mid),(mid,r))):
                branches.append((child,box[:a]+(pair,)+box[a+1:],d+1))
        else:
            try:result=prove(box,node,aux)
            except Exception:
                print('failed box',box,'witness',node)
                raise
            hist[result]+=1
            depth=max(depth,d)
            volume+=(box[0][1]-box[0][0])*(box[1][1]-box[1][0])*(box[2][1]-box[2][0])
            if sum(hist.values())%25000==0:print('checked',sum(hist.values()),flush=True)
    assert volume==R(1,64) and splits+1==sum(hist.values())
    print('Splits',splits,'leaves',splits+1,'depth',depth,'volume',volume)
    print(dict(hist),dict(aux))
    print('PASS')
if __name__=='__main__':main()
