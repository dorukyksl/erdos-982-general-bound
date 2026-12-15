"""Reproduce the two exact box checks and verify the integer coefficient comparison."""
from fractions import Fraction
from decimal import Decimal
import tam,kesir
if not __debug__: raise SystemExit('Run without -O')
if __name__=='__main__':
    tam.sabitler()
    assert tam.kutular()
    kesir.solve()
    a=100*(Fraction(41488,100000)-Fraction(4141,10000))
    b=Decimal('41.488')-Decimal('41.41')
    assert a==b
    print('Coefficient difference in percentage points',a,b)
    print('Both exact box checks passed. PASS')
