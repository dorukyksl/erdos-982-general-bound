"""Birinci denetim. Homojen tamsayı işaretleri ve sekizli kutu taraması."""

def sabitler():
    t,c,x,u=10000,4141,4074,2380
    p=t-2*x
    s=u-p
    assert 3*c-t//2<t
    assert all(2*t*((2*n+4)//5)>=2*c*n-t for n in range(4,40))
    assert 2*c<t and 2*c>x and x>t//5
    assert 2*t-3*c-3*(x-p)>0 and 3*p>c and 4*(x-p)<t
    assert 10**7*((2*t-2*c-x)**2+4*(t-2*c)**2-2*(t-x)**2)==4*t*t*47>0
    assert 3*(t-2*c)**2>s*(4*c-2*x+s)
    assert 32*t*s>7*x*x
    assert 20*(32*t-7*x)**2>21*28*(128*c*t-64*x*t+7*x*x)
    assert x-s>2*(t-2*c)
    assert 4*(t-x)*40>40*x+t
    # q+D<=s için ortak paydada 4A,4B sayıları
    def a(d):return x-s-3*d
    def b(d):return 2*(t-2*c)-4*d
    assert min(25*a(s),25*b(s)//2)>a(0)+2*b(0)>0
    def y(d):
        return 25*(a(d)**2+b(d)**2)-(a(d)+2*b(d))**2-100*(s-d)*(4*c-2*x+s-d)
    assert s%2==0 and min(y(0),y(s),4*y(s//2)-y(0)-y(s))>0
    assert 2*t-4*c+8*u-5*x>0
    assert 40*(24*u-8*x-2*t)>7*t
    f=16*(c*c-2*c*t+t*t//2+(2*t-4*c)*u+4*u*u)-4*(5*u-c)**2
    assert f>5*max(0,3*x-5*u)**2
    print('I  | Tamsayı uç işaretleri ve Y polinomunun Bernstein katsayıları geçti.')

def kutular():
    S=10**4*2**24
    c,x,n=4141*S//10**4,4074*S//10**4,40
    p=S-2*x
    A=c*c-2*c*S+S*S//2
    def f(U,D):return 4*A+4*(2*S-3*c)*U+4*(c-3*U)*D-D*D
    top=[(0,0,0,S//4)]
    counts=[0]*5
    volume=0
    while top:
        e,l,z,r=top.pop()
        E=e+r;L=l+r;Z=z+r
        u=p+7*max(0,x//4-E-Z)**2//(2*S)
        w=u+e;h=w+l
        volume+=r**3
        if z>L or h>x:counts[0]+=1;continue
        L=min(L,x-w)
        D=min(x-u,E+L)
        # 16 n² S² ölçeğinde, n=40 sabit alt sınır.
        V=n*n*(4*f(w,L)+20*l*l-5*max(0,3*L-2*w)**2)+min(0,8*n*S*(8*w-4*L-S)-28*S*S)
        if V>0:counts[1]+=1;continue
        U=4*n*n*f(u,D)+min(0,8*n*S*(8*u+6*e-4*L-S)-48*S*S)
        g=max(4*u*z,min(2*u*l-max(0,L-2*z)**2,2*u*(l+z)-L*L+z*z))
        if U+20*n*n*g>0:counts[2]+=1;continue
        if U+40*n*n*u*l+5*V>0:counts[3]+=1;continue
        assert r>2 and r%2==0
        volume-=r**3
        r//=2;counts[4]+=1
        top.extend((ee,ll,zz,r) for ee in (e,e+r) for ll in (l,l+r) for zz in (z,z+r))
    assert volume==(S//4)**3 and sum(counts[:4])==7*counts[4]+1
    print('I  | Sekizli kutu sayıları',counts,'örtülen hacim 1/64')
    return volume*64==S**3
