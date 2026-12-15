"""Simgesel kare tamamlama ve doğrudan satır toplamı."""
import sympy as sp

def hesap():
    f=sp.Rational
    c,x,lo,hi=map(f,['.41508','.41414','.235','.24'])
    H,d,P,U,D,E=sp.symbols('H d P U D E')
    B=lambda h:(1-c-h/2)**2+(1-2*c)**2-(1-h)**2/2
    assert sp.diff(B(H),H)==c-H/2 and B(x)>0
    assert 33*(c-f('.4'))<f('.5') and 3*c-f('.5')<1
    assert 1-x>c and 1-x-hi>f('.2')
    assert B(1-x-hi)>-3*f('.15')**2/4 and f('.15')<1-2*c
    assert B(1-x-hi)>-5*f('.112')**2/4
    assert 1-x-hi-3*x/4-f('.112')/4>0
    assert (1-x)/2-(x+f('.112'))/8-f('.035')-f('.011')/2-f('.006')>0
    F=P**2+c*P-5*P*U+c**2-2*c+f('.5')+(2-4*c)*U+4*U**2
    F0=sp.expand(F.subs(P,(5*U-c)/2))
    assert sp.expand(F-F0-(P-(5*U-c)/2)**2)==0
    assert sp.diff(F,U).subs({P:x,U:lo})>0
    gap=(2*lo-x)**2-5*(3*x/2-5*lo/2)**2/4
    assert x<2*lo and 3*x>5*lo and gap+F0.subs(U,lo)>0
    assert F0.subs(U,hi)>0
    assert 6*lo-2*x-f('.5')-f('1.75')/34>f('.05')/4
    out=[B(x),F0.subs(U,hi),gap+F0.subs(U,lo)]
    R=1-x-U-3*H/4-d/4
    S=1-x-U+f('.5')-c-H-d/2
    Q=(H+d)/4-(P-U)/2-D
    T=f('.5')-c+d/2-(P-U)/2-D
    J=2-x-P/2-c-3*H/2-d/2-3*U/2+D
    def mini(poly,vs):
        sol=sp.solve([sp.diff(poly,v) for v in vs],vs,dict=True)[0]
        m=sp.expand(poly.subs(sol))
        rem=sp.expand(poly.subs({v:v+sol[v] for v in vs},simultaneous=True)-m)
        need=5*(H+3*d/5)**2/16+6*d**2/5
        if E in vs:
            need+=E**2+D**2
        assert sp.expand(rem-need)==0
        return m
    Y=B(H)+5*d*d/4+R**2
    for A in [S,R]:
        p=f('.035')
        m=mini((Y+4*p*A-2*p*p).subs(U,lo),[H,d])
        assert m>f('.00028')
        out.append(m)
    for A in [S,R]:
        for Z in [Q,T]:
            for C,j in [(R,f('.05')),(J,f('.024'))]:
                p,r,t=map(f,['.029','.011','.006'])
                a=Y+4*p*A-2*p*p+2*r*Q-r*r+4*t*Z-2*t*t+F+D**2+j*C-j*j/2
                m=mini(a.subs(P,E+(5*U-c)/2),[H,d,E,D])
                assert sp.degree(m,U)==2 and sp.diff(m,U,2)<0
                low=min(m.subs(U,lo),m.subs(U,hi))
                assert low>f('.000021')
                out.append(low)
    return list(map(str,out))

def dis():
    count=pos=val=extra=0
    for T in range(41):
        for w in range(T+1):
            for m in range(-40,41):
                count+=1
                gain=0
                for i in range(1,w+1):
                    a=max(0,m-i+max(0,2*i-T))-max(0,m-i)
                    assert a==max(0,min(2*i-T,i+m-T))
                    gain+=a
                    if i>m: extra+=a
                assert 8*gain>=max(0,min(2*w-T,2*(w+m-T)))**2
                pos+=gain>0
                val+=gain
    return count,pos,val,extra
