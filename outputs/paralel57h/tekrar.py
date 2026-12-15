"""python3 -B outputs/paralel57h/tekrar.py"""
import ilk, ikinci
if not __debug__: raise SystemExit('Python -O kullanmayın.')
for name in ['sabitler','satirlar','aralik']:
    a=getattr(ilk,name)()
    b=getattr(ikinci,name)()
    if a!=b: raise ArithmeticError((name,a,b))
    print(name,a,flush=True)
print('Bağımsız yöntemlerin bütün çıktıları eşleşti. PASS')
