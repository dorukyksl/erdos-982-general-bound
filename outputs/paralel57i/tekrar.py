"""İki bağımsız tam hesap. Python 3, standart kütüphane."""
from fractions import Fraction as Q
from itertools import product

def birinci():
    # Parametre aralıklarının uçları, doğrudan rasyonel karşılaştırma
    a,b=Q(1,50),Q(59,200)
    assert 4*b*b+9*b-3 > 0
    assert a*a/(1-a*a) < Q(1,100)
    assert Q(9,100)<Q(1,9) and Q(9,100)<Q(1,6)
    def f(u,k):
        return k*k*(1+u)/2+(Q(1,4)+k/2)*(1-u*u)-1
    vals=[f(t,k) for k,l,r in [(Q(49,50),0,a),(Q(41,50),a,b)] for t in (l,r)]
    assert min(vals)>0
    print('I  | Kesirli uç farkları', *vals)
    return vals

def ikinci():
    # u=t/200, k=z/50. Ölçek ayrı ortak paydadan.
    assert 4*59**2+9*59*200-3*200**2 > 0
    assert 101*4**2 < 200**2 and 9*9<100 and 6*9<100
    def kat(t,z):
        d=4*50**2*200**2
        n=2*z*z*(200+t)*200+(50+2*z)*50*(200**2-t*t)-d
        return Q(n,d)
    # Dışbükey birleşimin Bernstein katsayıları, orta değerle doğrudan çıkarılır
    vals=[]
    for z,l,r in [(49,0,4),(41,4,59)]:
        u,v,w=kat(l,z),kat(Q(l+r,2),z),kat(r,z)
        assert min(u,2*v-(u+w)/2,w)>0
        vals.extend((u,w))
    print('II | Tamsayı payda ve Bernstein uçları', *vals)
    return vals

def ilk_sayim(v,w,t,s,a,b,k,l):
    # Her sırasız karşı kirişi tek tek listeleyerek kayıp.
    toplam=v+w+t+s
    toplam+=sum(v+t-i if i<=k else i+a for i in range(1,v+1))
    toplam+=sum(w+s-j if j<=l else j+b for j in range(1,w+1))
    toplam+=sum(i>k and j>l for i,j in product(range(1,v+1),range(1,w+1)))
    return toplam

def ikinci_sayim(v,w,t,s,a,b,k,l):
    # Destek satırını aynı tabanda sabit tutan kapalı hesap.
    return (v+w+t+s)+(v+w)*(v+w+1)//2+v*a+w*b+k*(v+t-a-w-k-1)+l*(w+s-b-v-l-1)+k*l

if __name__=='__main__':
    if not __debug__: raise RuntimeError('Denetim için -O kapalı olmalı.')
    assert birinci()==ikinci()
    n=top=0
    for v,w,t,s in product(range(6),repeat=4):
        for a,b,k,l in product(range(t+1),range(6),range(v+1),range(w+1)):
            x=ilk_sayim(v,w,t,s,a,b,k,l)
            y=ikinci_sayim(v,w,t,s,a,b,k,l)
            assert x==y
            n+=1
            top+=x
    print('Açık ve kapalı kol hesabı',n,top)
    import kare, kesir
    kare.sabitler()
    kesir.sabitler()
    assert kare.kutular() and kesir.kutular()
    print('Her iki yöntem de c=4141/10000 için tüm kutuları eledi.')
