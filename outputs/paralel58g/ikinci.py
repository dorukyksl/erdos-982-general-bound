"""Kesirli örneklerden katsayılar, Schur tümleyeni, kapalı toplam."""
from fractions import Fraction as Q
from itertools import product

def hesap():
    c,x,L,U=map(Q,['.41508','.41414','.235','.24'])
    def B(y):
        return ((2-2*c-y)**2+4*(1-2*c)**2-2*(1-y)**2)/4
    def F(h,u):
        # d=h-u, simetrik kesimden sonraki toplam.
        d=h-u
        return c*c-2*c+Q(1,2)+(2-3*c)*u+(c-3*u)*d+d*d
    def F0(u):
        return F((5*u-c)/2,u)
    gap=((4*L-2*x)**2-Q(5,4)*(3*x-5*L)**2)/4
    assert all(c*n-Q(1,2)<=Q(2,5)*n for n in range(3,34))
    assert B(x)>0 and 1-x>c and x<2*c
    assert 1-x-U>Q(1,5)
    assert 3*Q('.15')**2+4*B(1-x-U)>0 and 1-2*c>Q('.15')
    assert 5*Q('.112')**2+4*B(1-x-U)>0
    assert 4*(1-x-U)>3*x+Q('.112')
    assert 4*(1-x)>x+Q('.112')+8*(Q('.035')+Q('.011')/2+Q('.006'))
    assert 2-4*c+8*L>5*x and 2*L>x and 3*x>5*L
    assert min(F0(U),gap+F0(L))>0
    assert 34*(24*L-8*x-2-Q('.05'))>7
    out=[B(x),F0(U),gap+F0(L)]
    def min4(u,A,Z=None,C=None):
        def fn(h,d,w,y):
            H=w+(5*u-c)/2
            i=(H-u)/2+y
            z=u+h+x-1
            r=(h-d)/4-z
            s=(1-2*c-d)/2-z
            a=(h+d)/4-i
            b=(1-2*c+d)/2-i
            g=1-H-c-(h+d)/2+i-z
            Y=B(h)+5*d*d/4+r*r
            p=Q('.035') if C is None else Q('.029')
            Y+=4*p*[s,r][A]-2*p*p
            if C is None: return Y+w*w+y*y
            j=[Q('.05'),Q('.024')][C]
            return Y+2*Q('.011')*a-Q('.011')**2+4*Q('.006')*[a,b][Z]-2*Q('.006')**2+F(H,u)+y*y+j*[r,g][C]-j*j/2
        base=[Q(0)]*4
        def unit(i,sign=1):
            return [Q(sign*(i==k)) for k in range(4)]
        val=fn(*base)
        linear=[(fn(*unit(i))-fn(*unit(i,-1)))/2 for i in range(4)]
        M=[]
        for i in range(4):
            row=[]
            for j in range(4):
                e=[a+b for a,b in zip(unit(i),unit(j))]
                row.append((fn(*e)-fn(*unit(i))-fn(*unit(j))+val)/2)
            M.append(row+[linear[i]/2])
        M.append([b/2 for b in linear]+[val])
        for i in range(4):
            assert M[i][i]>0
            for j in range(i+1,5):
                for k in range(i+1,5):
                    M[j][k]-=M[j][i]*M[i][k]/M[i][i]
        return M[-1][-1]
    for A in range(2):
        v=min4(L,A)
        assert v>Q('.00028')
        out.append(v)
    for key in product(range(2),repeat=3):
        a,b,d=[min4(u,*key) for u in (L,(L+U)/2,U)]
        assert 2*b>a+d and min(a,d)>Q('.000021')
        out.append(min(a,d))
    return list(map(str,out))

def dis():
    def sum1(a,b):
        return (a+b)*max(0,b-a+1)//2
    n=p=g=h=0
    for m in range(-40,41):
        for T in range(41):
            for w in range(T+1):
                n+=1
                a,b=T//2+1,min(w,m)
                old=2*sum1(a,b)-T*max(0,b-a+1)
                a=max(0,m,T-m)+1
                new=sum1(a,w)+(m-T)*max(0,w-a+1)
                assert 8*(old+new)>=max(0,2*w-max(T,2*(T-m)))**2
                p+=old+new>0
                g+=old+new
                h+=new
    return n,p,g,h
