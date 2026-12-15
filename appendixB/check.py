"""Independent rational and integer checks for the closed coefficient and finite reduction."""
from decimal import Decimal as D, localcontext
from fractions import Fraction as Q
from math import isqrt
from pathlib import Path
assert __debug__
scale = 10**32
r=isqrt(6*scale**2)
assert r*r<6*scale**2<(r+1)**2
R,T=Q(r,scale),Q(r+1,scale)
cl,ch=(17-2*T)/30,(17-2*R)/30
al,ah=R/12-Q(1,2),T/12-Q(1,2)
assert Q(252,625)<Q(2521,6250)<cl<ch<Q('0.41508')
assert -Q(1,2)<al<ah<0
with localcontext() as c:
    c.prec=80
    # Positive-root expression recovered independently from B_c(1/3)=0.
    k=(D(1)/3+D(6).sqrt())/(2+2*D(6).sqrt())
    a=1/(2*D(6).sqrt())-D('.5')
    assert cl<Q(k)<ch and al<Q(a)<ah
    print('c',k)
    print('offset',a)
    print('increase over 252/625 in percentage points',(k-D(252)/625)*100)
def old(n):return (2*n+3)//5
def goal(n):return (41508*n-50000)//100000
bad=[(n,old(n)) for n in range(3,35) if old(n)<=goal(n)]
trial=[(n,k) for k in range(35) for n in range(3,35) if 5*k+1>=2*n and Q(k)+Q(1,2)<=Q('0.41508')*n]
assert bad==trial==[(23,9),(28,11),(33,13)]
print('Remaining at small n after the elementary row count',bad)
for n,k in bad:
    least=(n+2)//3
    d=n-2*k-1
    gaps=[]
    for h in range(least,2*k):
        b=n-h
        assert b<=2*k and b>=d+2
        score=lambda v:max(0,b+v-k)**2+max(0,b+2*v-2*k)**2
        residual=min(2*(score(i)+score(h-1-i))-2*b*(b-1) for i in range(h))
        scalar=5*d*d+2*(d+1)*b-b*b
        assert residual>=scalar>0
        assert scalar==(d+b)**2+(2*d)**2-2*b*(b-1)
        gaps.append(scalar)
    assert min(gaps)==gaps[0]
    print('order, minimum doubled scalar gap',n,min(gaps))
assert all(2*n<=5*(goal(n)+1) for n in range(23,35))
# Check the two equivalent polynomial identities at a unisolvent grid.
# Both have total degree at most two in the displayed variables.
for n in (0,1,2):
    for b in (0,1,2):
        for d in (0,1,2):
            q=5*d*d+2*(d+1)*b-b*b
            assert 45*q==(n-27)*(n-3)+5*(2*n-3*b)*(2*n+3*b-6*(d+1))+(5*d-n+3)*(45*d+21*n-27)
            assert (5*d+b)**2-(6*b*b-10*b)==5*q
            assert 6*(b-Q(5,6))**2-(6*b*b-10*b)==Q(25,6)
print('PASS')
