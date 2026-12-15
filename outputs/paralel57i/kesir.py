"""İkinci denetim. Rasyonel ayıraç ve tek eksenli dallanma."""
from fractions import Fraction as Q
c,x,b=Q('0.4141'),Q('0.4074'),Q('0.238')
m=1-2*x
s=b-m
k=Q(7,2)

def sabitler():
    assert 3*c<Q(3,2)
    for n in range(4,40):
        assert not any(Q(2,5)*n<=j<c*n-Q(1,2) for j in range(n))
    # B'nin üstte kalan uygun kökü 2c-(1-2c)√6.
    assert 2*c>x>Q(1,5) and (6*(1-2*c)**2-(2*c-x)**2)/4==Q(47,10**7)>0
    assert 3*m>c and 2-3*c>3*(x-m) and 4*(x-m)<1
    assert Q(3,4)*(1-2*c)**2>s*(c-x/2+s/4)
    assert k*(x/4)**2<s
    assert Q(20,21)*(1-k*x/16)**2>k*(c-x/2+k*x*x/64)
    assert x-s>2*(1-2*c)
    assert (1-x)/2>x/8+Q(1,320)
    def y(d):
        a=(x-s-3*d)/4
        r=(1-2*c)/2-d
        delta=-(a/4+r/2)*Q(16,25)
        if 0<=d<=s:assert a+delta/4>0 and r+delta/2>0
        return Q(5,4)*delta*delta+(a+delta/4)**2+(r+delta/2)**2-(s-d)*(c-x/2+(s-d)/4)
    y(s)
    C=y(0)
    B=(y(1)-y(-1))/2
    A=y(1)-C-B
    assert A>0 and B*B<4*A*C
    a=(5*b-c)/2
    f=a*a+c*a-5*a*b+c*c-2*c+Q(1,2)+(2-4*c)*b+4*b*b
    assert f>Q(5,4)*max(0,Q(3,2)*(x-b)-b)**2
    assert 2-4*c+8*b>5*x
    assert (6*b-2*x-Q(1,2))*40>Q(7,4)
    print('II | Kesirli kök, ayıraç ve sonlu düzeltme işaretleri geçti.')

def f(u,d):
    h=u+d
    return -h*h/4+c*h-Q(5,2)*h*u+Q(11,4)*u*u+c*c-2*c+Q(1,2)+(2-4*c)*u

def hata(a,t):
    return min(0,a/40-t/1600)

def reddet(box):
    (e,E),(l,L),(z,Z)=box
    if z>L:return 0
    u=m+k*max(Q(0),x/4-E-Z)**2
    w=u+e
    if w+l>x:return 0
    L=min(L,x-w)
    # F0(w,l)+5l²/4 dışbükey ikinci derece, aralığa en yakın tepe noktası
    r=min(L,max(l,(3*w-c)/2))
    V=f(w,r)+Q(5,4)*(r*r-max(0,Q(3,2)*L-w)**2)+hata(6*w-2*(w+L)-Q(1,2),Q(7,4))
    if V>0:return 1
    U=f(u,min(x-u,E+L))+hata(5*w-2*(w+L)+u-Q(1,2),Q(3))
    if U+5*(V+u*l/2)>0:return 2
    # z'de artan, l'de içbükey iki ifade.
    def g(t):
        return min(u*t/2-max(0,t/2-z)**2,u*(t+z)/2-(t*t-z*z)/4)
    if U+5*max(u*z,min(g(l),g(L)))>0:return 3
    return 4

def kutular():
    side=Q(1,4)
    counts=[0]*5
    volume=Q(0)
    stack=[((Q(0),side),)*3]
    while stack:
        box=stack.pop()
        key=reddet(box)
        counts[key]+=1
        dx,dy,dz=[b-a for a,b in box]
        if key<4:
            volume+=dx*dy*dz
            continue
        i=max(range(3),key=lambda j:(dx,dy,dz)[j])
        lo,hi=box[i]
        mid=(lo+hi)/2
        assert hi-lo>Q(1,2**30)
        stack.extend(box[:i]+(I,)+box[i+1:] for I in ((lo,mid),(mid,hi)))
    assert volume==side**3 and sum(counts[:4])==counts[4]+1
    print('II | İkili kutu sayıları',counts,'örtülen hacim',volume)
    return volume==Q(1,64)
