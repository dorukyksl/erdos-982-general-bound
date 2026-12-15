if not __debug__:raise SystemExit('Run without -O')
import ilk, ikinci
a,b=ilk.hesap(),ikinci.hesap()
assert a==b
print('B(x), F0(.24), F0(.235)+gap',*a[:3])
print('U <= .235',*a[3:5])
print('S/R, Q/T, R/J sırasıyla alt sınırlar',*a[5:])
c,d=ilk.dis(),ikinci.dis()
assert c==d
print('dış satırlar, pozitif durum, toplam, yeni toplam',*c)
print('İki tam aritmetik eşleşti.')
