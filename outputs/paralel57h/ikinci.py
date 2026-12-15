"""Kesirlerle katsayı bulma, aritmetik diziler ve parçalı integral."""
from fractions import Fraction as Q

def sabitler():
    c,x,u,p=map(lambda k:Q(k,10**6),[414882,412773,238760,35800])
    a=1-x-u
    assert all(max(1,Q(2*n,5))>=c*n-Q(1,2) for n in range(3,34))
    def B(h):
        b=1-h
        return (b-c+h/2)**2+(b-2*c+h)**2-b*b/2
    assert B(x)>0>B(a)>-Q(3,4)*Q(14,100)**2
    assert a>2-4*c>Q(28,100)
    assert a-Q(3,4)*x-Q(14,400)>Q(3887,10**6)
    assert Q(1,2)*(1-x)-a/8-p>Q(214,1000)
    def g(h,d):
        t=(h-d)/2
        w=t/2-h+a
        k=(1-h-2*c+t)/2
        return B(h)+Q(5,4)*d*d+w*w+2*p*(2*(w+k)-p)
    zero=Q(0)
    one=Q(1)
    g0=g(zero,zero)
    h1=(g(one,zero)-g(-one,zero))/2
    h2=g(one,zero)-h1-g0
    d1=(g(zero,one)-g(zero,-one))/2
    d2=g(zero,one)-d1-g0
    hd=g(one,one)-g(one,zero)-g(zero,one)+g0
    det=4*h2*d2-hd*hd
    assert h2>0 and det>0
    h=(hd*d1-2*d2*h1)/det
    d=(hd*h1-2*h2*d1)/det
    y=g0+(h*h1+d*d1)/2
    assert y>0 and y==g(h,d)
    def f(h,u):
        # İki eş boylu çift yakın kol, homojen terim.
        b=1-h
        d=h-u
        return u*(3*b-5*c)+Q(5,2)*u*u+Q(3,2)*d*d+d*(b-c)+(b-c)**2-b*b/2
    h0=(f(-one,u)-f(one,u))/4
    f0=f(zero,u)-h0*h0
    assert f0>0 and f0==f(h0,u)
    slope=(f(x,u+one)-f(x,u-one))/2
    left=u-(x-u)
    right=Q(3,2)*(x-u)-u
    gap=left*left-5*(right/2)**2
    assert slope>0 and left>0 and right>0 and gap>Q(35,10000)
    assert (6*u-2*x)*34>Q(75,4)
    return tuple(map(str,[B(x),B(a),h,d,y,gap,slope,h0,f0]))

def satirlar():
    count=active=gain1=gain2=full=0
    for r in range(1,103):
        def linear(l,h):
            l=max(l,r//2+1)
            return max(0,h-l+1)*(h+l-r)
        for t in range((r-1)//2,51):
            m=t//2
            def protected(l,h):
                return linear(t-min(h,m),t-l)+linear(max(l,m+1),h)
            for v in range(t,-1,-1):
                first=(max(0,2*v-t)+1)**2//4
                charge=protected(0,v-1)+protected(1,v)+linear(1,t-v)+linear(0,t-v-1)
                # Dönüm noktalarında integral. İkinci düzeyde çarpan iki.
                q=max(0,2*v-t)
                a=t-r
                if a>=q:extra=2*q*q
                elif a>0:extra=q*q+2*a*q-a*a
                elif a>-q:extra=(q+a)**2
                else:extra=0
                assert 2*charge-extra>=max(2*t-r,0)**2
                count+=1
                active+=extra>0
                gain1+=first
                gain2+=extra
                full+=charge
    return count,active,gain1,gain2,full

def aralik():
    def deger(e):
        c=Q(414,1000)-e
        x=Q(4067,10000)-Q(69,10)*e
        u=Q(234,1000)-Q(47,10)*e
        a=Q(3429,10000)-Q(63,10)*e
        p=Q(37,1000)
        assert 1-x-u-a==Q(164,10000)+Q(179,10)*e
        def B(h):
            b=1-h
            return (b-c+h/2)**2+(b-2*c+h)**2-b*b/2
        def f(h):
            b=1-h
            return u*(3*b-5*c)+Q(5,2)*u*u+Q(3,2)*(h-u)**2+(h-u)*(b-c)+(b-c)**2-b*b/2
        zero,one=Q(0),Q(1)
        h0=(f(-one)-f(one))/4
        m=u-(x-u)
        w=Q(3,2)*(x-u)-u
        result=[B(x)-Q(2,10**6), B(a)+Q(147,10**4),a-3*x/4-Q(14,400)-Q(6,10000),
                (1-x)/2-a/8-p-Q(21,100),m-Q(56,1000),2*w-Q(5,100),
                m*m-5*(w/2)**2-Q(2,1000),6*u-2*x-Q(561,1000),
                2-4*c+8*u-5*x-Q(18,100),f(zero)-h0*h0-Q(3,10**5)]
        for flag in [0,1]:
            def g(h,d):
                t=(h-d)/2
                w=t/2-h+a
                k=(1-h-2*c+t)/2
                return B(h)+Q(5,4)*d*d+w*w+2*p*(2*(w+k*flag)-p)
            g0=g(zero,zero)
            h1=(g(one,zero)-g(-one,zero))/2
            h2=g(one,zero)-h1-g0
            d1=(g(zero,one)-g(zero,-one))/2
            d2=g(zero,one)-d1-g0
            hd=g(one,one)-g(one,zero)-g(zero,one)+g0
            det=4*h2*d2-hd*hd
            assert h2>0 and det>0
            h=(hd*d1-2*d2*h1)/det
            d=(hd*h1-2*h2*d1)/det
            result.append(g0+(h*h1+d*d1)/2)
        return result
    out=[]
    for x,y,z in zip(*(deger(Q(i,1000)) for i in range(3))):
        assert min(x,2*y-(x+z)/2,z)>0
        out.append(str(min(x,2*y-(x+z)/2,z)))
    return tuple(out)
