# A lower bound for pinned distances from three contacts

**Doruk Yüksel · 15 December 2026 · AI-assisted research note**

Let $P$ consist of $n\ge3$ points in strictly convex position in the Euclidean plane. Let $K$ be the maximum, over the points of $P$, of the number of different distances to the other points. Then

$$
\boxed{K>\frac{17-2\sqrt6}{30}n-\frac12+\frac{\sqrt6}{12}.}
$$

The formal statement is [Contact59.realBound](Metric59.lean), using the standard Euclidean metric on the real plane and either cyclic orientation. The proof below gives a short scalar argument with a separate elementary treatment of the very small orders. The formal proof uses a preliminary row estimate instead and also establishes constraints on hypothetical counterexamples to a stronger bound.

## 1. Choosing a contact

Suppose the displayed inequality fails. Then $2K<n$. The centre of a smallest enclosing disk is in the convex hull of the points on its circle. Indeed, otherwise moving the centre slightly toward its nearest point in that hull decreases the maximum radius. Two antipodal points on the circle would divide the boundary into two paths on which distances from either endpoint increase strictly. The longer path would already give at least $n/2$ distinct distances.

In the absence of an antipodal pair, triangulate the hull of the points on the circle. Its centre cannot lie on a chord with two endpoints on the circle. Thus there are three contacts forming an acute triangle containing the centre in its interior. For a contact $A$ call a vertex near if it is strictly closer to $A$ than the altitude of this triangle at $A$. Include $A$ itself.

Every vertex is near some contact. For an intermediate vertex $q$ of the boundary path from $A$ to $B$ avoiding $C$, the angle $AqB$ is at least $\pi-C>\pi/2$. Consequently $|Aq|^2+|Bq|^2<|AB|^2$. The sum of the squares of the two altitudes at $A,B$ is $|AB|^2(\sin^2 A+\sin^2 B)>|AB|^2$, since $\sin^2 A+\sin^2 B=1+\cos C\cos(A-B)$. The distance from $q$ to $C$ exceeds the altitude at $C$ by separation across the line $AB$.

Choose a contact with at least $h\ge n/3$ near vertices. Denote it by $A$. The near vertices form a single interval, consisting of $A$ and two arms with $t,u$ vertices, where $h=1+t+u$. Indeed, on either boundary path between successive contacts every triple in order has an obtuse middle angle, since that angle contains the angle subtended by the two contacts. Distances from any point along that path increase strictly in either direction. The remaining $b=n-h$ vertices are called outside and occur consecutively.

## 2. Intersections forced by the rows

If necessary, temporarily increase the integer cap to $k=\max(K,\lceil b/2\rceil)$. For any two outside targets count only the intersection of their perpendicular bisector with the open boundary path between them that contains the near vertices. There is exactly one such intersection. The bisector separates the two targets and cuts the polygon in a segment meeting the interior. Each intersection is either a tie at a vertex or a strict reversal of their order across an open side. This follows from the affinity of the difference of squared distances.

For a near vertex $p$, let $a_p$ count the different distances to the outside targets. A vertex on an arm with $j$ further near vertices between it and the end of that arm satisfies $a_p\le k-j$. Indeed its $j$ forward distances are distinct. For any one of these forward targets $q$ and an outside target $z$, crossing diagonals give
$$
 |Aq|+|pz|>|Az|+|pq|.
$$
Thus $|pq|<|pz|$. At $A$ itself one has $a_A\le k-\max(t,u)$ directly.

Write $x_+=\max(x,0)$. At a near vertex the outside targets contribute at least $(b-a_p)_++(b-2a_p)_+$ equal pairs. To see this sum the lower bounds $(m-1)_++(m-2)_+$ on $\binom m2$ over distance classes. Across a side joining near vertices $p,p'$ there are at least $(b+1-a_p-a_{p'})_+$ strict reversals. In fact the two ranks of an outside target in those rows determine the target, since otherwise two points would be reflections in the side line. Deleting one endpoint of each reversal leaves a coordinatewise chain, with distinct rank sums between $2$ and $a_p+a_{p'}$.

Also use the rows of the outside vertices themselves. In their linear order the vertex at index $i$ starting at one contributes at least $(i-1-k)_+$ equal pairs among earlier targets and $(b-i-k)_+$ among later targets. These pairs use the chosen path because their targets lie on one side of the observer in this list. Thus the outside rows contribute at least $s(s-1)$ in total, $s=(b-k)_+$. All the counts above use the same intersection budget of $\binom b2$, without counting any intersection twice.

## 3. Telescoping and the coefficient

Put
$$
 F_j=(b+j-k)_+,\qquad G_j=(b+2j-2k)_+,\qquad V_j=F_j(F_j-1)+G_j^2 .
$$
A noncentral row with $j$ forward near targets and the side from that row toward $A$ contribute at least $F_j+G_j+G_{j+1}$. This is at least $(V_{j+1}-V_j)/2$ because $F$ increases by at most one and $G$ by at most two per step. Since $b\le2k$, $V_0=s(s-1)$. The two telescoping sums, the outside contribution and the row at $A$ contributing at least $(F_t+F_u)/2$ yield
$$
 F_t^2+G_t^2+F_u^2+G_u^2\le b(b-1).
$$

We check that raising the cap preserves the supposed failure. With $c=(17-2\sqrt6)/30$ and $a=1/2-\sqrt6/12$, the inequalities $0.4<c<0.404$ and $0.295<a<0.296$ follow by squaring. For $n\ge10$, $\lceil b/2\rceil\le(n+1)/3\le0.4n-0.3<cn-a$, since $b\le\lfloor2n/3\rfloor$. For $n=4,6,7,9$ the same conclusion $\lceil b/2\rceil<cn-a$ follows from the respective upper bounds $1,2,2,3$. For $n=3$ we have $K\ge1$. For $n=5,8$ the rank-pair injectivity on any side gives $n-2\le K^2$, hence $K\ge2,3$ respectively, proving the result at those orders.

In every remaining case the supposed failure gives $k\le cn-a<n/2$. Write $d=n-2k-1\ge0$. We have $F_t+F_u\ge d+b$ and $G_t+G_u\ge 2d$. Cauchy's inequality gives
$$
 (d+b)^2+4d^2\le2b(b-1),\qquad (5d+b)^2\le6b^2-10b<6(b-5/6)^2.
$$
Since $b\ge1$, taking square roots and using $b\le2n/3$ gives
$$
 5(n-2k-1)<(\sqrt6-1)b-5\sqrt6/6
 \le (\sqrt6-1)2n/3-5\sqrt6/6.
$$
Rearrangement gives $k>cn-a$, a contradiction. $\square$

The result is a partial lower bound. No claim of historical priority, independent peer review or a proof of the conjectured half bound is made. The author directed the project. OpenAI ChatGPT and Codex with parallel agents developed mathematical arguments, prepared Lean proofs, wrote the exposition and implemented internal checks.
