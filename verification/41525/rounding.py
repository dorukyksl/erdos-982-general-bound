"""Compare the two formulae only. The first changed integer is not a sharpness assertion."""
from fractions import Fraction as R
from math import ceil
if not __debug__:raise SystemExit('Run without -O')
first=None
for n in range(3,100001):
    a=ceil(R('0.41508')*n-R(1,2))
    b=ceil(R(1661,4000)*n-R(1,2))
    assert a==(41508*n+49999)//100000
    assert b==(1661*n+1999)//4000 and b>=a
    if b>a and first is None:first=(n,a,b,n//2)
    if n in [112,1000,10000,100000]:print(n,a,b,n//2)
assert first==(112,46,47,56)
print('first change',first,'PASS')
