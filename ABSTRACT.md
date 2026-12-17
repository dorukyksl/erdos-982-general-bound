# A 1661/4000 lower bound for pinned distances in convex polygons

Doruk Yüksel · 17 December 2026

For a set of $n\ge3$ points in strictly convex position in the real Euclidean plane, some point determines at least $\lceil \tfrac{1661}{4000} n - 1/2\rceil$ distinct positive distances, where $1661/4000=0.41525$. This improves the coefficient 0.41508 of version 1.3. The proof uses the order of distances along the boundary and three contacts of a smallest enclosing disk. Short distances near one contact force additional equalities in the outside lists of the two other contacts; the improvement keeps separate contributions from these two lists and refines the treatment of the opposite orientation. A finite cover with 156,929 terminal boxes certifies the remaining real inequalities.

[The paper](Yuksel-41525.pdf) describes the formal verification. The [Lean project](https://github.com/dorukyksl/erdos-982-lean/tree/26f26faceb5fce13354a0d599af9984e192d88c6) proves the bound for unordered finite sets and for cyclically ordered polygons. The result is partial progress on [Erdős Problem 982](https://www.erdosproblems.com/982). The conjectured half bound remains open in this work. The research was developed with substantial assistance from OpenAI ChatGPT and Codex.
