# Shared target pairs and a 0.41488 lower bound

**Doruk Yüksel · 15 December 2026 · Research addendum for independent review**

This note extends [the 0.4141 preprint](PROOF.md) and its [Appendix A](BASE.md). As there, $K$ is the maximum number of distinct positive distances from a vertex of a strictly convex planar $n$-gon with arbitrary real coordinates. We propose the following uniform improvement for $n\ge3$.

$$
\boxed{K\ge\left\lceil0.41488n-\frac12\right\rceil.}
$$

The main new observation concerns two lists of lengths in the same row. The lists may overlap. Over a whole block of rows each fixed pair of targets can cause only one overlap. We also use the numbers of vertices on the same arc as seen from its two ends. This is a partial result on [Erdős Problem 982](https://www.erdosproblems.com/982). The conjectured half bound remains unresolved in this work.

## 1. Geometric inputs

Numbered equations of the preprint are cited as P(1), P(2), and so forth. Put $c=0.41488$, $x=0.41276$, $m=1-2x$ and $\nu=1/n$. The case $n=3$ is immediate. The bound $K\ge\lceil2n/5\rceil$ suffices for $4\le n\le34$ by direct integer comparison. Suppose $n\ge35$ and $2n/5\le K<cn-1/2$.

Use the smallest enclosing disk and acute contact triangle $X\ge Y\ge Z$ of Section 1 of the preprint. The diameter case is immediate. Write $b_P$ for the altitude at $P$ and count vertices at distance strictly below $b_P$ from $P$ as near, including $P$. The number of near vertices divided by $n$ is $H_P$. Each vertex is near at least one and at most two supports. A vertex near only one support is exclusive to it. We may suppose some exclusive vertex of $Y$ on the $YZ$ arm has radius at least $b_Y/2$. Indeed, Section 4 of the preprint only requires $n\ge34$ and $2n/5\le K<0.414882n-1/2$ for the opposite case. All its estimates apply unchanged, including the comparison that eliminates a shortened arm. In the remaining case Sections 3, 5 and the geometric part of Section 7.1 apply without using the previous value of $c$.

The two arms at $X$ are numbered $1,2$ toward $Y,Z$ respectively. Excluding $X$, let $v_i,w_i,t_i$ count on arm $i$ the exclusive vertices of $X$, those with radius below $b_X/3$, and all near vertices of $X$, respectively. These are nested initial segments. In particular every exclusive radius is below $0.09b_X$ by P(11). Let

$$
\begin{gathered}
u=1+v_1+v_2,\qquad w=1+w_1+w_2,\qquad U=u/n,\quad W=w/n,\\
e_i=(w_i-v_i)/n,\qquad e=e_1+e_2=W-U,\\
L=(t_1-w_1)/n,\qquad M=(t_2-w_2)/n,\qquad l=L+M,\quad r=L-M.
\end{gathered}
$$

Thus $H_X=U+e+l$. Call the last $nL$ and $nM$ near vertices on the respective arms the two terminal lists. Let $d_1=t_1-v_1$ count the vertices near both $X,Y$. Among the first terminal list let $j$ count the vertices whose distance to $Y$ is below $b_Y/2$. Define

$$
P=(d_1-j)/n,\qquad z=(P-e)_+ .
$$

Since $P=e_1+L-j/n$, we have $0\le z\le L-j/n\le L$. All counts multiplied by $n$ that are used to choose targets are integral. The [shared arc estimate](SHARED.md) gives, for any upper bound $p\ge P$, a computable lower bound $T_0(p)$ such that

$$
 H_A<x-\nu\quad(A=X,Y,Z),\qquad U\ge m+T_0(p)+\nu.
$$

We use $p\ge e+z$. In particular $0\le e,l,z\le x-m<1/4$, $e+l\le x-m$ and $n(1-H_X)>cn$.

## 2. Two comparisons for the same polygon

For an initial block of size $N$ contained in the radius-$b_X/3$ block and consisting of $X$ and an initial segment on each arm, let $G$ be any lower bound for the gain, divided by $n^2$, above the basic $(N^2+nH_X-N-1)/2$ distances in P(6). These are row counts of distinct positive distances absent from the outside targets of $X$. Put $S=N/n$, $d=H_X-S$ and let $q_1,q_2$ be the two numbers of remaining near vertices, divided by $n$. Define

$$
\begin{aligned}
a(d)&=2-3c-3d,\\
f(S,d)&=c^2-2c+\tfrac12+(2-3c)S+(c-3S)d-d^2/4 .
\end{aligned}
$$

The block comparison P(9), now with coefficient $c$, says

$$
 0\ge f(S,d)+(q_1-q_2)^2/4+5G+(4S+3d-1/2)\nu-7\nu^2/4. \tag{A1}
$$

Use (A1) separately for size $w$ and size $u$. Its validity requires only the separate counts of the same intersections, with no addition of credits across blocks.

**The larger block.** Here $q_1=L,q_2=M$. We may take

$$
 G= l^2/4-l\nu-(1.5l-W)_+^2/4. \tag{A2}
$$

To see this even when $nl\ge w$, in P(6) take no extra entries and put $k=\lfloor(nl-1)_+/2\rfloor$. Use cuts $k_i=\min(k,w_i)$, and let $s_i=k-k_i$. The untruncated gain in counts is $k(nl-k-2)\ge n^2l^2/4-nl$. The loss due to truncation, by expansion, is

$$
 s_1(nL-w_2-1)+s_2(nM-w_1-1)-s_1s_2 .
$$

If $s_1\ge s_2$ this is at most $s_1(nl-w_2-1)$, since $s_2nM\le s_1nM$. For a positive upper bound, $s_1=k-w_1$ and the two factors sum to $k+nl-w\le1.5nl-w$. The other ordering is symmetric. This proves (A2) in both cases.

**The exclusive block.** Here $q_1=e_1+L$ and $q_2=e_2+M$. Write $\Delta=q_1-q_2=r+e_1-e_2$. In particular $|\Delta|\ge(|r|-e)_+$. For $z>0$ we also have $e_1+L\ge P=e+z$ and thus $\Delta\ge e+2z-l$.

## 3. Counting a shared pair only once

Let $g$ denote a lower bound before the uniform error, so that a gain $G=g-l\nu-\nu^2/4$ is admissible in (A1) for $N=u$. Different such bounds are alternatives.

Each exclusive row on arm one can add all $nL$ forward lengths, and each row on arm two all $nM$ forward lengths, as in Section 7.1 of the preprint. They are distinct in their row, longer than the assigned internal chords, and absent from the outside targets. In each row on arm two one may instead take a fixed list of $nz$ targets from the $nL-j$ usable targets of arm one. In particular both arms admit at least $nz$ entries. Two unconditional choices are

$$
 4g=4Uz,\qquad 4g=2Ul-r^2. \tag{A3}
$$

For the first, the actual gain is at least $(U-\nu)z$ and $z\le l$. For the second, use only each arm's own list. Put $b=(v_2-v_1)/n$. Before any cut the gain multiplied by four is $2(U-\nu)l-2br$. If $r\ge0$, replace the initial rows of arm two by all their forward distances. P(6) gives an additional gain of at least $k(nb-1-k)/n^2$ for an integer $0\le k\le v_2$. Four times its maximum is at least $(b-\nu)_+^2-\nu^2$ by rounding the nonnegative maximizer. Use $y_+^2\ge2ry-r^2$ with $y=b-\nu$. The loss $2\nu(l+r)$ is at most $4l\nu$. For $r<0$ interchange arms.

Now suppose $z>0$ and $e\le U-\nu$. In each exclusive row on arm two take **both** its own $nM$ targets and the fixed $nz$ targets on arm one. Both lists are individually injective in each row. Each pair made from one target of each list can give a coincidence in at most one row. All these observers lie on the open boundary path between the two targets through $X$. Their perpendicular bisector meets this path once. The total loss is therefore at most $n^2 z M$, including when only some of the rows are retained.

The initial fourfold gain is at least

$$
     2(U-\nu)(l+z)+2b(z-r)-4zM.
$$

Replace the initial rows of either arm by all forward entries as in P(6). In that estimate use the full list sizes $nL,n(M+z)$ before subtracting the global loss, which still bounds the coincidences on the remaining rows. The respective additional fourfold gains are at least

$$
 (e_1-b-\nu)_+^2-\nu^2,\qquad (e_2+b-z-\nu)_+^2-\nu^2.
$$

Indeed $e_1-b\le2v_1/n$ and $e_2+b-z\le2v_2/n$ by $e\le U-\nu$. Thus rounding to a nearest admissible integer in each one-cut comparison loses at most $\nu^2$ in fourfold units.

Apply $y_+^2\ge 2ty-t^2$ on the first arm with $t=z-r$ when $r\le z$, and on the second with $t=r-z$ otherwise. We have $2(l+z+|r-z|)\le4l$ because $2z-l\le r\le l$. In the first case use $e_1\ge e+z-L$. In the second keep $e_2$. This gives

$$
\begin{aligned}
 A_0&=z(2U-3l+2e+z),\qquad B_0=z(2U-2l+2z),\\
 4g&=2Ul+
 \begin{cases}
  A_0+r(z+l-2e),&r\le z,\\
  B_0-(r-z)^2+2(r-z)e_2,&r\ge z .
 \end{cases}
\end{aligned} \tag{A4}
$$

For $r\le0$, omitting the cross list and using the first-arm cut with $t=-r$ also gives $4g=2Ul-r(2e+2z-l)$, using $e_1\ge e+z-L$ once more.

## 4. Checking all real parameter values

For a box in $(e,l,z)$ with lower endpoints $(e_0,l_0,z_0)$ and upper endpoints $(E,L_+,Z_+)$ take $p=E+Z_+$ and $u_0=m+T_0(p)$. In this section $u_0$ is a lower estimate specific to this box. The true $U$ is at least $u_0+\nu$. Let $w_0=u_0+e_0$. Discard the box if $w_0+l_0>x$ or $z_0>L_+$. Tighten $L_+$ to $\min(L_+,x-w_0)$ and discard if either $l_0$ or $z_0$ exceeds it. Put $d_+=\min(x-u_0,E+L_+)$.

Because $3m>c$ and $a(x-m)>0$, $f$ decreases in its second variable and increases in its first on the relevant domain. Put $R(b,h)=\min(0,b/35-h/1225)$. For $n\ge35$, $b\nu-h\nu^2\ge R(b,h)$ if $h\ge0$. Use

$$
\begin{aligned}
 V_0={}& f(w_0,L_+)+5l_0^2/4-5(1.5L_+-w_0)_+^2/4\\
 &+R(4w_0-2L_+-1/2+a(L_+),7/4),\\
 U_0={}&4\big[f(u_0,d_+)+R(4u_0+3e_0-2L_+-1/2+a(d_+),3)\big],\\
 J={}&\begin{cases}(e_0+2z_0-L_+)_+,&z_0>0,\\0,&z_0=0.\end{cases}
\end{aligned}
$$

The terms $a(L_+),a(d_+)$ retain the contribution of the extra $\nu$ in the first variable of $f$. In $V_0$ one may instead minimize $f(w_0,y)+5y^2/4$ exactly on $[l_0,L_+]$. Its minimizer is the projection of $(3w_0-c)/2$ to that interval. Both methods give valid lower bounds.

By (A1) and (A2), $V_0+r^2/4\le0$. Reject if $V_0>0$. Otherwise $|r|\le T=\min(L_+,\sqrt{-4V_0})$, using an upper rounding of the square root. In the other block every admissible estimate for $4g$ must satisfy

$$
                       U_0+\Delta^2+5(4g)\le0. \tag{A5}
$$

Here $\Delta^2\ge\max(J,|r|-E)^2$. From (A3) reject if $U_0+J^2+20u_0z_0>0$. Write $F=U_0+10u_0l_0$. Another lower bound for the left side of (A5) is

$$
   H(t)=F+\max(J,t-E)^2-5t^2,\quad t=|r|.
$$

It is nonincreasing for $t\ge0$. If $H(T)>0$, reject. For the remaining tests using (A4) require $z_0>0$ and $E\le u_0$. Otherwise subdivide.

Let $A_*,B_*$ be lower bounds for $A_0,B_0$. Use the minima of $z(2u_0-3L_++2e_0+z)$ and $z(2u_0-2L_++2z)$ on $[z_0,Z_+]$, or bound each factor separately using the sign of the second factor.

* For $r<0$, the interval is empty if $L_+<2z_0$. Otherwise put $T_-=\min(T,L_+-2z_0)$. The possibilities are excluded if at least one of the following is positive.
$$
\begin{aligned}
 &H(T_-),\\
 &F+J^2+5\min(0,T_-(2e_0+2z_0-L_+)),\\
 &F+J^2+5\big[A_*+\min(0,T_-(2e_0-Z_+-L_+))\big].
\end{aligned}
$$

* For $0\le r\le z$, the linear expression in (A4) is bounded below using its two endpoints $0,z$. At $z$ it gives $B_0$. Thus $F+J^2+5\min(A_*,B_*)>0$ suffices.
* For $r\ge z$, the interval is empty when $T<z_0$. Otherwise the lower bound
$$
          F+\max(J,r-E)^2+5[B_*-(r-z_0)^2]
$$
is concave on each side of the breakpoint $E+J$. Test both ends of $[z_0,T]$ and the breakpoint if present. Alternatively take the better of the two minima obtained using $J^2$ alone and $(r-E)_+^2$ alone. The maximum of these two functions need not be concave.

There is one more test on the last interval. Keep the last term of (A4) and the true square $\Delta^2$. For fixed $e,e_2,z$, the following is concave in $r$ on $[z,T]$.

$$
        F+5 B_* -5(r-z)^2+(r+e-2e_2)^2+10(r-z)e_2 .
$$

At $r=z$ use $F+5B_*$. At $r=T$, minimizing the last two terms in $e_2\ge0$ gives $\Phi(T+e,T-z)$ where

$$
  \Phi(a,b)=a^2-(a-5b/2)_+^2\qquad(a,b\ge0).
$$

It is nondecreasing in both arguments. Thus the bound at $T$ is at least

$$
       F+5B_*-5(T-z_0)^2+\Phi(T+e_0,(T-Z_+)_+).
$$

A box is rejected only if every possible sign range is excluded. It is also valid to exclude the entire nonnegative range by $H(T)>0$ independently of the case split. Tests may be omitted, at the cost of more subdivisions.

## 5. Reproduction and scope

Start with $[0,1/4]^3$. Every unresolved box is split into closed children covering it, including all boundary faces. [The integer implementation](outputs/paralel58/tam.py) halves all three sides. [The rational implementation](outputs/paralel58/kesir.py) halves a longest side. They also use different minimization procedures for the shared arc. Run from the repository root

~~~sh
python3 -B outputs/paralel58/tam.py
python3 -B outputs/paralel58/kesir.py
~~~

Both calculations reject the entire cube. The integer calculation splits 2,506 boxes, leaving 17,543 rejected leaves. The rational calculation splits 5,441 boxes, leaving 5,442 rejected leaves. There is no unresolved box. This contradicts the assumed value of $K$ and proves the claimed bound by integrality.

This addendum shares the geometric starting point of the earlier preprint. The new box checks are exact Python computations. The Lean files in version 1.0 apply to the earlier coefficient. No end-to-end formalization or independent peer review is claimed for this addendum. Doruk Yüksel directed the investigation. OpenAI ChatGPT and Codex, including parallel agents, developed the arguments, drafted the text and implemented the checks.
