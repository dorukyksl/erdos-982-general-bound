"""Tur 57j. Kesirli kirişler ve sütunlara dağıtılan uçların denetimi."""
from fractions import Fraction as Q
from itertools import combinations, product


# Fiziksel nokta (x,sqrt(3)*y)
def minus(p,q): return p[0]-q[0],p[1]-q[1]
def plus(p,q): return p[0]+q[0],p[1]+q[1]
def mul(a,p): return a*p[0],a*p[1]
def dot(p,q): return p[0]*q[0]+3*p[1]*q[1]
def dist(p,q): return dot(minus(p,q),minus(p,q))
def turn(p,q,r):
    a,b=minus(q,p)
    c,d=minus(r,p)
    return a*d-b*c
def refl(p): return (p[0]+3*p[1])/2,(p[0]-p[1])/2
def rot(p,a):
    c=(1-3*a*a)/(1+3*a*a)
    s=2*a/(1+3*a*a)
    return c*p[0]-3*s*p[1],s*p[0]+c*p[1]

X,Y,Z=(Q(0),Q(0)),(Q(1),Q(0)),(Q(1,2),Q(1,2))

def check(A,B):
    ps=[X,*A,Y,Z,*B[::-1]]
    assert all(turn(p,q,r)>0 for p,q,r in combinations(ps,3))
    assert all(dot(p,p)<=sum(p) for p in ps)
    assert all(dot(p,p)<Q(1,12) for p in A+B)
    rows={p:set() for p in A+B}
    for arm in [A,B]:
        for i,p in enumerate(arm):
            for q in [X]+arm[:i]:
                rows[p].add(dist(p,q))
            assert len(rows[p])==i+1
    small=last=move=0
    for i,y in enumerate(A):
        for j,p in enumerate(B):
            d=dist(y,p)
            if d<=max(dot(p,p),dot(y,y)):
                q,side=(p,A) if d<=dot(y,y) else (y,B)
                assert dot(q,q)<d
                seq=[dist(q,t) for t in side]
                m=seq.index(d)
                assert all(x<d for x in seq[:m]) and all(x>d for x in seq[m+1:])
                small+=1
            else:
                x1=all(dist(y,s)!=d for s in B[j+1:])
                x2=all(dist(p,s)!=d for s in A[i+1:])
                assert x1 or x2
                q=y if x1 else p
                last+=1
                move+=int(not x1 or not x2)
            assert d not in rows[q]
            rows[q].add(d)
    m=len(A)+len(B)+1
    assert sum(map(len,rows.values()))==m*(m-1)//2
    return small,last,move

def geometry():
    stats=[]
    # r_y=d olan karşı kiriş
    a=Q(1,5),-Q(1,200)
    b=mul(2*dot(a,refl(a))/dot(a,a),refl(a))
    arm=[(Q(1,10),-Q(1,300)),a,(Q(1,4),-Q(11,2000))]
    assert dist(a,b)==dot(a,a)
    stats.extend([check(arm,[b]),check([refl(b)],list(map(refl,arm)))])
    # Tur 45 örneklerinden karşı kol tekrarı
    for scale,w in [(Q(1),43),(Q(99,100),44)]:
        y=rot((Q(3,50),-Q(3,50)),Q(1,25))
        p=rot(mul(3*scale/50,(1,1)),Q(1,500))
        pp=rot((Q(13,200),Q(13,200)),Q(19,10000))
        e=Q(1),Q(w,1000)
        z=plus(y,mul(2*dot(e,minus(p,y))/dot(e,e),e))
        assert dist(p,y)==dist(p,z)
        stats.extend([check([y,z],[p,pp]),check([refl(p),refl(pp)],[refl(y),refl(z)])])
    print("Geometri, küçük uç / son temsilci / tekrar",list(map(sum,zip(*stats))))

def bounds():
    count=both=one=0
    for v1,v2,l1,l2,e1,e2 in product(range(8),repeat=6):
        if v1<v2: continue
        count+=1
        w1,w2=v1+e1,v2+e2
        t1,t2=w1+l1,w2+l2
        h=1+t1+t2
        u,w=1+v1+v2,1+w1+w2
        l=l1+l2
        # Her geçiş sonrası yalnız iki ucu da kalan karşı kirişleri say.
        def arm(t,v,k,l):
            return sum(t-i if i<=k else i+l for i in range(1,v+1))
        k=(v1-v2)//2
        U=2*(h-1)+4*(arm(t1,v1,k,l1)+arm(t2,v2,0,l2)+(v1-k)*v2)
        assert U>=2*(u*u+h-u-1)+4*(v1*l1+v2*l2+k*e1)+(v1-v2)**2-2*(v1-v2)
        k=max(l-1,0)//2
        a,b=min(k,w1),min(k,w2)
        W=2*(h-1)+4*(arm(t1,w1,a,0)+arm(t2,w2,b,0)+(w1-a)*(w2-b))
        J=(k-a)*max(0,l1-w2-1)+(k-b)*max(0,l2-w1-1)
        assert W>=2*(w*w-l-1)+l*l-4*J
        assert W==2*(w*w+l-1)+4*(k*(l-k-2)-(k-a)*(l1-w2-1)-(k-b)*(l2-w1-1)+(k-a)*(k-b))
        both+=a<k and b<k
        one+=(a<k)!=(b<k)
    print("Düzen / tek kısa / iki kısa",count,one,both)

def costs():
    # 57h'nin iki düşük dereceli polinomunu ayrı ayrı kaynak ifadeden
    # üç noktada sınamak her değişkende derece en çok iki olduğundan yeterlidir.
    c,x,u,p=map(Q,[".414882",".412773",".23876",".0358"])
    a=1-x-u
    def B(h): return (1-c-h/2)**2+(1-2*c)**2-(1-h)**2/2
    assert 0<B(x) and 0<-B(a)<Q(3,4)*Q(".14")**2
    assert a>2*(1-2*c)>2*Q(".14")
    assert a-3*x/4-Q(".14")/4>Q(".003887")
    assert (1-x)/2-a/8-p>Q(".214")
    for h,d in product([Q(0),Q(1),Q(-1)],repeat=2):
        r=a-3*h/4-d/4
        s=a+Q(1,2)-c-h-d/2
        g=B(h)+5*d*d/4+r*r+4*p*s-2*p*p
        l,m=h-Q(".377824"),d-Q(".039676")
        assert g==Q(".000001459864")+5*(l+3*m/5)**2/16+6*m*m/5
        b=1-h
        v=h-u
        f=u*(3*b-5*c)+5*(u*u/2+v*v/4)+v*(b-c)+v*v/4+(b-c)**2-b*b/2
        assert f==(h-Q(".389459"))**2+Q(".000001206363")
    assert (2*u-x)**2-5*(3*x/2-5*u/2)**2/4>Q(".0035")
    assert 2-4*c-5*x+8*u>0 and 34*(6*u-2*x-Q(1,2))>Q(7,4)
    print("57h iki kare açılımı ve uç işaretleri doğrulandı.")

if __name__=="__main__":
    geometry()
    bounds()
    costs()
