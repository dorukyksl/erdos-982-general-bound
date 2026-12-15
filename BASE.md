# Appendix A. A preliminary bound for all orders

**Claim.** Write $d_p$ for the number of distinct positive distances from $p$ to the other vertices of a strictly convex planar $n$-gon, and $K=\max_p d_p$. For $n\ge4$ we have $K\ge\lceil 2n/5\rceil$.

## A.1. Counting changes of order

Let $T=\sum_p d_p$. Each positive distance at a vertex determines a class of targets. Sum over classes, retaining the vertex as part of the index. If a class has size $r$, it contributes $\binom r2$ to the number $Z$ of equal-distance pairs with a specified vertex as observer. Let $S$ count classes of size one, and let $H$ be the sum of $\binom{r-2}{2}$ over classes with $r\ge4$.

For a side $pq$, let $I_{pq}$ count unordered pairs of vertices whose distances have strictly opposite orders at $p$ and $q$. The side's own endpoints can occur in the pair. Put $B=\sum I_{pq}$ over all sides. For fixed targets their perpendicular bisector meets the boundary exactly twice. It cuts the interior because the two targets are in opposite open half-planes. Each intersection is either a tie at a vertex or a strict reversal on an open side, since the difference of squared distances is affine in the observer. Consequently $B+Z=n(n-1)$. Now $\binom r2=2r-3+(r-2)(r-3)/2$ and $\sum r=n(n-1)$ give

$$
3T=n(n-1)+B+S+H.
$$

## A.2. A side of the polygon

Exclude $p,q$ from the target list temporarily. Rank the other targets by their two distances, using the ranks in the full positive lists at $p$ and $q$, increasing from one. The $n-2$ rank pairs are distinct. Two points with both distances equal would lie on opposite sides of the line $pq$, whereas all remaining vertices lie on the same side.

Let $J$ count reversals on this reduced list. Delete one target per reversal, allowing repeated deletions of the same target. The remaining pairs form a chain in the coordinatewise order. Their coordinate sums are distinct integers between $2$ and $d_p+d_q$. If cell $(1,1)$ is unoccupied, sum $2$ cannot occur. Let $\epsilon$ be the indicator of this condition. Thus

$$
n-2-J\le d_p+d_q-1-\epsilon.
$$

Put $C(p,q)=\#\{z\ne p,q: |pz|<|pq|\}$ and $c_{pq}=C(p,q)+C(q,p)$. The reversals involving an endpoint of the side are exactly $1+c_{pq}$. Adding them back and summing gives

$$
 I_{pq}\ge n-d_p-d_q+c_{pq}+\epsilon,\qquad
 5T\ge 2n^2-n+S+H+\sum_{pq}(c_{pq}+\epsilon_{pq}).
$$

## A.3. Paying for the exceptional sides

Call a side exceptional if its summand vanishes. It is shortest at both endpoints, and cell $(1,1)$ supplies an equilateral triangle $pqx$ of side $d=|pq|$. This third vertex is unique. If $x$ is adjacent to either endpoint, the triple is consecutive. Its middle vertex has exterior turn $120^\circ$. All turns are positive and total $360^\circ$, so at most two vertices can play this role for $n\ge4$. Each accounts for at most two exceptional sides. Set aside these at most four sides.

For every remaining exceptional side, denote the neighbors of $x$ by $r,s$ in the order that gives the fan $r,p,q,s$ at $x$. If $|xr|\le d$, then $|pr|\ge d$ implies

$$
 \cos\angle rxp=\frac{|xr|^2+d^2-|pr|^2}{2|xr|d}\le\frac12.
$$

Likewise $|xs|\le d$ would give $\angle qxs\ge60^\circ$. Both cannot hold because $\angle pxq=60^\circ$ and the interior angle at $x$ is less than $180^\circ$. Assign $pq$ to a longer incident side, say $xr$, at its endpoint $x$. That side is nonexceptional.

If $k>0$ such assignments arrive at $xr$ from $x$, their $k$ distinct sides avoid $x$. They lie in a path and therefore use at least $k+1$ vertices, all strictly closer to $x$ than $r$ is. Hence $C(x,r)\ge k+1$. Assignments at the other endpoint are counted in $C(r,x)$. Each nonexceptional side thus contributes at least one plus its number of assignments, even if it receives none. The sum over the sides is at least $n-4$. Consequently $5T\ge 2n^2-4$. For $n\ge5$, $5K\ge 2n-4/n$ and integrality give $5K\ge 2n$. For $n=4$ the same estimate gives $5K\ge7$, hence $K\ge2$. This proves the claim.
