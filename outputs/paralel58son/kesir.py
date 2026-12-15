"""İkinci denetim. Rasyonel ayıraç ve tek eksenli dallanma."""
from fractions import Fraction as Q
c,x=Q('0.41508'),Q('0.41414')
m=1-2*x
s=Q(1,20)


def sabitler():
    for n in range(3,35):
        assert (n==3 and c*n-Q(1,2)<1) or not any(Q(2,5)*n<=j<c*n-Q(1,2) for j in range(n))
    assert x<=c==Q('0.41508')
    assert (6*(1-2*c)**2-(2*c-x)**2)/4>0
    assert 3*m>c and 2-3*c>3*(x-m) and 4*(x-m)<1
    assert x-s>max(2*(1-2*c),Q(1,5)+Q(1,35))
    assert Q(3,4)*(1-2*c)**2>s*(c-x/2+s/4)
    h=Q(1,2)-c
    errD=Q(5,6)*x/8+Q(11,8)*h
    errN=x/8+h+Q(5,6)*x/8+Q(5,8)*h
    assert c-x/2>errD and 1-x>errN+c-x/2+s/2+Q(1,140)
    print("II | Kesirli kök ve iki sonlu düzeltme işareti geçti.")
def f(u,d):
    h=u+d
    return -h*h/4+c*h-Q(5,2)*h*u+Q(11,4)*u*u+c*c-2*c+Q(1,2)+(2-4*c)*u

def hata(a,t):
    return min(Q(0),a/35-t/1225)

from functools import lru_cache

@lru_cache(None)
def alt(p,e0,L):
    # Türev artandır. Kesim noktalarını sıralayıp türevin kökünü içeren parçayı bul.
    low,high=Q(0),s
    for _ in range(17):
        q=(low+high)/2
        a=(x-q)/4-p
        b=Q(1,2)-c-p
        h=x-c-q/2
        A=a+h
        B=b+h-A/6
        assert a>=b and A>=b+h
        def sat(d):
            return 20*d*d+max(Q(0),a+d)**2+2*max(Q(0),b+2*d)**2+Q(5,6)*max(Q(0),A+d)**2+Q(3,2)*max(Q(0),B+5*d/6)**2
        def der(d):
            return 20*d+max(Q(0),a+d)+4*max(Q(0),b+2*d)+Q(5,6)*max(Q(0),A+d)+Q(5,4)*max(Q(0),B+5*d/6)
        pts=sorted({Q(0),-a,-b/2,-A,-6*B/5})
        prev=pts[0]
        u=der(prev)
        assert u<=0
        if u==0:root=prev
        else:
            for d in pts[1:]:
                v=der(d)
                if v>=0:
                    root=(prev*v-d*u)/(v-u)
                    break
                prev,u=d,v
            else:raise AssertionError
        assert der(root)==0
        # En zayıf yönü, iki alt sınırın olası dört seçiminden hesapla.
        h=Q(1,2)-c
        def bound(a,b,v):
            return max(Q(0),v)**2/(2*(a*a+b*b))
        lowered=min(bound(1,1,(m+e0-L)/2),bound(1,1,2*h-q-L),
                    bound(2,1,h+m/2-L),bound(1,2,h+m/2-L))
        if sat(root)+lowered>q*(c-x/2+q/4):low=q
        else:high=q
    return low


from math import isqrt
h=Q(1,2);u=Q(1,35)
def R(t,a,l,d,b):
    first=3*(t+a+l)+t-h+2-3*c-3*d-5*l
    return min(Q(0),u*(first-u*b))
def upper(v):
    assert v>=0
    k=1<<31
    return Q(isqrt((v.numerator*k*k)//v.denominator)+1,k)
def test(box):
    (e,E),(l,L),(z,Z)=box
    if z>L:return 0
    a=m+alt(E+Z,e,L)
    w=a+e
    L=min(x-w,L)
    if l>L or z>L:return 0
    r=min(L,max(l,(3*w-c)/2))
    V=f(w,r)+5*(r**2-max(Q(0),3*L/2-w)**2)/4+R(w,0,L,L,Q(7,4))
    if V>0:return 1
    d=min(x-a,E+L)
    raw=4*(f(a,d)+R(a,e,L,d,3))
    j=max(Q(0),e+2*z-L) if z else Q(0)
    assert all(isinstance(a0,Q) for a0 in (raw,j,V,a,w))
    if raw+j*j+20*a*z>0:return 2
    base=raw+10*a*l
    t=min(L,upper(-4*V))
    if base+max(j,t-E)**2>5*t*t:return 3
    if 2*z-L>t:return 3
    if z==0 or E>a:return None
    # r<0. Kesişimli ve kesişimsiz iki doğrusal alt sınır.
    def conv(b,k):
        p=min(Z,max(z,-b/(2*k)))
        return p*(b+k*p)
    A=conv(2*a-3*L+2*e,1)
    if L>=2*z:
        s=min(t,L-2*z)
        if base+j*j+5*max(-s*s,min(Q(0),s*(2*e+2*z-L)),A+min(Q(0),s*(2*e-Z-L)),(-s*s+(max(j,s-E)**2-j*j)/Q(5)))<=0:return None
    # 0<=r<=z için gerçek uçları kullan.
    B=conv(2*a-2*L,2)
    left=max(Q(0),2*z-L)
    for cut in (3*z/5,z/3):
        if cut>left and base+max(j,cut-E)**2>5*cut**2:
            left=cut
    # r hareket ederken gerçek z sabit. İki uç sınırı da gereklidir.
    A=max(A,A+left*(z+l-2*E))
    if base+j*j+5*min(A,B)<=0:return None
    if t<z:return 4
    # Kalan aralıkta parça parça içbükey ikinci derece.
    def gap(y):
        return base+max(j,y-E)**2+5*(B-(y-z)**2)
    if min(gap(t),gap(z),gap(min(t,max(z,E+j))))>0:return 5
    # Son ek kısıt. Sabit e2 için içbükeylik, ardından e2 üzerinde enazlama.
    m0=max(Q(0),t-Z)
    def energy(b):
        return (t+e-2*b)**2+10*m0*b
    endpoint=energy(max(Q(0),(2*(t+e)-5*m0)/4))
    assert isinstance(endpoint,Q)
    if min(base+5*B,base+5*(B-(t-z)**2)+endpoint)>0:return 5
    return None
def solve():
    sabitler()
    start=((Q(0),Q(1,4)),)*3
    counts=[0]*7
    stack=[start]
    volume=Q(0)
    while stack:
        box=stack.pop()
        i=test(box)
        dx,dy,dz=[b-a for a,b in box]
        if i is not None:
            counts[i]+=1
            volume+=dx*dy*dz
            continue
        counts[-1]+=1
        k=max(range(3),key=lambda j:(dx,dy,dz)[j])
        a,b=box[k]
        assert b-a>Q(1,2**28),box
        mid=(a+b)/2
        stack.extend(box[:k]+(v,)+box[k+1:] for v in ((a,mid),(mid,b)))
    assert volume==Q(1,64) and sum(counts[:-1])==counts[-1]+1
    print('II | Kesirler, ikili bölme', counts, 'hacim',volume)
if __name__=='__main__':solve()
