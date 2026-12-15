# A lower bound from both ends of the arc YZ

This lemma uses the geometry and the two levels of the intersection count in [PROOF.md, §§1–3](PROOF.md). Here the constants are

$$
c=0.41488,\quad x=0.41276,\quad m=1-2x=0.17448,\quad
h=1/2-c=0.08512,\quad \nu=1/n.
$$

All decimals are exact. Assume $n\ge35$ and $2n/5\le K<cn-1/2$. The lower bound follows from [BASE.md](BASE.md). The antipodal case is impossible by §1 of the main proof. Label the supports of the acute contact triangle $X\ge Y\ge Z$ as there. If all vertices exclusive to $Y$ on the arc $YZ$ have distance less than $b_Y/2$ from $Y$, the argument of [PROOF.md, §4](PROOF.md) applies with its own coefficient $0.414882>c$. That argument also works at $n=35$, since its final linear remainder is greater than $0.107014n-7/4>0$ there. We may therefore use the remaining case of §§5–7, in particular the radius bounds of §5.

## 1. Statement

Write $H_Q$ for the proportion of vertices near support $Q$, including $Q$ itself. Put $U=|\mathcal U|/n$, where $\mathcal U$ consists of the vertices exclusive to $X$, and let $\rho$ be the proportion near both $Y$ and $Z$. On the arm $XY$, let $d_1=j_1$ count the vertices near both $X$ and $Y$. Of the final $\ell_1$ vertices near $X$ on this arm, namely those with $|Xy|\ge b_X/3$, let $j$ count those with $|Yy|<b_Y/2$. These $j$ vertices are among the $d_1$. Define

$$
P=(d_1-j)/n,\qquad T=U-m-\nu,\qquad F(q)=(c-x/2+q/4)q.
$$

**Lemma.** We have $H_Q<x-\nu$ at every support and $T>0$. If $T\le1/20$, then for every $p\ge P$,

$$
F(T)>M(T,p)=\min_{d\in\mathbb R}
\left[
20d^2+(A+d)_+^2+2(B+2d)_+^2+
\frac56 C_+^2+\frac32(D-C/6)_+^2
\right],
\tag{S1}
$$

where $r_+=\max(r,0)$ and

$$
A=(x-T)/4-p,\qquad B=h-p,\qquad E=x-c-T/2,\qquad
C=A+d+E,\qquad D=B+d+E.
$$

In particular, for any trial value $0\le T_0\le1/20$ and any $p\ge P$, the test $F(T_0)\le M(T_0,p)$ implies $T>T_0$. This gives the lower bound $U>m+T_0+\nu$.

## 2. Near counts and the length of the common arc

Set $\Delta_Q=x-H_Q$ and let

$$
B_c(H)=(1-c-H/2)^2+(1-2c)^2-(1-H)^2/2.
$$

If $H_Q\le1/5$, then $\Delta_Q>\nu$ directly. Otherwise the number outside is less than $2K$ and (4) of [PROOF.md](PROOF.md) applies. We have $H_Q\le(2K+1)/n<2c$, $B_c'(H)=c-H/2$ and $B_c(x)=591/2500000000>0$. Consequently $H_Q<x$, and

$$
F(\Delta_Q)=B_c(x)-B_c(H_Q)>(1-x+\Delta_Q)\nu/2.
$$

Since $(1-x+\Delta_Q)/2>c-x/2+\Delta_Q/4$, we obtain $\Delta_Q>\nu$.

By coverage of all vertices and inclusion-exclusion,

$$
U=1-H_Y-H_Z+\rho,\qquad T+\nu=\Delta_Y+\Delta_Z+\rho .
$$

In particular $T>0$. Suppose now $T\le1/20$. Then both $\Delta_Y$ and $\Delta_Z$ are less than $T-\rho$. For $Q=Y,Z$ let $\delta_Q$ be the number near $Q$ on the arm $QX$ minus the number near $Q$ on its other arm, divided by $n$, excluding $Q$ from both counts. In both instances $H_Q>x-1/20>1/5$, and the outside count is greater than $K$ since $H_Q<x$. By (4) of the main proof,

$$
3\delta_Q^2/4<F(1/20)=221/20000<3(1-2c)^2/4.
$$

Thus we may use the coefficient $5/4$ in that inequality. Write

$$
y=\delta_Y/4,\qquad g=\delta_Z/4,\qquad d=\min(y,0).
$$

For the moment $d$ denotes this particular value. We minimize only at the end.

Let $t,t'$ count the vertices near $Y$ on $YX,YZ$, respectively, excluding $Y$. Then

$$
t/n=(H_Y-\nu)/2+2y,\qquad t'/n=(H_Y-\nu)/2-2y.
$$

On $YX$ the first $t-d_1$ are exclusive to $Y$, so their distances to $Y$ are less than $b_Y/2$ by §5.2 of the main proof. The $j$ additional vertices counted above are disjoint from these. By monotonicity at least the first $v=t-d_1+j=t-nP$ positions have distance less than $b_Y/2$. On $YZ$ let $w$ be the number of vertices other than $Y$ with distance less than $b_Y/2$ from $Y$.

Let $L$ be the number of edges of $YZ$. Its $L-1$ intermediate vertices are all near at least one endpoint. All $n\rho$ vertices near both lie on this arc. Subtracting these from the sum of the two arm counts gives

$$
\begin{aligned}
L/n&=t'/n+(H_Z-\nu)/2-2g-\rho+\nu\\
   &=x-(T+\nu+\rho)/2-2y-2g .
\end{aligned}
$$

The $L$ distances from $Y$ along $YZ$ are distinct. The $v$ distances from $Y$ along the initial part of $YX$ are distinct and can overlap only the first $w$ of the former distances. Hence $K\ge L+(v-w)_+$. With $R=w/n-t'/(2n)$ we have $w>v+L-cn+1/2$, and substitution gives

$$
R>(H_Y-\nu)/4-P+y+E-\rho/2-2g.
\tag{S2}
$$

The $1/2$ in the bound on $K$ cancels the $-\nu/2$ in $L/n$.

## 3. Gains on both arms of Y

For an arm with $t_0$ near vertices, suppose its first $v_0$ vertices are within distance strictly less than $b_Y/2$ of $Y$. Equation (5) of [PROOF.md](PROOF.md) gives an additional contribution of at least

$$
V^2+2\min\{V,(I+V)_+\}^2,\qquad
V=(v_0-t_0/2)_+/n,\qquad I=(n-nH_Y-2K+t_0)/(2n).
$$

These gains can be used on both arms at once. The additional rows and open edges are disjoint, and the common starting vertex is unused at the second level. Also $A\ge B$ since $x-1/20>4h$.

**Arm $YX$.** With $(t_0,v_0)=(t,v)$,

$$
V=\big((H_Y-\nu)/4+y-P\big)_+\ge(A+d-\nu/4)_+ .
$$

Moreover $I>h-H_Y/4+y+\nu/4$, so $I+V>h+2y-P\ge B+2d$. Since $d\le0$, we have $A+d\ge B+2d$. Together the gains are at least

$$
(A+d-\nu/4)_+^2+2(B+2d-\nu/4)_+^2.
\tag{S3}
$$

**Arm $YZ$.** With $(t_0,v_0)=(t',w)$ we have $V=R_+$. Put

$$
C'=C-\rho/4-\nu/4,\qquad D'=D-\rho/2-\nu/4 .
$$

By (S2), $H_Y>x-T+\rho$, $y\ge d$ and $p\ge P$, we obtain $R>C'-2g$. Here $I>h-H_Y/4-y+\nu/4$. Adding (S2) cancels the terms in $H_Y,y,\nu$, giving

$$
I+V>B+E-\rho/2-2g\ge D'-2g .
$$

Since $C'\ge D'$, the two gains are at least $(C'-2g)_+^2+2(D'-2g)_+^2$.

Combine the last bound with the imbalance term $5\delta_Z^2/4=20g^2$ from the separate inequality at $Z$. Then

$$
20g^2+(C'-2g)_+^2+2(D'-2g)_+^2
\ge \frac56(C')_+^2+\frac32(D'-C'/6)_+^2 .
\tag{S4}
$$

If $C'\le0$, both terms on the right vanish. For $C'>0$ the left side is a strictly convex differentiable function of $g$. If $D'\le C'/6$ its derivative vanishes at $g=C'/12$. Otherwise the derivative vanishes at $g=(C'+2D')/16$, with both positive parts active since $C'/6<D'\le C'$. Substitution gives (S4).

## 4. Removing the finite corrections

Add the necessary inequalities at $Y$ and $Z$, each derived from its own intersection count. Their left sides sum to

$$
F(\Delta_Y)+F(\Delta_Z)\le F(T+\nu-\rho)
$$

because the cross term in $F(\Delta_Y+\Delta_Z)$ is nonnegative. Their right sides include at least $(1-x)\nu$, $20y^2\ge20d^2$, (S3), and the right side of (S4). The inequality is strict because $B_c(x)>0$.

Let $\Phi(d)$ denote the expression inside the minimum in (S1). To compare the corrected terms with $\Phi(d)$ use

$$
r_+^2-(r-u)_+^2\le2r_+u\quad(u\ge0).
$$

We have $A+d,C\le x/4$ and $B+2d,D-C/6\le h$, as $p\ge0$, $d,E\le0$ and $D\le C$. In the last term the exact shift is

$$
D'-C'/6=D-C/6-11\rho/24-5\nu/24 .
$$

Thus the loss in replacing the four squares of $\Phi(d)$ by their shifted versions is at most $a_\rho\rho+a_\nu\nu$, where

$$
a_\rho=5x/48+11h/8,\qquad
a_\nu=x/8+h+5x/48+5h/8 .
$$

Write $a=c-x/2$. Expanding $F$ and using $T\le1/20$, $\nu\le1/35$, $0\le\rho<T+\nu$, gives

$$
F(T)+(a+1/40+1/140)\nu-a\rho
\ \ge\ F(T+\nu-\rho)
\ >\ \Phi(d)+(1-x-a_\nu)\nu-a_\rho\rho .
$$

Both residual coefficients are positive,

$$
a-a_\rho=\frac{58157}{1200000},\qquad
1-x-a_\nu-a-1/40-1/140=\frac{190993}{1680000}.
$$

Therefore $F(T)>\Phi(d)$ at the actual $d=\min(y,0)$. Minimizing over all real $d$ proves (S1).

Finally, at fixed $d$ every positive-part argument in (S1) is nonincreasing in both $T$ and $p$. In $D-C/6$ their coefficients are $-3/8$ and $-5/6$, respectively. Thus $M$ is nonincreasing in each parameter, while $F$ increases on $[0,\infty)$. If $T\le T_0$ then (S1) forces $F(T_0)>M(T_0,p)$. This proves the claimed trial-value test, which also holds trivially when $T>1/20$. $\square$

## 5. Exact computation of the trial bound

The two implementations need only certify a lower bound for $T$. For the chosen $p\ge P$, start with endpoints $0$ and $1/20$. At a trial value $T_0$ between them, evaluate the minimum in (S1) with $T$ replaced by $T_0$. Raise the lower endpoint to $T_0$ only if $M(T_0,p)>F(T_0)$. Otherwise lower the upper endpoint. The lower endpoint remains strictly below the true $T$, even when $T>1/20$. Either implementation may keep the initial bound zero. Neither needs a claim that the final upper endpoint bounds $T$ from above.

**Integer implementation, 16 steps.** Use $S=10^5\cdot2^{24}$, $q=ST_0$, $\widehat c=Sc$, $\widehat x=Sx$ and $r=4Sd$. With $A,B,E$ evaluated at $T_0,p$, set

$$
a=4SA,\qquad b=4SB,\qquad u=4S(A+E),\qquad v=24S(B+E)-u.
$$

Multiplying the objective by $24(4S)^2$ gives

$$
480r^2+24(a+r)_+^2+48(b+2r)_+^2+20(u+r)_+^2+(v+5r)_+^2.
$$

The derivative is continuous and strictly increasing because of the positive quadratic term, so it has a unique zero. At $r=0$ it is nonnegative, so the minimizer lies in $r\le0$. Write the four terms as $w_i(h_i+j_i r)_+^2$. Initially retain only indices with $h_i>0$. For the retained indices form

$$
N=\sum_i w_i h_i j_i,\qquad H=480+\sum_i w_i j_i^2 .
$$

Treating their squares as ordinary quadratics gives the trial minimizer $r=-N/H$. Delete every term with $Hh_i\le Nj_i$ and repeat until no deletion occurs. Each deleted quadratic has nonpositive derivative at the current trial minimizer. Removing it makes the remaining derivative nonnegative there, so the next zero moves weakly to the left. Every deleted positive part therefore stays zero. At termination the trial point is the unique zero of the full derivative. The scaled minimum is $\sum_i w_i h_i^2-N^2/H$, compared by integer cross multiplication with $96q(4\widehat c-2\widehat x+q)$, the scaled value of $F(T_0)$.

**Rational implementation, 17 steps.** If $p\ge x/4$ this implementation returns the valid lower bound zero. Otherwise it sorts zero and all four breakpoints of the unscaled objective,

$$
-A,\qquad -B/2,\qquad -(A+E),\qquad -[6(B+E)-(A+E)]/5 .
$$

The derivative is continuous, strictly increasing and affine between consecutive breakpoints. At the smallest listed point it is nonpositive, and at zero it is nonnegative. Hence exact linear interpolation on the interval where its sign changes, or an endpoint where it vanishes, yields its unique zero. The calculation checks the derivative there and evaluates the objective with rational arithmetic. The different step counts affect only the strength of the returned lower bounds. Each one follows from (S1).
