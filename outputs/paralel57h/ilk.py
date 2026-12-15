"""Simgesel kaynak toplamları ve birim aralıklar."""
import sympy as sp

def sabitler():
    q=sp.Rational
    c,x,u0,p=map(q,['.414882','.412773','.23876','.0358'])
    a=1-x-u0
    n,H,U,D,e,L,M=sp.symbols('n H U D e L M')
    B=(1-c-H/2)**2+(1-2*c)**2-(1-H)**2/2
    assert sp.diff(B,H)==c-H/2
    assert 33*(c-q('.4'))<q('.5') and 3*c-q('.5')<1
    assert B.subs(H,x)>0 and B.subs(H,a)>-3*q('.14')**2/4
    assert 1-2*c>q('.14') and a>2*(1-2*c)
    R=a-3*H/4-e/4
    S=a+q('.5')-c-H-e/2
    assert R.subs({H:x,e:q('.14')})>q('.003887')
    assert (1-x)/2-a/8-p>q('.214')
    G=sp.expand(B+5*e**2/4+R**2+4*p*S-2*p**2)
    sol=sp.solve([sp.diff(G,H),sp.diff(G,e)],(H,e))
    y=G.subs(sol)
    assert y>0 and sp.expand(G.subs({H:sol[H]+L,e:sol[e]+M})-y-5*(L+3*M/5)**2/16-6*M**2/5)==0
    b=n*(1-H)
    u=U*n
    d=(H-U)*n
    inner=(u**2-d-1)/2+d**2/4
    first=3*u*b-5*u*(c*n-q('.5'))+5*inner-b+u+1
    second=d*(b-c*n)+((d/2+D*n)**2+(d/2-D*n)**2)/2
    third=(b-c*n)**2-q('.25')
    row=sp.expand(first+second+third-b*(b-1)/2)
    assert row.coeff(n)==-2*H-q('.5')+6*U and row.coeff(n,0)==-q('1.75')
    F=row.coeff(n,2)-D**2
    assert sp.expand(F-H**2-c*H+5*H*U-c**2+2*c-q('.5')-(2-4*c)*U-4*U**2)==0
    assert 34*(-2*x-q('.5')+6*u0)>q('1.75')
    assert x<2*u0 and 3*x>5*u0
    gap=(2*u0-x)**2-5*(3*x/2-5*u0/2)**2/4
    assert gap>q('.0035')
    slope=sp.diff(F,U).subs({H:x,U:u0})
    assert slope>0
    f=F.subs(U,u0)
    h0=sp.solve(sp.diff(f,H),H)[0]
    f0=f.subs(H,h0)
    assert f0>0 and sp.expand(f-f0-(H-h0)**2)==0
    return tuple(map(str,[B.subs(H,x),B.subs(H,a),sol[H],sol[e],y,gap,slope,h0,f0]))

def satirlar():
    count=active=gain1=gain2=full=0
    for t in range(51):
        for v in range(t+1):
            q=max(0,2*v-t)
            first=sum(max(0,2*i-t) for i in range(1,v+1))
            assert 4*first>=q*q
            for r in range(1,2*t+3):
                # r=2K-b. Birim aralıkta açık kenar ve merkez.
                charge=0
                for i in range(1,t+1):
                    left=max(t-i+1,i-1) if i<=v else t-i+1
                    right=max(t-i,i) if i<=v else t-i
                    edge=max(0,1+left+right-r)
                    assert edge>=max(0,2*left-r)
                    charge+=max(0,2*left-r)+max(0,2*right-r)
                # İkinci düzeyin bütün integralleri ikiyle ölçekli.
                A=t-r
                extra=max(0,A+q)**2+max(0,A-q)**2-2*max(0,A)**2
                assert extra>=min(q,max(0,A+q))**2
                assert 2*charge>=max(0,2*t-r)**2+extra
                count+=1
                active+=extra>0
                gain1+=first
                gain2+=extra
                full+=charge
    return count,active,gain1,gain2,full

def aralik():
    q=sp.Rational
    e,H,d=sp.symbols('e H d')
    c=q('.414')-e
    x=q('.40670')-q('6.9')*e
    u=q('.234')-q('4.7')*e
    a=q('.3429')-q('6.3')*e
    p=q('.037')
    B=lambda h:(1-c-h/2)**2+(1-2*c)**2-(1-h)**2/2
    R=a-3*H/4-d/4
    S=a+q('.5')-c-H-d/2
    F=lambda h,u:h*h+c*h-5*h*u+c*c-2*c+q('.5')+(2-4*c)*u+4*u*u
    assert sp.expand(1-x-u-a-q('.0164')-q('17.9')*e)==0
    polys=[B(x)-q('.000002'), B(a)+q('.0147'),R.subs({H:x,d:q('.14')})-q('.0006'),
           (1-x)/2-a/8-p-q('.21'),2*u-x-q('.056'),3*x-5*u-q('.05'),
           (2*u-x)**2-5*(3*x/2-5*u/2)**2/4-q('.002'),6*u-2*x-q('.561'),
           2-4*c+8*u-5*x-q('.18'), F((5*u-c)/2,u)-q('.00003')]
    for t,b,j,k in [(R,1271,2041,q(173759,120000000)-q(751,1250)*e),
                      (S,1493,2411,q(19,960000)+q(89,2500)*e)]:
        G=B(H)+5*d*d/4+R**2+4*p*t-2*p**2
        sol=sp.solve([sp.diff(G,H),sp.diff(G,d)],(H,d))
        assert sol[H]==q(b,4000)-14*e and sol[d]==q(j,60000)+4*e/5
        poly=sp.expand(G.subs(sol))
        assert poly==k-66*e**2/5
        polys.append(poly)
    out=[]
    for f in polys:
        assert sp.degree(f,e)<=2
        vals=[f.subs(e,0), f.subs(e,0)+q('.001')*sp.diff(f,e).subs(e,0), f.subs(e,q('.002'))]
        assert min(vals)>0,(f,vals)
        out.append(str(min(vals)))
    return tuple(out)
