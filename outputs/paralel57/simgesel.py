"""Formülleri ham dış bütçeden elde et. Yeni kesimlerin doğrudan hesabı."""
import sympy as sp
from itertools import product
def constants():
 z=sp.Rational
 c=z('0.4141');X=z('0.40738');u0=1-2*X; a=2-3*c; b=c*c-2*c+z(1,2);d=X-u0
 B=lambda h:(1-c-h/2)**2+(1-2*c)**2-(1-h)**2/2
 g=z(12,13);k=z('3.45')
 vals=[B(X),(1-X)/2-z('1.4')*(c-X/2),
       g-k*(c-X/2+g*X/8+(z('0.25')-g/16)*z('.052')),
       (1-X)/2-g*X/8-z('.55')*(c-X/2+g*X/8+(z('.25')-g/16)*z('.052')),
       z('.052')-k*(X/4)**2-z('.55')/36,
       a-3*d,4*u0-z('.5')-X+z('1.95')*(a-3*X/2)-z('1.75')/36,
       4*u0-z('.5')+z('1.95')*a-z('3.5')*d-z(3,36),
       (c-z('.411556'))*100]
 assert min(vals)>0
 assert 35*(c-z(2,5))<z(1,2) and 3*c-z(1,2)<1
 n,U,E,L,T,Q,H,S,D,F,m,e=sp.symbols('n U E L T Q H S D F m e')
 # İlk blok (S n kişi), onun dışındaki iki parçanın toplamı Dn, farkı Tn.
 size=n*S; rem=n*D; out=n-size-rem
 free=(size**2+rem-1)/2+F
 raw=(3*size*out-5*size*(c*n-z(1,2))+5*free-out+size+1
      +rem*(out-c*n)+(rem**2+n*n*T*T)/4
      +(out-c*n)**2-z(1,4)-out*(out-1)/2)
 direct=n*n*(b+a*S+(c-3*S)*D-D*D/4+T*T/4)+n*(4*S+3*D-z('.5'))-z(7,4)+5*F
 assert sp.expand(raw-direct)==0
 V=raw.subs({S:U+E,D:L,F:n**2*L**2/4-n*L-m*n*n/4})
 A=b+(a-3*L)*(U+E)+c*L+L**2+T**2/4-z(5,4)*m
 assert sp.expand(V-A*n*n-n*(4*U+4*E-2*L-z('.5'))+z(7,4))==0
 small=raw.subs({S:U,D:E+L,T:0,F:(n*U-1)*n*(L+Q)/2-(n*e+1)**2/4})
 C=b+c*(E+L)-(E+L)**2/4+(a-3*E-L/2+5*Q/2)*U-z(5,4)*e**2
 assert sp.expand(small-C*n*n-n*(4*U+3*E+L/2-z('.5')-5*(Q+e)/2)+3)==0
 # 3E−(1.95)3E≥−3.5E; Q≥0, T≤L.
 assert z('3')-3*z('1.95')>=z('-3.5')
 assert z('.5')-z('1.95')/2-z('2.5')>=z('-3.5')
 assert z('2.5')*z('1.95')-z('2.5')>=0
 return tuple(map(str,vals))
def counts():
 n=both=inc=loss=0
 for a,b,p,q in product(range(11),repeat=4):
  for s in range(p+1):
   x=max(0,p-q-s)
   j=max(0,(a-b)//2); k=max(0,(b-a)//2)
   # e_i=0, çünkü net kazanç e_i'lerde artar.
   up=sum(a+p-i for i in range(1,j+1))+sum(b+q-i for i in range(1,k+1))
   before=sum(i+p for i in range(1,j+1))+sum(i+q+x for i in range(1,k+1))
   lost=j*b+k*a-j*k
   tot=a*p+b*(q+x)+up-before-lost
   assert 4*tot>=2*(a+b)*(p+q+x)-(abs(p-q)+1)**2
   n+=1;inc+=tot;both+=int(x>0);loss+=lost
 return n,both,inc,loss
