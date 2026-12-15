"""Ayrı hesap. Ortak kesirler ve tamsayı kesimleri."""
from fractions import Fraction as R
from itertools import product
def constants():
 c=R(4141,10000); x=R(20369,50000)
 k=R(69,20);u=R(4631,25000);a=R(7577,10000);gap=R(11107,50000)
 assert u==1-2*x and x-u==gap and a==2-3*c
 B=5*c*c-6*c+R(3,2)+x*(c-x/4)
 base=c-5*x/13+R(5,26)*R(13,250)
 coeff=R(1,2)-8*x/13
 v=[B,R(1,2)+x/5-7*c/5, R(12,13)-k*base, coeff-base*R(11,20),
    R(13,250)-k*x*x/16-R(11,720),a-3*gap,
    4*u-R(1,2)-x+39*(a-3*x/2)/20-R(7,144),
    4*u-R(1,2)+39*a/20-7*gap/2-R(1,12), R(414100-411556,10000)]
 assert min(v)>0
 # Kutu toplamını işaretli ham hesapla karşılaştır, bağımsız nokta interpolasyonu.
 for N,i,j,p,t,Q in product([36,83,151],[3,9],[0,2],[0,4],[0,3],[0,1]):
  F=N-i-j-p
  base=3*i*F-5*i*(N*c-R(1,2))+5*(R(i*i+j+p-1,2)+R((i-1)*(p+Q),2)-R((t+1)**2,4))
  actual=base-F+i+1+(j+p)*(F-N*c)+R((j+p)**2,4)+(F-N*c)**2-R(1,4)-R(F*(F-1),2)
  target=(c*c-2*c+R(1,2))*N*N+c*N*(j+p)-R((j+p)**2,4)+(a*N-3*j-R(p,2)+R(5*Q,2))*i-R(5*t*t,4)
  assert actual==target+4*i+3*j+R(p-N-5*(Q+t),2)-3
 return tuple(map(str,v))
def counts():
 N=I=U=G=0
 for z in range(-10,11):
  for j in range(11-abs(z)):
   a,b=j+max(z,0),j+max(-z,0)
   k=abs(z)//2
   for p in range(11):
    for q in range(11):
     for extra in range(max(p-q,0)+1):
      ways=1 if extra else min(p,q)+1
      v=a*p+b*(q+extra)+k*(abs(z)-k-1-(extra if b>a else 0))
      assert 2*(a+b)*(p+q+extra)-4*v<= (abs(p-q)+1)**2
      N+=ways; I+=ways*(extra!=0); U+=ways*v; G+=ways*k*min(a,b)
 return N,I,U,G
