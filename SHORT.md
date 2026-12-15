# The short case at coefficient 0.41508

**Conditional result.** Use the acute contact triangle $X\ge Y\ge Z$ and the altitudes $b_X,b_Y,b_Z$ from [PROOF.md, §1](PROOF.md). Suppose every vertex exclusive to $Y$ on the arc $YZ$ is at distance strictly less than $b_Y/2$ from $Y$. Then

$$
K\ge\left\lceil0.41508n-\frac12\right\rceil .
$$

Only the stated direction of the hypothesis is used. The idea is to count extra equalities at some vertices outside the near set of $X$. They are exclusive to $Y$, and their short backward distances restrict which distances can occur farther along the outside list.

## 1. Notation and preliminary bounds

Write P(2), P(3), etc. for the numbered equations in [PROOF.md](PROOF.md). All decimals are exact. Put

$$
c=0.41508,\qquad x=0.41414,\qquad L=0.235,\qquad M=0.24,\qquad \nu=1/n.
$$

The result is immediate for $n=3$. For $4\le n\le33$ use [the bound $K\ge2n/5$](BASE.md) and $33(c-2/5)<1/2$. Suppose henceforth that $n\ge34$ and $2n/5\le K<cn-1/2$.

Let $P=H_X$, $H=H_Y$ and $H_Z$ denote the fractions near the three supports, and $U$ the fraction exclusive to $X$. Include each support in its own near and exclusive sets. In this note $d_1,d_2,z$ are **fractions** near both endpoints of $XY,XZ,YZ$, respectively. Every vertex is near one or two supports, so

$$
d_1+d_2=P-U,\qquad D=(d_1-d_2)/2,\qquad
d_1=(P-U)/2+D,\qquad U=1-H-H_Z+z .
$$

All three near fractions are less than $x$. Indeed let

$$
B(a)=(1-c-a/2)^2+(1-2c)^2-(1-a)^2/2.
$$

Each fraction $a$ satisfies $a\le(2K+1)/n<2c$. If $a\ge x$, the outside count is less than $2K$, so P(4) implies $B(a)\le0$. But $B'(a)=c-a/2>0$ on this range and $B(x)=0.0000002783>0$. In particular the outside count for each support exceeds $cn$.

## 2. Two initial segments at Y

Let $t,t'$ count the vertices near $Y$ on $YX,YZ$, respectively, excluding $Y$. Write $\delta=(t-t')/n$. Temporarily assume $U\le M$. Then $H>1-x-M>1/5$, so the outside count at $Y$ is less than $2K$. We have

$$
0\ge B(H)+(1-H)\nu/2+3\delta^2/4
$$

by P(4). Since $B(1-x-M)=-0.0153681841>-3(0.15)^2/4$, we get $|\delta|<0.15<1-2c$. P(4) now allows the coefficient $5/4$ in place of $3/4$, giving $|\delta|<0.112$.

The two arms start with $v=t-nd_1$ and $w=t'-nz$ vertices exclusive to $Y$. All these vertices are strictly within radius $b_Y/2$. For the $YZ$ arm this is the hypothesis. For the $YX$ arm it follows from the last calculation in [PROOF.md, §5.2](PROOF.md), whose argument on $YX$ is independent of the radius assumption on $YZ$. Explicitly, in the scale $|XY|=1$, an exclusive vertex on $YX$ has radius $r$ satisfying

$$
1\ge r^2+\sin^2Y+2r\sin Y\cos Y,\qquad
r\le\frac{\cos Y}{\sqrt{1+\sin^2Y}+\sin Y}<\frac{\sin X}{2}=\frac{b_Y}{2}.
$$

Apply P(5) on both arms. Their extra rows and open edges are disjoint, and the common support contributes no extra term. On an arm with $a$ near vertices and $a_0$ initial exclusive vertices, the gain is at least

$$
V^2+2\min\{V,(I_0+V)_+\}^2,\qquad
V=(a_0-a/2)_+/n,\qquad I_0=(n(1-H)-2K+a)/(2n).
$$

For $U\le u\le M$ put

$$
\begin{aligned}
R(u)&=1-x-u-3H/4-\delta/4,& S(u)&=1-x-u+1/2-c-H-\delta/2,\\
Q&=(H+\delta)/4-d_1,& T&=1/2-c+\delta/2-d_1.
\end{aligned}
$$

On $YZ$ we have $V\ge R(u)-\nu/4$ and $I_0+V\ge S(u)$, using $z\le u+H+x-1$ and $t'/n=(H-\delta-\nu)/2$. In fact $I_0+V\ge(n(1-H)-2K+2t')/(2n)-z$. On $YX$ the corresponding bounds are $Q-\nu/4$ and $T$. Also

$$
0<1-x-M-3x/4-0.112/4<R(u)\le(x+0.112)/4 ,
$$

where the upper bound uses $1-x-u<H$.

Let $A=\min(R(u),S(u))$ and $Z'=\min(Q,T)$. For any $0\le p\le0.035$, $0\le r\le0.011$, $0\le t_0\le0.006$, the two gains imply

$$
\begin{aligned}
0>\mathcal Y(u)={}&B(H)+5\delta^2/4+R(u)^2+4pA-2p^2\\
&+2rQ-r^2+4t_0 Z'-2t_0^2 .
\end{aligned}
\tag{K1}
$$

Indeed the two gains together are at least

$$
(R(u)-\nu/4)_+^2+2(A-\nu/4)_+^2+(Q-\nu/4)_+^2+2(Z'-\nu/4)_+^2 .
$$

Use $y_+^2\ge2ay-a^2$ for $a\ge0$ on the last three squares with $a=p,r,t_0$, respectively. For the first square use $(R(u)-\nu/4)_+^2\ge R(u)^2-R(u)\nu/2$. Removing the shifts by $\nu/4$ costs at most

$$
\nu[(x+0.112)/8+p+r/2+t_0]<(1-H)\nu/2 .
$$

If $U\le L$, take $u=L$, $p=0.035$, $r=t_0=0$. The unrestricted minima of $\mathcal Y(L)$ over $H,\delta$ for $A=S(L),R(L)$, respectively, are

$$
\frac{356613}{1250000000},\qquad \frac{467779}{234375000}.
$$

Both follow from the square completion in §5 below with only $H,\delta$ present. This contradicts (K1). We conclude $U>L$, which also holds if the temporary assumption $U\le M$ fails.

## 3. The exclusive block at X

Since $P<x<2L<2U$, the number $n(P-U)$ of near vertices outside the exclusive block is less than the block size $nU$. Thus P(7) and P(9) give

$$
0\ge F(P,U)+D^2-5J/n^2+(6U-2P-1/2)\nu-7\nu^2/4,
\tag{K2}
$$

where $J$ is the loss from a shortened cut in P(7), and

$$
F(P,U)=P^2+cP-5PU+c^2-2c+1/2+(2-4c)U+4U^2 .
$$

The last two terms of (K2) together exceed $0.05\nu/4$, since $6L-2x-1/2-7/(4\cdot34)>0.05/4$. For fixed $P<x$ the function $F(P,U)$ increases for $U\ge L$ because $2-4c+8L-5x>0$. Define $F_0(u)=F((5u-c)/2,u)$, the unrestricted minimum in $P$.

Let $v_1,v_2$ count the vertices exclusive to $X$ on $XY,XZ$, respectively, excluding $X$. Suppose $J>0$ and the first arm is shortened. Then $v_1<n(P-U)/2$ and $nd_1>v_2+1=nU-v_1$ by the loss formula in P(7). Hence $|D|>2U-P$. The same bound holds when the second arm is shortened. With $J/n^2\le(3P/2-5U/2)_+^2/4$, this gives

$$
F(P,U)+D^2-5J/n^2
\ge F_0(L)+(2L-x)^2-\frac54(3x/2-5L/2)^2
=0.000186489275>0 .
$$

Thus $J=0$. Since $F_0(M)=0.0000297548>0$, monotonicity at fixed $P$ now excludes $U\ge M$. We have proved $L<U<M$, so (K1) applies with $u=U$.

## 4. Extra equalities at outside vertices

List the $b=n(1-P)$ outside targets of $X$ consecutively, starting on $XY$ and proceeding through $Y$ toward $Z$. Before $Y$ the list contains exactly the $v$ vertices exclusive to $Y$ on $XY$, by coverage of that arc. The first $w$ intermediate vertices on $YZ$ are exclusive to $Y$, so the $i$th of these has list index $j=v+1+i$.

At this vertex, the original outside count in [PROOF.md, §2](PROOF.md) used at least $(b-j-K)_+$ equal pairs among the later targets. Its $i$ backward distances along $YZ$ up to and including $Y$ are distinct. Their maximum is the distance to $Y$, strictly less than $b_Y/2$ by the short-case hypothesis. Every distance to a vertex outside for $Y$ exceeds $b_Y/2$ by the triangle inequality. Among later targets only the next $t'-i$ vertices are near $Y$. Thus at least $(2i-t')_+$ backward lengths are absent from the later targets. Those targets use at most $K-(2i-t')_+$ distinct distances.

Put $m=b-K-v-1$. The increase over the old lower bound at this row is

$$
(m-i+(2i-t')_+)_+-(m-i)_+
=\big(\min(2i-t',i+m-t')\big)_+ .
$$

This can be positive even for $i>m$. We have strengthened a count at the same observer, using pairs of later targets only. Their bisectors meet the open path containing the near vertices of $X$ at this observer. The earlier-target count at the same observer is disjoint, and no other observer or open edge can use that intersection.

Each increase is at least $(i-\max(t'/2,t'-m))_+$. Summing from $1$ to $w$ and using the right-endpoint integral bound gives at least

$$
\frac12\big(\min(w-t'/2,w+m-t')\big)_+^2
$$

additional pairs. Write $R=R(U)$ and $S=S(U)$. We have $w-t'/2\ge nR-1/4$. The other argument satisfies

$$
w+m-t'=b-K-v-1-nz>nI,\qquad
I=2-x-P/2-c-3H/2-\delta/2-3U/2+D .
$$

Indeed $v/n=(H+\delta-\nu)/2-d_1$, $d_1=(P-U)/2+D$ and $z\le U+H+x-1$. The two half-unit corrections from $v$ and $K$ cancel the $-1$.

Let $C=\min(R,I)$. Choose $j_0=0.05$ for $C=R$ and $j_0=0.024$ for $C=I$, taking either choice in a tie. After division by $n^2$ the extra count is at least

$$
\frac12(C-\nu/4)_+^2\ge j_0C-j_0^2/2-j_0\nu/4.
$$

It adds to the right side of (K2), since that equation used the original outside count. The positive remainder in §3 exceeds $j_0\nu/4$. We obtain

$$
0> F(P,U)+D^2+j_0 C-j_0^2/2 .
\tag{K3}
$$

## 5. Exact square completions

In (K1) take $u=U$, $p=0.029$, $r=0.011$ and $t_0=0.006$. Add the two necessary inequalities (K1) and (K3), each derived from its own support. Substitute $P=E+(5U-c)/2$. For each of the eight choices of $A,Z',C$, the sum of their right sides is a quadratic in $H,\delta,E,D$. For fixed $U$ its quadratic part is

$$
\frac5{16}(H+3\delta/5)^2+\frac65\delta^2+E^2+D^2.
$$

If its constant term is $a$ and its linear coefficients are $b_H,b_\delta,b_E,b_D$, the unrestricted minimum is therefore

$$
a-\frac45 b_H^2-\frac5{24}(b_\delta-3b_H/5)^2
-\frac14(b_E^2+b_D^2).
$$

For the two-variable calculation in §2 omit $E,D$ and their coefficients. For the present four-variable calculation the minimum is a quadratic in $U$ with coefficient $-37/12$ on $U^2$ in all eight cases. It is concave, so the smaller of its values at $L,M$ is a lower bound throughout the interval. The table gives both endpoint values multiplied by $15\,000\,000\,000$.

| $A$ | $Z'$ | $C$ | At $L$ | At $M$ |
|---|---|---|---:|---:|
| $S$ | $Q$ | $R$ | 12437653 | 12152403 |
| $S$ | $Q$ | $I$ | 2302453 | 542203 |
| $S$ | $T$ | $R$ | 10776853 | 11691603 |
| $S$ | $T$ | $I$ | 881653 | 321403 |
| $R$ | $Q$ | $R$ | 36380053 | 31019803 |
| $R$ | $Q$ | $I$ | 25229853 | 18394603 |
| $R$ | $T$ | $R$ | 38199253 | 34039003 |
| $R$ | $T$ | $I$ | 27289053 | 21653803 |

Even the smallest value, $321403/15000000000$, is positive. Since the minimum was taken over all real $H,\delta,E,D$ for each choice, no restrictions on where that choice is active are needed. This contradicts the strict negativity required by (K1) and (K3), proving the conditional result. $\square$

The [symbolic calculation](outputs/paralel58g/ilk.py) and [rational elimination](outputs/paralel58g/ikinci.py) check the constants and the smaller endpoint value for each row. To compare their results from the repository root, with SymPy installed, run

~~~sh
cd outputs/paralel58g
python3 -B - <<'PY'
import ilk, ikinci
a = ilk.hesap()
assert a == ikinci.hesap()
print(a)
assert ilk.dis() == ikinci.dis()
PY
~~~

The last comparison tests the outside-row formula on finite integer examples. Its proof for arbitrary counts is in §4.
