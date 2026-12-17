"""Exact verification via homogeneous quadratic matrices and direct Schur elimination.
No Lean, SymPy or generated certificate file is used. 16 sign branches.
"""
from fractions import Fraction as R
from itertools import product
if not __debug__:raise SystemExit('Run without -O')
c,x,L,M,P0=map(R,('0.41525','0.415312','0.233','0.242','0.32'))
def B(h,o=R(1)):
    return ((1-c)*o-h/2)**2+((1-2*c)*o)**2-(o-h)**2/2

def homogeneous(coeffs):
    i,j,k,l=coeffs
    def objective(t):
        H,b,a,u,P,d,o=t
        q=P-u
        p,v,w,y,z,cut,weightX,weightY,f=map(R,('.039','.018','.013','.038','.026','.074','2.25','4.2','.36'))
        Y1=H/4-b/4-((x-1)*o+u+H)
        Y2=(R(1,2)-c)*o-b/2-((x-1)*o+u+H)
        Q1=(H+b)/4-d
        Q2=(R(1,2)-c)*o+b/2-d
        yr=B(H,o)+R(5,4)*b*b+Y1**2+2*p*o*(2*[Y1,Y2][i]-p*o)
        yr+=o*v*(2*Q1-v*o)+2*w*o*(2*[Q1,Q2][j]-w*o)
        base=(c*c-2*c+R(1,2))*o*o+(2-3*c)*o*u+(c*o-3*u)*q+d*(d-q)
        gain=5*cut*o*(2*(d-a)-cut*o)/4
        G=5*((P+a)/2-d)
        A=(P+a)/4
        Z=(R(1,2)-c)*o+a/2
        t1=f*G/(2*weightX)
        t2=(1-f)*G/(4*weightX)
        gain+=weightX*(2*A*t1-t1*t1+4*[A,Z][k]*t2-2*t2*t2)
        b1=(P-a)/4-q+d
        b2=(R(1,2)-c)*o-a/2-q+d
        xr=B(P,o)+R(3,4)*a*a+y*o*(2*b1-y*o)+2*z*o*(2*[b1,b2][l]-z*o)
        return weightY*yr+weightX*xr+gain+base
    return objective

def schur(f,n,k):
    basis=[[R(i==j) for j in range(n)] for i in range(n)]
    diag=[f(v) for v in basis]
    A=[[(f([x+y for x,y in zip(a,b)])-diag[i]-diag[j])/2
        for j,b in enumerate(basis)] for i,a in enumerate(basis)]
    while k:
        pivot=A[0][0]
        assert pivot>0
        A=[[A[i][j]-A[i][0]*A[0][j]/pivot for i in range(1,len(A))]
            for j in range(1,len(A))]
        k-=1
    return A

def small(t,o):
    H,b,w=t
    if o==2:
        gap=2*H+(M-1)*w
        z=R(12,1000)*w
    else:
        gap=H+(x+L-1)*w
        z=R(35,1000)*w
    v=H/4-b/4-gap
    v2=(R(1,2)-c)*w-b/2-gap
    return B(H,w)+R(5,4)*b*b+v*v+4*z*(v if o==1 else v2)-2*z*z

for j in range(3):
    low=schur(lambda t:small(t,j),3,2)[0][0]
    assert low>0
    print('low',j,low)
points=[tuple(t)+(R(1),) for t in product((L,M),(P0,x),(0,x-L))]
results=[]
for key in product([0,1],repeat=4):
    q=schur(homogeneous(key),7,3)
    # Check all cross pairs of box vertices. The same convex weight vector
    # twice yields the desired lower bound inside the box.
    val=min(sum(row[j]*a[i]*b[j] for i,row in enumerate(q) for j in range(4))
            for a in points for b in points)
    assert val>0,(key,val)
    results.append(val)
    print(''.join(map(str,key)),val)
print('Minimum over branches',min(results),'number of bilinear comparisons',len(results)*len(points)**2)
assert (1-x)/2>R('.039')+R('.018')/2+R('.013')+(x+R('.12'))/8
assert B(x)>0 and B(1-x-M)+R(5,4)*R('.12')**2>0
assert 2-4*c-3*x+6*L>R('.46')
assert R('.46')+P0/2+L-R('.5')-R(7,140)>R('.25')
assert R('.25')+R('2.25')*((1-x)/2-R('.019')-R('.026'))>5*M/4
assert 2*M>x and 3*P0<5*L
print('PASS')
