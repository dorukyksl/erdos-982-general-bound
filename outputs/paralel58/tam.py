from math import isqrt
"""Birinci denetim. Homojen tamsayı işaretleri ve sekizli kutu taraması."""

def sabitler():
    # 57h kısa dalı kapatır. Geri kalan oranlar T<=1/20 halinde gerekir.
    t,c,x,n=100000,41488,41276,35
    m=t-2*x
    v=t//20
    assert 2*c<t and c>=x and c<=41488
    assert all(2*t*((2*r+4)//5)>=2*c*r-t for r in range(4,n))
    assert 2*t-3*c-3*(x-m)>0 and 3*m>c and 4*(x-m)<t
    assert (2*t-2*c-x)**2+4*(t-2*c)**2-2*(t-x)**2>0
    assert x>v+t//5+t//n and x-v>2*(t-2*c)
    assert 3*(t-2*c)**2>v*(4*c-2*x+v)
    # D ve nu doğrusal hata payları, 96t ölçeği
    assert 96*c-48*x>10*x+66*(t-2*c)
    assert 96*(t-x)-96*c+48*x-48*v-24*(t//n+1)>22*x+78*(t-2*c)
    print("I  | Tamsayı uç işaretleri ve iki kesim kaybı geçti.")

def kutular():
    S=10**5*2**24
    c,x,n=41488*S//10**5,41276*S//10**5,35
    p=S-2*x
    A=c*c-2*c*S+S*S//2
    def f(U,D):return 4*A+4*(2*S-3*c)*U+4*(c-3*U)*D-D*D
    from functools import lru_cache
    @lru_cache(None)
    def alt(y):
        lo,hi=0,S//20
        b=2*S-4*c-4*y
        for _ in range(16):
            q=(lo+hi)//2
            a=x-q-4*y
            r=4*x-4*c-2*q
            cc=a+r
            dd=6*(b+r)-cc
            parts=[(h,j,w) for h,j,w in ((a,1,24),(b,2,48),(cc,1,20),(dd,5,1)) if h>0]
            while True:
                N=sum(w*h*j for h,j,w in parts)
                H=480+sum(w*j*j for h,j,w in parts)
                active=[(h,j,w) for h,j,w in parts if H*h>N*j]
                if len(active)==len(parts):break
                parts=active
            value=sum(w*h*h for h,j,w in parts)
            if (value-96*q*(4*c-2*x+q))*H>N*N:lo=q
            else:hi=q
        return lo
    # Bütün maliyetler 16 n² S² ölçeğinde, kutular alttan ve üstten kapalı.
    top=[(0,0,0,S//4)]
    counts=[0]*5
    volume=0
    while top:
        e,l,z,r=top.pop()
        volume+=r**3
        E=e+r;L=l+r;Z=z+r
        if z>L or p+e+l>x:counts[0]+=1;continue
        u=p+alt(E+Z)
        w=u+e
        if w+l>x:counts[0]+=1;continue
        L=min(L,x-w)
        if z>L:counts[0]+=1;continue
        D=min(x-u,E+L)
        V=n*n*(4*f(w,L)+20*l*l-5*max(0,3*L-2*w)**2)+min(0,8*n*S*(8*w-4*L-S)-28*S*S+16*n*S*(2*S-3*c-3*L))
        if V>0:counts[1]+=1;continue
        U=4*n*n*f(u,D)+min(0,8*n*S*(8*u+6*e-4*L-S)-48*S*S+16*n*S*(2*S-3*c-3*D))
        J=max(0,e+2*z-L) if z else 0
        T=min(L,isqrt(-V)//(2*n)+1)
        def term(t):
            return U+4*n*n*max(J,t-E)**2+20*n*n*(2*u*l-t*t)
        if term(T)>0 or U+4*n*n*J*J+80*n*n*u*z>0:counts[2]+=1;continue
        Tn=min(T,max(0,L-2*z))
        neg=term(Tn)
        pos=term(T)
        if z>0 and E<=u:
            dd=2*u-3*L+2*e+z
            rbase=(z if dd>0 else Z)*dd
            cc=2*u-2*L+2*z
            entry=(z if cc>0 else Z)*cc
            base=U+4*n*n*J*J+40*n*n*u*l
            neg=max(neg,base+20*n*n*max(min(0,Tn*(2*e+2*z-L)),rbase+min(0,Tn*(2*e-Z-L))))
            z0=base+20*n*n*rbase
            tail=base+20*n*n*entry
            end1=tail-20*n*n*max(0,T-z)**2
            end2=min(tail+4*n*n*(max(0,z-E)**2-J**2),end1+4*n*n*(max(0,T-E)**2-J**2))
            end3=min(tail-4*n*n*J*J,end1+n*n*(4*((T+e)**2-J**2)-max(0,2*(T+e)-5*max(0,T-Z))**2))
            pos=max(pos,min(z0,max(end1,end2,end3,tail if T<z else end1)))
        if (neg>0 or L<2*z) and pos>0:counts[3]+=1;continue
        assert r>2 and r%2==0,(e/S,l/S,z/S,r/S)
        volume-=r**3
        r//=2;counts[4]+=1
        top.extend((ee,ll,zz,r) for ee in (e,e+r) for ll in (l,l+r) for zz in (z,z+r))
    assert volume==(S//4)**3 and sum(counts[:4])==7*counts[4]+1
    print('I | Tamsayı, sekizli bölme',counts,'hacim 1/64')
    return volume*64==S**3
if __name__=='__main__':sabitler();assert kutular()
