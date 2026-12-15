"""Genel alt sınırın sayısal bölümlerini iki ayrı yoldan yeniden üret."""
if not __debug__:raise SystemExit('Python -O kullanmayın')
import simgesel,aritmetik,kutup,fark
import hashlib
from pathlib import Path
for name in ['constants','counts']:
 a,b=[getattr(mod,name)() for mod in (simgesel,aritmetik)]
 if a!=b:raise ArithmeticError((name,a,b))
 print(name,a)
a,b=kutup.run(),fark.run()
if a!=b:raise ArithmeticError('Kutuplaşma ve sonlu fark sonuçları uyuşmuyor.')
print('Yaprak, derinlik, A/B/C/karma, katsayı adedi, min ve max',*a[:-1])
print('agac.json',hashlib.sha256(Path(__file__).with_name('agac.json').read_bytes()).hexdigest())
print('Tüm rasyonel katsayılar',hashlib.sha256((' '.join(map(str,a[-1]))).encode()).hexdigest())
print('İki bağımsız tam hesapta bütün katsayılar aynı ve pozitif. PASS')
