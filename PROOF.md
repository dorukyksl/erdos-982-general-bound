# Distinct distances from a vertex of a convex polygon

**Doruk Yüksel** · 15 December 2026  
AI-assisted research preprint, awaiting independent review

Let $\mathcal P$ be the vertex set of a strictly convex polygon in the Euclidean plane. Write $n=|\mathcal P|$ and

$$
D_p=\big|\{|py|:y\in\mathcal P,\ y\ne p\}\big|,
\qquad K=\max_{p\in\mathcal P}D_p .
$$

**Theorem (claimed).** For every $n\ge 3$,

$$
\boxed{K\ge\left\lceil\frac{4141}{10000}n-\frac12\right\rceil.}
$$

This is a partial result on [Erdős Problem #982](https://www.erdosproblems.com/982). The conjectured lower bound is $\lfloor n/2\rfloor$. All terminating decimals below are exact rationals. The proof uses the elementary count in [the accompanying note](BASE.md) and a finite rational certificate in §8. The certificate checks the final system of inequalities. The geometric reduction is a written argument and has not been fully formalized.

**Outline.** Three contacts of the smallest enclosing disk give three ways to divide the vertices into two contiguous sets, near and outside. For each pair of outside vertices, we count the one intersection of its perpendicular bisector with the boundary path containing the near vertices. At each near vertex, the more distinct distances we can exhibit that are shorter than every outside distance, the fewer distinct distances are available for the outside targets. This forces additional bisector intersections. We apply this observation to two nested sets, obtaining separate inequalities for the same configuration. A condition on the second contact either finishes the proof directly or gives the geometric separation needed for the two sets.

## 1. The contact triangle

Put $c=0.4141$, $\nu=1/n$ and $y_+=\max(y,0)$. For $n=3$ we have $K\ge1$. For $4\le n\le35$, the bound $K\ge2n/5$ from [BASE.md](BASE.md) suffices since $35(c-2/5)<1/2$. Suppose henceforth that

$$
n\ge36,\qquad 2n/5\le K<cn-1/2. \tag{1}
$$

The center of the smallest enclosing disk lies in the convex hull of the vertices on its circle. Otherwise moving the center slightly toward the nearest point of that hull decreases the distances to all contacts, while the finitely many remaining distances stay below the old radius.

If two contacts are antipodal, consider either boundary path between them. Each intermediate vertex sees the diameter under an angle of at least $\pi/2$. For any three vertices in order on the path, the angle at the middle one is at least this large, by the order of the rays there. Distances from one endpoint along the path therefore increase strictly. The longer path has at least $n/2$ edges, contradicting (1).

In the absence of an antipodal pair, triangulate the convex hull of the contacts. The center of the disk lies on no chord joining contacts. Hence a triangle of contacts contains it in its interior and is acute. After selecting this triangle, label its vertices $X,Y,Z$ in order of decreasing angle, using the same letters for the angles. In particular $X\ge Y\ge Z$, $X\ge\pi/3$, and $Y>\pi/4$. We call these three vertices supports.

For a permutation $P,R,S$ of the supports, the arc $PR$ is the polygonal boundary path from $P$ to $R$ avoiding $S$. An intermediate vertex $y$ lies in the disk on the opposite side of $PR$ from $S$, so $\angle PyR\ge\pi-S>\pi/2$ by the inscribed angle theorem. Indeed, extend $Py$ to the circle and use the exterior angle theorem if $y$ is interior to the disk. For any three vertices in order on this arc the middle angle contains the angle subtended there by $PR$. Thus, from any vertex on the arc, distances along the arc in either fixed direction strictly increase.

Write $b_P$ for the altitude from $P$ in the triangle. A vertex $y$ is **near** $P$ if $|Py|<b_P$, and **outside** for $P$ otherwise. It is **exclusive** to $P$ if it is near $P$ alone. The supports themselves are exclusive. An intermediate vertex $y$ of $PR$ is outside for $S$ because $PR$ separates $y$ from $S$. It is near at least one of $P,R$, since

$$
|Py|^2+|Ry|^2<|PR|^2<b_P^2+b_R^2.
$$

Here $\sin^2P+\sin^2R=1+\cos S\cos(P-R)>1$. Thus every vertex is near either one or two supports. On each of the two arcs starting at $P$, called its arms, the near vertices form an initial segment and its exclusive vertices form a possibly shorter initial segment, by strict monotonicity from both ends.

## 2. Counting intersections for a pair of outside targets

Fix a support $P$. Let $t_1,t_2$ count near vertices on its two arms, excluding $P$. Write

$$
h=1+t_1+t_2,\qquad H=h/n,\qquad b=n-h,\qquad
\delta=(t_1-t_2)/n.
$$

We use subscripts on $h,H$ to indicate the support when necessary. In particular $b\ge2$, and $h\le 2K+1$ by monotonicity. A row is the list of distances from a single vertex. At a near vertex $p$ write $a_p$ for the number of distinct distances to the $b$ outside targets. On an arm with $T$ near vertices, write $p_0=P,p_1,\ldots,p_T$ in order. Then

$$
a_P\le K-\max(t_1,t_2),\qquad a_{p_i}\le K-(T-i).
\tag{2}
$$

For $i>0$, any later near vertex $y$ on that arm and any outside target $z$ occur in cyclic order $P,p_i,y,z$, up to reversal. The crossing diagonals give $|Py|+|p_i z|>|Pz|+|p_i y|$. Since $|Py|<|Pz|$, the $T-i$ distinct forward distances to near vertices are shorter than every outside distance. The assertion for $P$ follows directly.

List the outside vertices $x_1,\ldots,x_b$ consecutively around the boundary. For $i<j$, the perpendicular bisector of $x_ix_j$ meets each open boundary path between $x_i$ and $x_j$ exactly once. It separates the endpoints strictly and cuts the convex polygon in a segment through its interior. Count only the intersection on the path containing the near vertices. It is either an equality at a vertex or a strict reversal of distance order across an edge, because the difference of squared distances is affine. Thus the following contributions together cannot exceed $\binom b2$.

1. At a near vertex $p$ there are at least $(b-a_p)_++(b-2a_p)_+$ equal pairs. A class of size $j$ contributes $\binom j2\ge(j-1)_++(j-2)_+$. Summing each of the two terms separately gives the assertion.
2. Across an edge joining consecutive near vertices $p,p'$ there are at least $(b+1-a_p-a_{p'})_+$ strict reversals. Rank the distinct outside distances in each row. The rank pairs of the targets are distinct, since two points with both distances equal would be mirror images in the line of the edge, while all targets lie on one open side. Mark one target of each reversal and remove all marked targets. The remaining rank pairs are totally ordered coordinatewise, hence have distinct coordinate sums. There are at most $a_p+a_{p'}-1$ such sums.
3. At $x_i$ count equal pairs among the later outside vertices and separately among the earlier ones. This gives at least $(b-i-K)_++(i-1-K)_+$ pairs. In either case $x_i$ lies on the path selected for those two targets. With $s_b=(b-K)_+$ these contributions sum to $s_b(s_b-1)$. This uses the integrality of $K$.

A given pair can appear at most once across the three counts. Two appearances would place its unique intersection on the selected path at different locations.

### 2.1. A bound for the number of near vertices

Suppose $b<2K$. On an arm of length $T$ in the near set let $f_j(s)=(b-j(K-T+s))_+$ for $j=1,2$. By (2) we can use half the contribution of the support for each arm. At level one the arm gives at least

$$
\frac12 f_1(0)+\sum_{i=1}^{T} f_1(i)
\ \ge\ \int_0^T f_1(s)\,ds+\frac12f_1(T)
=\frac{(b-K+T)_+^2-s_b^2+s_b}{2}.
$$

The inequality follows from the trapezoid bound for a convex function. At level two, on the unit interval ending at $i$, the right vertex supplies at least $f_2(i)$ and the open edge at least $f_2(i-1)$ by (2). Their sum is at least twice the integral over that interval. Here we may discard the support's level-two term. Summing gives $2\int_0^T f_2=(b-2K+2T)_+^2/2$ because $b<2K$. Adding the outside centers cancels $-s_b^2+s_b$ from the two arms. Consequently

$$
\frac12\sum_{i=1}^2\big[(b-K+t_i)_+^2+(b-2K+2t_i)_+^2\big]\le\binom b2 .
\tag{3}
$$

For use in two cases let $\kappa$ be any coefficient used below with $K<\kappa n-1/2$ and $\kappa<1/2$. Set

$$
B_\kappa(H)=(1-\kappa-H/2)^2+(1-2\kappa)^2-(1-H)^2/2 .
$$

The two level-one bases $b-K+t_i=n-1-K-t_{3-i}$ are positive. Even after replacing $K$ by $\kappa n-1/2$, they exceed $(1-2\kappa)n$ since $t_{3-i}\le K$. Dividing these new bases by $n$ gives $1-\kappa-H/2\pm\delta/2$. The two other normalized bases are $1-2\kappa\pm\delta$. For $a>0$ the average of $(a\pm\delta)_+^2$ is at least $a^2+\delta^2/2$, and equals $a^2+\delta^2$ when $|\delta|\le a$. Thus (3) implies

$$
0\ge B_\kappa(H)+(1-H)\nu/2+\frac34\delta^2 .
\tag{4}
$$

One may replace $3/4$ by $5/4$ if $|\delta|\le1-2\kappa$.

### 2.2. Additional distances in the backward direction

Suppose also $b>K$. Assume that in the first $v$ positions on one arm, all backward distances along the arm, including the distance to the support, are shorter than all outside distances. This holds whenever $|Pp_i|<b_P/2$ there, by monotonicity and the triangle inequality. These rows have $a_{p_i}\le K-\max(i,T-i)$. With

$$
V=(v-T/2)_+/n,\qquad A=(b-2K+T)/(2n),
$$

we may add the following amount to the right side of (4), including its strengthened version,

$$
V^2+2\big[(A+V)_+^2+(A-V)_+^2-2A_+^2\big]
\ \ge\ V^2+2\min\{V,(A+V)_+\}^2 .
\tag{5}
$$

Indeed $b>K$ allows a level-one gain of $\sum_{i=1}^{v}(2i-T)_+\ge(v-T/2)_+^2$ before normalization. At level two use $M(s)=\max(s,T-s)$ on $[0,v]$ and $M(s)=T-s$ on $[v,T]$, taking the appropriate one-sided value at $v$ for each interval. For $f(s)=(b-2K+2M(s))_+$ the right vertex gives at least $f(i)$ and the edge at least $f(i-1)$ since $M(i)\ge M(i-1)-1$ on that unit interval. Each piece is convex. Relative to the integral used in (3), the gain after normalization is

$$
4\int_0^V\big[(A+y)_+-(A-y)_+\big]\,dy
=2\big[(A+V)_+^2+(A-V)_+^2-2A_+^2\big].
$$

The last inequality in (5) follows by considering $A\le0$, $0<A<V$ and $A\ge V$. We will also use just the first gain $V^2$.

## 3. Counting rows in a block at the largest angle

Here $P=X$, $h=h_X$, $H=H_X$, and the arms are $XY,XZ$ in that order. Write $r_y=|Xy|$. The vertices exclusive to $X$ form a block $\mathcal U$ of size $u=1+v_1+v_2$, where $v_i$ is the number on arm $i$ excluding $X$. Put $U=u/n$. Define a second block

$$
\mathcal V=\{y:r_y<b_X/3\}.
$$

We first show $\mathcal U\subseteq\mathcal V$. For an intermediate vertex $y$ exclusive to $X$ on arm $XR$, let $S$ be the other support and scale $|XR|=1$. Then $|Ry|\ge\sin X$, and the angle bound of §1 gives

$$
1\ge r_y^2+|Ry|^2+2r_y|Ry|\cos S,\qquad
r_y<\frac{\cos^2 X}{2\sin X\cos S}\le\frac{\cos X}{2\sin X}.
$$

Since $\pi/2<X+S\le 2X<\pi$, we have $b_X=\sin R=\sin(X+S)\ge2\sin X\cos X$. Hence $r_y<b_X/(4\sin^2 X)\le b_X/3$.

### 3.1. Assigning the chords

Consider any block consisting of $X$ and initial segments of both arms contained in $\mathcal V$. We claim that every chord of the block can be assigned to one endpoint so that lengths assigned to each vertex are distinct. All same-arm chords, including those incident to $X$, will be assigned to the endpoint farther from $X$. These backward distances are already distinct in each row. Also, every internal chord is shorter than $2b_X/3$, whereas every distance from a block vertex to an outside target exceeds $2b_X/3$.

To prove the claim, take $y,p$ on opposite arms $XR,XS$ with $y,p\ne X$, and let $d=|yp|$. Put the origin at $X$ and the ray $XR$ on the positive horizontal axis. Reflect if necessary so that the ray $XS$ has argument $X$. Write

$$
\arg y=-\delta_y,\qquad \arg p=\theta=X+\beta,\qquad
\psi=\angle yRX,\qquad \omega=\angle pSX.
$$

The four angles $\delta_y,\beta,\psi,\omega$ are positive. Since $|Ry|>|XR|-b_X/3\ge2b_X/3>r_y$, we have $\psi\le\delta_y$, and likewise $\omega\le\beta$. The arc angle bounds give $\delta_y+\psi\le S$ and $\beta+\omega\le R$. In particular $\theta+\delta_y<\pi$ by strict convexity at $X$.

**First case, $d\le r_y$.** The cosine law gives $\alpha=\theta+\delta_y<\pi/2$ and $\rho=r_p/r_y\le 2\cos\alpha$. For another vertex $z$ on $XR$ let $e$ be the unit vector directed from $z$ to $y$ if $z$ is earlier, and from $y$ to $z$ if $z$ is later. The order of rays at $y$ gives $-\delta_y\le\gamma=\arg e\le\psi$. In fact, the directions of the chords oriented forward through $y$ lie between the directions from $X$ to $y$ and from $y$ to $R$. Thus $0<\theta-\gamma<\pi/2$ and

$$
\frac{(y-p)\cdot e}{r_y}
=\cos(\delta_y+\gamma)-\rho\cos(\theta-\gamma)
\ge-\cos(2\theta+\delta_y-\gamma)>\frac12 .
$$

Indeed $2\theta+\delta_y-\gamma$ lies between $2\theta>2\pi/3$ and $2\alpha<\pi$. For earlier $z$ we have $|yz|\le r_y$, so expanding the square gives $|zp|<d$. For later $z$ it gives $|zp|>d$. Taking $z=X$ shows $r_p<d$. Assign the chord to $p$. If $d\le r_p$, interchange the arms in this argument.

**Second case, $d>\max(r_y,r_p)$.** Suppose there are later vertices $y',p'$ on the respective arms such that $|py'|=|yp'|=d$. Write $\arg(y'-y)=\gamma$ and $\arg(p'-p)=X-\eta$. Convexity yields

$$
-\delta_y<\gamma\le\psi,\qquad -\beta<\eta\le\omega,\qquad
\gamma+\eta\le\psi+\omega\le(R+S)/2\le X .
$$

Expanding the equal squared distances gives

$$
\begin{aligned}
r_p\cos(X+\beta-\gamma)&>r_y\cos(\delta_y+\gamma),\\
r_y\cos(X+\delta_y-\eta)&>r_p\cos(\beta+\eta).
\end{aligned}
$$

The inequalities are strict because the squared lengths of $y'-y$ and $p'-p$ are positive. All four angles lie in $(0,\pi)$. Since $\gamma+\eta\le X$, each angle on the left is at least the angle on the right in the other line. Adding the two inequalities gives a contradiction. Assign the chord to an endpoint for which no later opposite vertex realizes $d$.

In both cases an assigned cross-arm length exceeds the radius of the receiving vertex and uses the last occurrence of that length on the opposite arm. Thus it coincides with neither a backward distance nor another assigned cross-arm length in that row. This proves the claim without any further bound on the radii in $\mathcal V$.

### 3.2. Replacing some rows by their forward distances

Let the block have size $m=1+a_1+a_2$ with $a_i$ noncentral vertices on arm $i$. Here the integers $a_1,a_2$ are arm counts, distinct from the notation $a_p$ for the outside distance count at a vertex. Write $L_m$ for the sum over block vertices of the numbers of distinct positive distances absent from the outside targets in their own rows. Each row on arm $i$ other than $X$ may have $m_i$ further distinct such lengths disjoint from its assigned lengths. We may always take $m_i=0$.

The assignment gives $\binom m2$ entries in total. The row at $X$ has no assigned chord and gives at least $(h-1)/2$ further entries. In the first $k_i\le a_i$ noncentral rows of each arm discard all entries and take only the $t_i-j$ forward distances at position $j$. This removes $k_i(k_i+1)/2$ backward entries and $k_i m_i$ further entries per arm. At most $k_1a_2+k_2a_1-k_1k_2$ cross-arm chords have an endpoint among the replaced rows. Therefore

$$
\begin{aligned}
L_m\ge{}& (m^2+h-m-1)/2+a_1m_1+a_2m_2\\
&+k_1(t_1-m_1-a_2-k_1-1)\\
&+k_2(t_2-m_2-a_1-k_2-1)+k_1k_2 .
\end{aligned}
\tag{6}
$$

A useful consequence takes $m_1=m_2=0$. Let $j_i=t_i-a_i$, $j=j_1+j_2=h-m$, and suppose $j<m$. Put $k=\lfloor(j-1)_+/2\rfloor$ and $k_i=\min(k,a_i)$. At most one arm is shortened since $2k\le m-1$. If neither is shortened, the last two lines of (6) equal $k(j-k-2)\ge j^2/4-j$, by checking the two parities and $j=0$. If $a_1<k$ the loss is $(k-a_1)(j_1-a_2-1)$. Write $J$ for the positive part of this loss, using the symmetric formula when $a_2<k$, and $J=0$ when neither arm is shortened. The two factors of a positive loss sum to $k+j_1-m\le3j/2-m$ in the first case, and similarly in the second. Hence

$$
L_m\ge (m^2+h-m-1)/2+j^2/4-j-J,\qquad
J\le(3j/2-m)_+^2/4.
\tag{7}
$$

### 3.3. The inequality for one block

Suppose $b>\kappa n$ with $K<\kappa n-1/2$. In the block use $2b-3a_p$ equal pairs as a lower bound in each row, and $b+1-a_p-a_{p'}$ strict reversals on each internal edge, as in §2. With $a_{\rm first},a_{\rm last}$ the two end counts, these lower bounds sum to

$$
2mb-3\sum a_p+(m-1)(b+1)-2\sum a_p+a_{\rm first}+a_{\rm last}.
$$

Since $\sum a_p\le mK-L_m$ over the block and both end counts are at least one, the total is at least $3mb-5m(\kappa n-1/2)+5L_m-b+m+1$. This also holds for a single row, counting that row twice as an end.

On the remaining $j_i$ rows of arm $i$, level one alone gives at least $j_i(b-K)+\binom{j_i}2$ by (2). The outside rows supply $(b-K)(b-K-1)\ge(b-\kappa n)^2-1/4$. We obtain

$$
\begin{aligned}
\binom b2\ge{}& 3mb-5m(\kappa n-1/2)+5L_m-b+m+1\\
&+j(b-\kappa n)+[j^2+(j_1-j_2)^2]/4+ (b-\kappa n)^2-1/4.
\end{aligned}
\tag{8}
$$

This does not require $b<2K$. Write $S=m/n$, $d=H-S=j/n$, $a_\kappa=2-3\kappa$, $b_\kappa=\kappa^2-2\kappa+1/2$. For any lower bound $L_m\ge(m^2+h-m-1)/2+G$, expansion of (8) gives

$$
\begin{aligned}
0\ge{}& n^2[b_\kappa+a_\kappa S+(\kappa-3S)d-d^2/4]+(j_1-j_2)^2/4\\
&+n(4S+3d-1/2)-7/4+5G .
\end{aligned}
\tag{9}
$$

We apply (9) separately to each block. It would be invalid to add the two counts of intersections against one common upper bound.

## 4. The case of short exclusive radii on the arm from Y to Z

Suppose every vertex $y$ exclusive to $Y$ on the arc $YZ$ satisfies $|Yy|<b_Y/2$. This includes the case with no exclusive intermediate vertex. We use the relaxed constants

$$
\kappa=0.414882,\quad x'=0.412773,\quad u'=0.23876,\quad
a'=1-x'-u'=0.348467,\quad p=0.0358.
$$

By (1), $K<\kappa n-1/2$. For any support, $H\ge x'$ would give $b<2K$ and $H<2\kappa$. But $B_\kappa'(H)=\kappa-H/2>0$ there and $B_\kappa(x')=0.00000007002375>0$, contradicting (4). Thus $H_P<x'$ for each support and $b>\kappa n$.

Let $z$ be the fraction of vertices near both $Y$ and $Z$. Since all vertices are near at least one support, $U=1-H_Y-H_Z+z$. Suppose $U\le u'$. At $Y$ we then have $H=H_Y>a'$ and $0\le z<H-a'$. In particular $b<2K$. Take $\delta$ to be the absolute arm imbalance here. By (4),

$$
3\delta^2/4\le -B_\kappa(H)<-B_\kappa(a')=0.01444125700825,
$$

so $\delta<0.14<1-2\kappa$ and the coefficient $5/4$ is available.

Let $T$ count the near vertices on the arm from $Y$ to $Z$ excluding $Y$. The first $v=T-nz$ are exclusive to $Y$ and satisfy §2.2. With $V,A$ as in (5), set

$$
R=a'-3H/4-\delta/4>0.003887,\qquad
S=a'+1/2-\kappa-H-\delta/2.
$$

We have $R\ge S$ because $H>a'>2(1-2\kappa)$. Using $T/n\ge(H-\nu-\delta)/2$ gives

$$
V\ge R-\nu/4,\qquad
A+V\ge (b-2K+2T)/(2n)-z\ge S .
$$

In the second estimate, the $1/2$ in $K<\kappa n-1/2$ cancels the loss from the central vertex. Hence $V^2\ge R^2-R\nu/2$ and $\min(V,(A+V)_+)\ge(S-\nu/4)_+$. Use $2y_+^2\ge4py-2p^2$ and $R\le a'/4$. The remaining coefficient of $\nu$ is at least $(1-x')/2-a'/8-p>0.214$. Together (4) and (5) imply

$$
0>B_\kappa(H)+5\delta^2/4+R^2+4pS-2p^2 .
$$

Yet with $L=H-0.377824$ and $M=\delta-0.039676$ the right side is exactly

$$
0.000001459864+\frac5{16}(L+3M/5)^2+\frac65 M^2 .
$$

Thus $U>u'$.

Return to $X$, with $H=H_X$. For $\mathcal U$ let $j_i=t_i-v_i$, $j=j_1+j_2$, $D'=(j_1-j_2)/(2n)$. We now have $j<u$ because $H<x'<2u'$. Combining (7) with (9) yields

$$
0\ge n^2[F(H,U)+(D')^2]-5J+n(-2H-1/2+6U)-7/4 ,
$$

where

$$
F(H,U)=H^2+\kappa H-5HU+b_\kappa+(2-4\kappa)U+4U^2 .
$$

If $J>0$, say $v_1<k$ in (7), then $j_1>u-v_1>u-j/2$, so $n|D'|>u-j$. The analogous estimate holds on arm two. It follows that

$$
(D')^2-5J/n^2>(2u'-x')^2-\frac54(3x'/2-5u'/2)^2>0.0035.
$$

For $J=0$ the term is already nonnegative. The linear and constant remainder exceeds $0.107014n-7/4>0$. In the difference

$$
F(H,U)-F(H,u')=(U-u')[2-4\kappa-5H+4(U+u')]
$$

the bracket exceeds $2-4\kappa-5x'+8u'=0.186687>0$. Therefore

$$
F(H,U)>F(H,u')=(H-0.389459)^2+0.000001206363>0.
$$

This contradiction completes the short case.

## 5. The remaining case and two radius bounds

There is now an intermediate vertex exclusive to $Y$ on $YZ$ whose distance from $Y$ is **at least** $b_Y/2$. In particular the equality case is included. We return to $c=0.4141$.

### 5.1. All exclusive radii at X are small

For any intermediate vertex $p$ exclusive to $P$ on $PR$, scale $|PR|=1$ and put $r=|Pp|/b_P$. We have $b_P=\sin R$ and $|Rp|\ge b_R=\sin P$. The cosine law with $\angle PpR\ge\pi-S$ gives

$$
G_{P,R,S}(r)=r^2\sin^2R+2r\sin R\sin P\cos S-\cos^2P\le0 .
\tag{10}
$$

This expression increases strictly for $r\ge0$. Put

$$
\alpha=\frac{\sin Y\cos X}{\sin Z},\qquad
1-\alpha=\frac{\sin X\cos Y}{\sin Z}.
$$

Both quantities are positive and $\cos X\le\alpha$. Consequently

$$
\frac{\cos^2Y}{\sin^2Z}=\frac{(1-\alpha)^2}{\sin^2X}
\le\frac{1-\alpha}{1+\alpha},\qquad
\sin^2Y\ge(1+\alpha)/2 ,
$$

where the second assertion follows by bounding $\cot^2Y$ with the first. Our case assumption implies $G_{Y,Z,X}(1/2)\le0$, so $1/4+\alpha\le\cos^2Y/\sin^2Z$. Thus $4\alpha^2+9\alpha-3\le0$, giving $0<\alpha<0.295$.

We have $G_{X,Y,Z}(r)\ge G_{X,Z,Y}(r)$ for $r\ge0$, since $\sin Y\ge\sin Z$ and $\cos Z\ge\cos Y$. Thus $G_{X,Z,Y}(r)\le0$ for the exclusive radii on either arm at $X$. Write $\sigma=\max_{p\in\mathcal U}r_p/b_X$. We obtain

$$
\sigma^2+2(1-\alpha)\sigma\le\frac{\cos^2 X}{\sin^2 Z}
=\frac{\alpha^2}{\sin^2Y}\le\frac{2\alpha^2}{1+\alpha}.
$$

For $\sigma=0.09$ the difference between the leftmost and rightmost expressions decreases with $\alpha$ and equals $31/51800>0$ at $\alpha=0.295$. Dropping $\sigma^2$ also gives

$$
\sigma<0.09,\qquad \sigma\le\frac{\alpha^2}{1-\alpha^2}.
\tag{11}
$$

### 5.2. A trade-off on the arc XY

Every intermediate vertex $y$ of $XY$ with $|Yy|\ge b_Y/2$ satisfies

$$
r_y<(1-2\sigma)b_X .
\tag{12}
$$

Otherwise scale $|XY|=1$, put $k=1-2\sigma$, and use $r_y\ge k\sin Y$. Since $2\sin Y\cos Z=\sin X+\sin(Y-Z)\ge\sin X$, the cosine law implies

$$
\begin{aligned}
1&\ge k^2\sin^2Y+\sin^2X/4+k\sin Y\sin X\cos Z\\
 &\ge k^2(1+\alpha)/2+(1/4+k/2)(1-\alpha^2).
\end{aligned}
$$

The last expression increases with $k$ and is concave in $\alpha$. On $[0,1/50]$ use $k\ge49/50$ from (11), and on $[1/50,59/200]$ use $k\ge41/50$. Its excess over $1$ at the two endpoints of each interval is respectively $1101/5000$, $57377/250000$, $133/50000$, $15177/400000$. This proves (12).

We also need that every vertex $y$ exclusive to $Y$ on the arm toward $X$ has $|Yy|<b_Y/2$. This is immediate at $Y$ itself. For an intermediate vertex, in the same scale let $r=|Yy|$ and $w=|Xy|\ge\sin Y$. Since $Z\le Y$ and $Y>\pi/4$,

$$
1\ge r^2+w^2+2rw\cos Z\ge r^2+\sin^2Y+2r\sin Y\cos Y ,
$$

whence

$$
r\le\frac{\cos Y}{\sqrt{1+\sin^2Y}+\sin Y}
<\frac{\sqrt3-1}{2}<\frac{\sin X}{2}=\frac{b_Y}{2}.
$$

## 6. Four parameters and the constraint from the second support

Set

$$
x=0.40738,\qquad u_0=1-2x=0.18524,\qquad D=x-u_0=0.22214.
$$

First, every support satisfies

$$
H_P<x-1.4\nu .
\tag{13}
$$

This is immediate for $H_P\le0.2$ since $n\ge36$. Otherwise $b<2K$ by (1). We have $H_P<2c$, $B_c'(H)=c-H/2$ and $B_c(x)=4919/10^{10}>0$. Thus (4) implies $H_P<x$. With $\Delta=x-H_P$ the same inequality gives

$$
(c-x/2+\Delta/4)\Delta>(1-x+\Delta)\nu/2 .
$$

Since $(1-x)/2>1.4(c-x/2)$ and $1/2>1.4/4$, this proves (13). In particular $b>cn$ for every support.

At $X$ let $w=1+w_1+w_2$ be the size of $\mathcal V$ with arm counts $w_i$, and write $W=w/n$. By §3, $v_i\le w_i\le t_i$. Write $\ell_i=t_i-w_i$. Among the last $\ell_1$ near vertices on the first arm, let $s$ count those with $|Yy|<b_Y/2$. Define

$$
e=W-U,\qquad l=(\ell_1+\ell_2)/n,\qquad
t=|\ell_1-\ell_2|/n,\qquad q=(\ell_1-\ell_2-s)_+/n .
$$

Here $H=H_X=U+e+l$. Since $U\ge1-H_Y-H_Z$, (13) gives

$$
e\ge0,\qquad 0\le q\le t\le l,\qquad e+l\le D .
\tag{14}
$$

Put $d_1=t_1-v_1$, the number near both $X$ and $Y$, and let $\theta=(d_1-s)/n$. We have

$$
0\le\theta\le e+(l-t)/2+q
$$

because $d_1-s=w_1-v_1+\ell_1-s$ and $\ell_1-s\le\min(\ell_1,\ell_2)+nq$.

**A stronger lower bound on $U$.** Put

$$
R=x/4-e-(l-t)/2-q,\qquad k=3.45,\qquad U_*=u_0+kR_+^2.
$$

We claim that

$$
U>U_*+1.95\nu .
\tag{15}
$$

Let $T$ count the vertices near $Y$ on the arm toward $X$, excluding $Y$. The first $T-d_1$ are exclusive to $Y$ and hence within radius $b_Y/2$ by §5.2. The $s$ vertices counted above also meet this condition and are distinct from these exclusive vertices. Monotonicity ensures the first $T-n\theta$ positions meet it. Thus the first gain in (5) applies at $Y$ when $b<2K$.

Let $\Delta=x-H_Y$. If $\Delta\ge0.052$, then $\Delta>kR_+^2+0.55\nu$ since $R\le x/4$ and $0.052>k(x/4)^2+0.55/36$. Otherwise $H_Y>0.35$ and $K<b<2K$. Use the signed imbalance $\delta$ at $Y$ with the arm toward $X$ listed first. With $A=(H_Y-\nu)/4-\theta$ the first gain is $(A+\delta/4)_+^2$. Completing the square gives

$$
3\delta^2/4+(A+\delta/4)_+^2\ge gA_+^2,\qquad g=12/13 .
$$

Indeed for $A>0$ the minimum is attained at $\delta=-4A/13$ and for $A\le0$ the bound is immediate. Using (4), $B_c(x)>0$ and the estimate on $\theta$ gives

$$
(c-x/2+\Delta/4)\Delta>
(1-x+\Delta)\nu/2+g\big(R-(\Delta+\nu)/4\big)_+^2 .
$$

For $\eta=(\Delta+\nu)/4\le x/4$,

$$
(R-\eta)_+^2\ge R_+^2-(x/2)\eta+\eta^2 .
$$

If $R\ge\eta$ expand and use $R\le x/4$. Otherwise the right side is at most $2\eta^2-(x/2)\eta\le0$. Substitute this bound. Collect the terms in $\Delta$ on the left, bound $\Delta^2\le0.052\Delta$ there, and discard the nonnegative mixed and $\nu^2$ terms on the right. With

$$
J_0=c-x/2+gx/8+(1/4-g/16)\cdot0.052
$$

we get

$$
J_0\Delta>gR_+^2+[(1-x)/2-gx/8]\nu .
$$

The differences $g-kJ_0=321/650000$ and $(1-x)/2-gx/8-0.55J_0=66447/650000$ are positive. Thus in either case $\Delta>kR_+^2+0.55\nu$. Combining this with (13) for $Z$ and $U\ge1-H_Y-H_Z$ proves (15). We have related the counts at two supports through their shared vertices. No intersection counts from different supports have been added.

## 7. Two separate applications of the block inequality

### 7.1. The exclusive block

In (6) for $\mathcal U$ use

$$
m_1=\ell_1,\qquad m_2=\max(\ell_2,\ell_1-s)=\ell_2+nq .
$$

To justify the extra entries, at an exclusive vertex on arm $i$ the last $\ell_i$ near vertices of the same arm give distinct forward distances absent from the outside targets, by (2). Each is at least $(1/3-\sigma)b_X>2\sigma b_X$, hence longer than all chords of $\mathcal U$.

There is an alternative for an exclusive vertex $p$ on arm two. The $\ell_1-s$ vertices $y$ on arm one that fail the half-altitude test at $Y$ satisfy $b_X/3\le r_y<(1-2\sigma)b_X$ by (12). Thus

$$
2\sigma b_X<|py|<(1-\sigma)b_X ,
$$

so their lengths lie strictly between the internal lengths of $\mathcal U$ and the outside distances in that row. They are distinct. Indeed for any later such $y'$ put the origin at $X$ and let $f$ be the unit vector from $y$ to $y'$. Since $\angle Xyy'\ge\angle XyY\ge\pi-Z$ and $Z\le\pi/3$,

$$
y\cdot f\ge r_y\cos Z\ge b_X/6>r_p\ge p\cdot f .
$$

Expanding the squared distances gives $|py'|>|py|$. The two alternatives on arm two may overlap, so we take their maximum.

Put $\Delta_v=|v_1-v_2|$. In (6) take $k_i=\lfloor\Delta_v/2\rfloor$ on the arm with more exclusive vertices and zero on the other. The gain from the cut, ignoring the extra $nq$ entries for the moment, is at least

$$
k_i(\Delta_v-k_i-1)\ge\Delta_v^2/4-\Delta_v/2 ,
$$

since $t_i-\ell_i=w_i\ge v_i$. If $v_2\ge v_1$ at least $v_2-k_2\ge(u-1)/2$ rows retain the extra $nq$ entries. If $v_1>v_2$ the second arm is untouched and $|\ell_1-\ell_2-nq|\le nt$. Thus in both cases

$$
v_1\ell_1+v_2\ell_2+(v_2-k_2)nq
\ge (u-1)n(l+q)/2-\Delta_v nt/2 .
$$

Together with the gain just computed, the terms involving $\Delta_v$ are bounded below by $\Delta_v^2/4-\Delta_v(nt+1)/2\ge-(nt+1)^2/4$. We obtain

$$
L_u\ge (u^2+h-u-1)/2+(u-1)n(l+q)/2-(nt+1)^2/4 .
\tag{16}
$$

### 7.2. The block of radius less than one third of the altitude

Use this block only when $l\le u_0+e$. By (15), $l<W$, so $\ell=\ell_1+\ell_2<w$. Apply (7) to $\mathcal V$ with $j_i=\ell_i$, using $W>u_0+e$ in the loss term. This gives

$$
L_w\ge(w^2+h-w-1)/2+\ell^2/4-\ell
-n^2(1.5l-u_0-e)_+^2/4 .
\tag{17}
$$

### 7.3. Finite corrections and the three necessary inequalities

Put $a=2-3c$, $b_0=c^2-2c+1/2$. Equation (9) with $\kappa=c$ applies since $n-h>cn$ by (13).

For $m=w$, use (17) with $S=U+e$, $d=l$ and $|j_1-j_2|=nt$. The coefficient of $U$ in the term multiplied by $n^2$ is $a-3l\ge a-3D>0$. Substituting (15) in that term leaves a linear and constant remainder

$$
n[4W-2l-1/2+1.95(a-3l)]-7/4
\ \ge\ n[4u_0-x-1/2+1.95(a-3x/2)]-7/4>0 ,
$$

since $2l<l+W=H<x$ and $n\ge36$.

For $m=u$, use (16) with $S=U$, $d=e+l$ and discard the nonnegative $(j_1-j_2)^2/4$. The corresponding coefficient is $a-3e-l/2+5q/2\ge a-3D>0$. Substituting (15) as before leaves

$$
\begin{aligned}
& n[4U+3e+l/2-1/2-5(t+q)/2+1.95(a-3e-l/2+5q/2)]-3\\
&\qquad\ge n[4u_0-1/2+1.95a-3.5D]-3>0
\end{aligned}
$$

by $t\le l$, $q\ge0$, $e+l\le D$ and $n\ge36$.

We may now divide by $n^2$ and drop the positive remainders. Combining the two results with (13) and (15) gives the necessary conditions

$$
\begin{aligned}
A={}&b_0+(a-3l)(U_*+e)+cl+l^2+t^2/4\\
   &\quad-5(1.5l-u_0-e)_+^2/4\le0 &&\text{if }l\le u_0+e,\\
B={}& b_0+c(e+l)-(e+l)^2/4\\
   &\quad+(a-3e-l/2+5q/2)U_*-5t^2/4\le0 &&\text{always},\\
C={}&U_*+e+l-x\le0 &&\text{always}.
\end{aligned}
\tag{18}
$$

## 8. An exact certificate over the full parameter domain

The domain (14) is the simplex with ordered vertices

$$
(0,0,0,0),\quad (D,0,0,0),\quad (0,D,0,0),\quad (0,D,D,0),\quad (0,D,D,D).
$$

Indeed the barycentric coordinates are $1-(e+l)/D$, $e/D$, $(l-t)/D$, $(t-q)/D$, $q/D$, in that order. The [certificate tree](outputs/paralel57/agac.json) subdivides this simplex. An internal node $[i,j,L,R']$ uses zero-based vertex indices. Replace vertex $i$ by the midpoint of vertices $i,j$ for the left child $L$, and replace vertex $j$ by that midpoint for the right child $R'$. In the parent coordinates these children are respectively the regions $\lambda_i\le\lambda_j$ and $\lambda_i\ge\lambda_j$. Their union covers the parent, including equality.

A leaf gives three nonnegative integers of positive sum. Normalize them to sum to one and denote them by $\alpha,\beta,\gamma$. If $\alpha>0$ the check requires $l\le u_0+e$ at every leaf vertex, hence throughout that leaf by affinity. Consequently (18) would imply $\alpha A+\beta B+\gamma C\le0$ at any feasible point in the leaf.

Use local barycentric coordinates $\lambda_i$ and vertices $z_i$ of a leaf. Write $J=1.5l-u_0-e$ and let

$$
P=\sum_i\lambda_i R(z_i)_+,\qquad
Q=\sum_i\lambda_i J(z_i)_+.
$$

Here $R=x/4-e-(l-t)/2-q$ as in §6. Throughout the leaf,

$$
R_+^2\ge 2RP-P^2,\qquad J_+^2\le Q^2 .
$$

The first follows from $P\ge0$ and completing the square, the second from convexity of the positive part. In (18) the coefficients of $U_*$ are positive, while the coefficient of $J_+^2$ is nonpositive. Replacing $U_*$ by $u_0+k(2RP-P^2)$ and $J_+^2$ by $Q^2$ therefore gives a **lower** bound for the weighted sum. This lower bound is a polynomial of degree at most three in the $\lambda_i$. Homogenize it to a cubic $G$ by multiplying each term of degree $d$ by $(\sum_i\lambda_i)^{3-d}$. On the simplex the value is unchanged.

For each triple of coordinate unit vectors $i,j,h$, including repeated indices, define

$$
T_{ijh}=
\frac{G(i+j+h)-G(i+j)-G(i+h)-G(j+h)+G(i)+G(j)+G(h)}6 .
$$

Polarization gives $G(\lambda)=\sum_{i,j,h}T_{ijh}\lambda_i\lambda_j\lambda_h$, summed over ordered triples. The coefficients are symmetric. To reproduce the finite check one may use the [direct trilinear expansion](outputs/paralel57/kutup.py) or the [integer finite-difference calculation](outputs/paralel57/fark.py). Both traverse the tree, verify the conditions on the leaf weights and evaluate the same coefficients. From the repository root run

~~~sh
python3 -B outputs/paralel57/kutup.py
python3 -B outputs/paralel57/fark.py
~~~

There are 202 leaves and $\binom73=35$ unordered triples with repetition per leaf. All 7,070 rational coefficients are positive, with minimum

$$
\frac{1112757399687}{80000000000000000}.
$$

Since the ordered products $\lambda_i\lambda_j\lambda_h$ are nonnegative and sum to one, $G$ is strictly positive on every closed leaf. Thus $\alpha A+\beta B+\gamma C>0$ there, contradicting (18). The subdivision covers all real parameter values allowed by (14). Together with §4 this exhausts both cases and contradicts (1). As $K$ is an integer, the stated ceiling follows. $\square$
