# A 0.41508 lower bound from equal distances at outside vertices

**Doruk Yüksel · 15 December 2026 · Research addendum, version 1.2**

For a set of $n\ge3$ points in strictly convex position in the real Euclidean plane, write $K$ for the largest number of distinct positive distances from a vertex to the other vertices. We propose the following improved bound on [Erdős Problem 982](https://www.erdosproblems.com/982).

$$
\boxed{K\ge\left\lceil0.41508n-\frac12\right\rceil.}
$$

The main observation is that short backward distances near one support force extra equalities in the outside lists of the other two supports. The same row can be studied in different lists. We keep a separate intersection count for each support.

## 1. Inputs and constants

We use [the preprint](PROOF.md), its [Appendix A](BASE.md), [the shared arc lemma](SHARED.md) and [the two block estimates](ADDENDUM.md). P, S and A in equation references refer to the preprint, shared arc lemma and two block estimates respectively. The argument below replaces the short case, strengthens (S1) and repeats the box proof with new constants.

Set $c=0.41508$, $x=0.41414$, $m=1-2x=0.17172$, $h=1/2-c$, $\nu=1/n$. All decimals are exact. A triangle is immediate. The preliminary bound $K\ge\lceil2n/5\rceil$ suffices for $4\le n\le34$ by integer comparison. Suppose $n\ge35$ and $2n/5\le K<cn-1/2$.

Use the smallest enclosing disk and its acute triangle of contacts $X\ge Y\ge Z$ as in Section 1 of the preprint. The antipodal case is already excluded there. A vertex is near a support if its distance from that support is strictly below the corresponding altitude, and exclusive if it is near that support alone. If all vertices exclusive to $Y$ on the arc $YZ$ have distance strictly below $b_Y/2$ from $Y$, [the short case](SHORT.md) yields a contradiction. This includes the case of no such exclusive intermediate vertex. Otherwise the geometric estimates in Sections 3, 5 and 7.1 of the preprint apply without change. In particular every vertex exclusive to $X$ has radius below $0.09b_X$.

We use the notation of Section 1 of the two block estimates. On the two arms from $X$ toward $Y,Z$, respectively, let $v_i,w_i,t_i$ count exclusive vertices, vertices within radius strictly below $b_X/3$, and near vertices, excluding $X$. Thus $v_i\le w_i\le t_i$. Put

$$
\begin{aligned}
U&=(1+v_1+v_2)/n, &T&=U-m-\nu, &e_i&=(w_i-v_i)/n,\\
e&=e_1+e_2,& L&=(t_1-w_1)/n,& M&=(t_2-w_2)/n,\\
W&=U+e,& l&=L+M,&r&=L-M.
\end{aligned}
$$

In particular $v_1/n+v_2/n=m+T$. For $P,z$ use the same definitions as in the two block estimates. Thus $P=(t_1-v_1-j)/n$ where $j$ counts the last-arm targets on $XY$ within distance strictly below $b_Y/2$ of $Y$, and $z=(P-e)_+$. The targets tested for $j$ are the last $nL$ near vertices on that arm.

With the new constants we have $B_c(x)=2783/10^{10}>0$. The shared arc proof gives $H_Q<x-\nu$ for every near fraction $H_Q$ and $T>0$. For $0<T\le1/20$ its sign conditions hold, including $x-1/20>4h$ and $F(1/20)<3(1-2c)^2/4$, with $F(q)=(c-x/2+q/4)q$. The two positive residual coefficients in Section 4 of that proof are now $115453/2400000$ and $15161/134400$. We next give a stronger lower bound on $F(T)$.

## 2. Two uses of the same initial segments

In the outside list for $Y$, start on $YX$ and proceed through $X$ toward $Z$. There are exactly $v_1$ vertices before $X$, since the vertices of $XY$ outside for $Y$ are precisely the ones exclusive to $X$. Every vertex of $XZ$ is outside for $Y$. Put $b=n(1-H_Y)$ and $k=b-K-v_1-1$.

For $1\le i\le w_2$ consider the $i$th vertex on $XZ$ after $X$. Its index in this list is $v_1+1+i$. Its $i$ distances back to the preceding vertices on this arm, including $X$, are distinct and below $b_X/3$. Every distance from this vertex to an outside target of $X$ exceeds $2b_X/3$. Only $t_2-i$ later targets are near $X$. Consequently at least $(2i-t_2)_+$ of its backward distances are absent from its later targets. This argument only requires that the observer lie in the initial segment of size $w_2$. It can be near both $X$ and $Z$.

The original lower bound for equal pairs among later targets at this observer was $(k-i)_+$. The improvement is at least

$$
(k-i+(2i-t_2)_+)_+-(k-i)_+
=\min(2i-t_2,i+k-t_2)_+ .
$$

As in Section 4 of the short case, we are increasing one count at the same observer. Both targets of each counted pair are later in the list. The perpendicular bisector meets the boundary path containing the near vertices of $Y$ at this observer, so this intersection cannot be counted at another observer or open edge. Earlier-target pairs at the same observer are disjoint. In particular the increase is compatible with the near-row and open-edge improvements in (S3) and (S4).

The summand is at least $(i-\max(t_2/2,t_2-k))_+$. Summing by the right-endpoint integral and dividing by $n^2$ yields at least $\frac12\min(R_2,I_2)_+^2$, where

$$
R_2=(w_2/n-M)/2,\qquad I_2=1-x-c-v_1/n-M .
$$

Indeed $w_2-t_2/2=nR_2$ and $(w_2+k-t_2)/n>I_2+\nu/2$ by $H_Y<x-\nu$ and $K<cn-1/2$. Interchanging $Y,Z$ gives a gain of at least $\frac12\min(R_1,I_1)_+^2$ in the outside count for $Z$, where

$$
R_1=(w_1/n-L)/2,\qquad I_1=1-x-c-v_2/n-L .
$$

The inequalities at $Y$ and $Z$ each hold separately. Add them as in Section 4 of the shared arc proof. The new terms are retained throughout its finite corrections. There is no charge from the $Z$ count against the intersection budget for $Y$.

## 3. A bound independent of the two individual arm counts

We have the identities

$$
\begin{aligned}
 2(R_1+R_2)&=m+T+e-l, & I_1+I_2&=1-2c-T-l,\\
 2R_1+I_2&=1-x-c+e_1-l,& 2R_2+I_1&=1-x-c+e_2-l .
\end{aligned}
$$

For two real numbers $a,b$ and nonnegative weights $s,t$ with $s+t>0$, Cauchy's inequality gives $(a_+^2+b_+^2)/2\ge(sa+tb)_+^2/[2(s^2+t^2)]$. Apply this to the two minima in Section 2. If both choose $R$ or both choose $I$, take weights $1,1$. For the two mixed choices give weight two to $R$ and one to $I$. Dropping $T$ in the first identity and $e_i$ in the last two gives the lower bound

$$
J(T,e,l)=\min\left\{
 \frac{(m+e-l)_+^2}{16},\quad
 \frac{(1-2c-T-l)_+^2}{4},\quad
 \frac{(1-x-c-l)_+^2}{10}\right\}.
$$

In the notation of (S1) this proves the strengthened comparison

$$
 F(T)> M(T,p)+J(T,e,l)\qquad(0<T\le1/20,\ p\ge P).
\tag{O1}
$$

Here $M(T,p)$ denotes the minimum of the shared arc objective, distinct from the arm fraction $M$. The new term is nondecreasing in $e$ and nonincreasing in $l,T$. For a box with lower endpoint $e_0$ and upper endpoints $E,L_+,Z_+$ on $e,l,z$, take $p=E+Z_+$. A failure of (O1) at a trial $q\in[0,1/20]$ with $e=e_0,l=L_+$ proves $T>q$. This remains true if $T>1/20$. The trial bound gives $U>m+q+\nu$ as before.

## 4. Exhaustion of the real parameter region

Use (A1) through (A4) and all the box bounds in Section 4 of the two block estimates with the new constants and trial bound. The required signs $3m>c$, $2-3c-3(x-m)>0$ and $x-m<1/4$ hold. The cube $[0,1/4]^3$ still contains every possible triple $(e,l,z)$.

There is one refinement to the interval $0\le r\le z$. Denote by $T_*$ the box upper bound on $|r|$ called $T$ in that section. Reject whenever $T_*<2z_0-L_+$, since $r\ge2z-l$. On the nonnegative interval the left endpoint can be raised from zero to any $s\in[0,z_0]$ for which either $s\le 2z_0-L_+$ or $H(s)>0$, with $H$ as in that section. The latter follows because $H$ is nonincreasing and $H(|r|)\le0$ is necessary. For $r\in[s,z]$ the linear term in the first case of (A4) has endpoint lower bounds

$$
 A_*+s(z_0+l_0-2E),\qquad B_*.
$$

The original test at zero remains available separately. The integer calculation uses half the lower endpoint of the $z$ interval rounded down on the integer scale, or $2z_0-L_+$ if larger. The rational calculation also tries $3z_0/5$ and $z_0/3$. These choices only affect how often a box is split.

Two exact programs evaluate (O1). The [integer implementation](outputs/paralel58son/tam.py) uses the active terms of the quadratic objective and 16 bisections. The [rational implementation](outputs/paralel58son/kesir.py) locates the derivative zero between breakpoints and uses 17 bisections. They split boxes in eight and two respectively. The computations reject 23,535 and 7,025 terminal boxes, covering the whole closed cube in each case. No box remains. Thus the supposed polygon cannot occur, proving the proposed bound by integrality. $\square$

From the repository root run

~~~sh
python3 -B outputs/paralel58son/tekrar.py
~~~

The [short case](SHORT.md) includes its own two exact calculations. The implementations share the written geometric reductions, which require independent review. This addendum is a partial result. The half bound is open in this work. The author directed the investigation with substantial assistance from OpenAI ChatGPT and Codex in the arguments, code, writing and internal review.
