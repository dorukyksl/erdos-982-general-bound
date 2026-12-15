#!/usr/bin/env python3
"""İki tam aritmetik denetim. Çalıştırmak için python3 -B outputs/paralel57g/tekrar.py"""


def kotanjant():
    """Simgesel kotanjant hesabı ve ikinci derece ifadelerde uç işaretleri."""
    import sympy as sp

    a, b, t, s, h = sp.symbols("a b t s h", positive=True)
    number = sp.Rational
    bound = number(9, 100)
    end = number(209, 500)
    D = (1 + a*a)*(1 + b*b)
    sx, sy = 1/sp.sqrt(1 + a*a), 1/sp.sqrt(1 + b*b)
    cx, cy = a*sx, b*sy
    sz, cz = sx*cy + sy*cx, sx*sy - cx*cy

    def verify(e):
        assert sp.simplify(e) == 0, e

    def residual(cp, sp_, sr, cs):
        return sp.factor(D*(h*h*sr**2 + 2*h*sr*sp_*cs - cp**2))

    # D>0 ortak payda. a=t b ve s=b².
    y = residual(cy, sy, sz, cx)
    xz = residual(cx, sx, sz, cy)
    xy = residual(cx, sx, sy, cz)
    verify(D*(sy*sy - sz*sz) - (1 - 2*a*b - b*b))
    gap = 1 - (1 + 2*t)*s
    replace = {a: t*sp.sqrt(s), b: sp.sqrt(s)}
    A = sp.factor(4*y.subs(h, number(1, 2)).subs(replace)/s)
    B = sp.factor(xz.subs(replace)/s)
    C = sp.factor((xy - xz).subs(replace))
    Q = 10*t*t + 3*t - 3
    L = (1+2*t)*(h*h*(1+t) + 2*h) - 2*t*t
    verify((1+2*t)*A - (1+t)*Q - 4*t*t*gap)
    verify((1+2*t)*B - (1+t)*L - t*t*gap)
    verify(C - (h*h+2*h)*gap)
    assert Q.subs(t, end) > 0 and sp.diff(Q, t).is_positive
    N = sp.expand(10000*L.subs(h, bound))
    assert sp.diff(N, t, 2) < 0
    assert min(N.subs(t, 0), N.subs(t, end)) > 0
    # Sınır üçgeni. Q(t*)=0, gap=0 ve L(h*,t*)=0.
    ts = (sp.sqrt(129) - 3)/20
    us = (sp.sqrt(129) - 9)/8
    verify(Q.subs(t, ts))
    verify(ts/(1+ts) - us)
    verify(L.subs(t, ts)/(1+ts)**2 - ((1+us)*(h**2+2*h*(1-us))-2*us**2))
    qsmall = L.subs({t: ts, h: number(1, 12)})
    qlarge = L.subs({t: ts, h: bound})
    assert sp.simplify(qsmall).is_negative and sp.simplify(qlarge).is_positive
    print("I  | Kotanjant, tam simgesel özdeşlikler")
    print("   | Q =", Q, "   Q(209/500) =", Q.subs(t, end))
    print("   | N =", N, "   N(0) =", N.subs(t, 0), "   N(209/500) =", N.subs(t, end))
    print("   | Sınır üçgeninde 1/12 < h* < 9/100")


def kartezyen():
    """Ölçek |XY|=1. SymPy kullanmadan rasyonel polinom denetimi."""
    from fractions import Fraction as F

    # X=(0,0), Y=(1,0), Z=(p,q). V=|XZ|²≥1 ve A=|YZ|².
    # Satırlarda karesel uzaklıklar ile nokta çarpımları kullanılır.
    def raw(p, V, h):
        q2, A = V - p*p, V + 1 - 2*p
        # Üç kosinüs teoremi kalıntısı. Pozitif paydalar sırasıyla V,A,AV.
        yz = h*h*q2 + V*q2 + 2*h*q2*p - A*V
        xz = h*h*q2 + A*q2 + 2*h*q2*(1-p) - A*V
        xy = V*h*h*q2 + A*q2 + 2*h*q2*(V-p) - A*V
        return yz, xz, xy

    def ypoly(p):
        return 4*p*p + 9*p - 3

    def xpoly(p, h):
        return (1+p)*(h*h + 2*h*(1-p)) - 2*p*p

    # Her özdeşliğin (p,V,h) değişkenlerindeki ayrı dereceleri en çok
    # (4,2,2). 5×3×3 Kartezyen çarpımda eşitlik polinom eşitliğini ispatlar.
    count = 0
    for p in (F(i, 11) for i in range(1, 6)):
        for V in (F(1), F(5, 4), F(4, 3)):
            for h in (F(1, 12), F(1, 2), F(9, 100)):
                y, x, other = raw(p, V, h)
                assert y == V*(1-p)*((1+p)*(h*h+2*h*p)-(1-p)) + p*p*(V-1)*(h*h+2*h*p)
                assert 4*raw(p, V, F(1, 2))[0] == V*(1-p)*ypoly(p) + p*p*(V-1)*(1+4*p)
                assert x == (1-p)*xpoly(p, h) + (V-1)*(h*h+2*h*(1-p)-p*p)
                assert other-x == (V-p*p)*(V-1)*(h*h+2*h)
                assert 10000*xpoly(p, F(9, 100)) == 1881+81*p-21800*p*p
                count += 1
    end, target = F(59, 200), F(9, 100)
    assert ypoly(end) == F(31, 10000) > 0
    # 0<p<end olduğundan p²≤end·p.
    slope = 81-21800*end
    assert slope == -6350 and 1881+slope*end == F(31, 4) > 0
    coeff = target**2+2*target*(1-end)-end**2
    assert coeff > 0
    # Tam rasyonel kuşatma. ypoly artar. xpoly, p>0 için h=0.089...
    # çevresinde h ile artar. Aşağıdaki aralıkta p ile azalır.
    pl, pr = F("0.29472708645006"), F("0.29472708645007")
    hl, hr = F("0.08945417290013"), F("0.08945417290014")
    assert 0 < pl < pr < end and ypoly(pl) < 0 < ypoly(pr)
    assert F(1, 12) < hl < hr < target and hr*hr - 4*pl < 0
    assert xpoly(pl, hl) < 0 < xpoly(pr, hr)
    print("II | Kartezyen kenar ve yükseklik hesabı, yalnız kesirler")
    print("   | Polinom özdeşliklerini belirleyen ızgara boyutu =", count)
    print("   | Y uç işareti =", ypoly(end), "   X alt sınırı =", 1881+slope*end)
    print("   | X için V-1 katsayısı en az", coeff)
    print("   |", pl, "< u* <", pr)
    print("   |", hl, "< h* <", hr)


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Denetimler için -O seçeneğini kaldırın.")
    kotanjant()
    kartezyen()
    print("Her iki tam denetim geçti.")
