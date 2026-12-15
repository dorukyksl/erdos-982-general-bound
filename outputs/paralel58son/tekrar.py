"""Reproduce the two computations for the long case of 0.41508."""
if not __debug__:raise SystemExit('Run without -O')
import tam,kesir
from fractions import Fraction as Q
from decimal import Decimal as D
if __name__=='__main__':
    tam.sabitler()
    assert tam.kutular()
    kesir.solve()
    a=100*(Q('0.41508')-Q('0.4141'))
    b=D('41.508')-D('41.41')
    assert a==b
    print('Coefficient increase in percentage points over v1.0',a,b)
    print('PASS')
