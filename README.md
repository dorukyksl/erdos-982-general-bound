# A 1661/4000 lower bound for pinned distances in convex polygons

**Doruk Yüksel · 17 December 2026 · Research preprint for independent review**

Let $P$ be any set of $n\ge3$ points in strictly convex position in the real Euclidean plane. Write $D_p$ for the number of distinct positive distances from $p$ to other points of $P$. The following bound is proved in Lean 4.

$$
\boxed{\max_{p\in P}D_p\ \ge\ \left\lceil\frac{1661}{4000}n-\frac12\right\rceil.}
$$

Here $1661/4000=0.41525$. For example, the bound gives at least 4,152 distinct distances from some vertex of every convex 10,000-gon. The conjecture in [Erdős Problem #982](https://www.erdosproblems.com/982) asks for 5,000 in this example. The full problem remains open in this work.

[Publication times and signed receipts](timestamps/README.md) · [Formal proof of 0.41525](https://github.com/dorukyksl/erdos-982-lean/tree/26f26faceb5fce13354a0d599af9984e192d88c6)

## Version 1.4 · The coefficient 1661/4000

[Preprint (PDF)](Yuksel-41525.pdf) · [LaTeX source](paper41525.tex) · [Two statements](https://github.com/dorukyksl/erdos-982-lean/blob/26f26faceb5fce13354a0d599af9984e192d88c6/Challenge.lean) · [Solution](https://github.com/dorukyksl/erdos-982-lean/blob/26f26faceb5fce13354a0d599af9984e192d88c6/Solution.lean) · [Lean release v1.2](https://github.com/dorukyksl/erdos-982-lean/releases/tag/v1.2) · [Exact replay](verification/41525)

* **Hull61.pinned** applies to an unordered finite set in the ordinary real Euclidean plane. Each point lies outside the convex hull of all other points.
* **Pinned41525.realBound** takes the vertices in either cyclic orientation with strict determinant signs. The long case keeps separate contributions from two lists of outside observers, and the short case refines the opposite orientation. A Lean certificate covers all remaining real parameters with 156,929 terminal boxes, checked by kernel reduction.
* Both theorems depend only on `propext`, `Classical.choice` and `Quot.sound`. The [Palomar full mechanical preflight](https://github.com/dorukyksl/erdos-982-lean/actions/runs/49817234935) of the Lean commit passed with the Lean kernel, con-ron and nanoda.
* The two ceiling formulas first differ from version 1.3 at $n=112$, where the guarantee rises from 46 to 47. With the Lean checkout in a sibling directory, `python3 -B verification/41525/replay.py --lean ../erdos-982-lean` repeats the rational audit of every leaf and compares it with the Lean sources ([log](verification/41525/replay.log)).

## Version 1.3 · Full formalization of 0.41508

[Unified preprint (PDF)](Yuksel-41508-Verification.pdf) · [LaTeX source](paper.tex) · [Two statements](https://github.com/dorukyksl/erdos-982-lean/blob/192b3ab9886000a32c1420cd569696627e0f17a3/Challenge.lean) · [Solution](https://github.com/dorukyksl/erdos-982-lean/blob/192b3ab9886000a32c1420cd569696627e0f17a3/Solution.lean) · [Lean release](https://github.com/dorukyksl/erdos-982-lean/releases/tag/v1.1)

* **Hull59.pinned** applies to an unordered finite set in the ordinary real Euclidean plane. Each point lies outside the convex hull of all other points. The conclusion uses the natural-number ceiling and counts the finite image of the distance map.
* **Pinned41508.realBound** takes the vertices in clockwise or counterclockwise order with strict determinant signs. Its proof includes the geometric reduction and a Lean certificate covering all remaining real parameters with 10,907 terminal boxes. There is no unproved reduction hypothesis in either theorem.
* [Appendix B](appendixB/PROOF.md) gives a shorter lower bound with coefficient $(17-2\sqrt6)/30$. The [formal proof](appendixB/Metric59.lean) uses [Main59](appendixB/Main59.lean) and the first part of the linked Lean repository. For this optional check, copy both files to the root of the pinned Lean checkout, build the project, then run `lake env lean -o Main59.olean Main59.lean` followed by `lake env lean Metric59.lean`.
* The [verification record](verification/README.md) describes the checks. The Lean source code in the separate repository is licensed under CC BY-NC-SA 4.0. No new licence is granted for the manuscripts.

## Earlier versions and reproduction

**Version 1.2.** [Written proof and short case (PDF)](Yuksel-41508-Outside.pdf) · [Proof of the 0.41508 bound](OUTSIDE.md) · [Short case](SHORT.md)

Vertices near one support force extra equalities among the outside targets of the other supports. The two counts at these supports remain separate. The short case uses eight quadratic comparisons, checked by [symbolic calculation](outputs/paralel58g/ilk.py) and [rational elimination](outputs/paralel58g/ikinci.py). For the other case, [integer](outputs/paralel58son/tam.py) and [rational](outputs/paralel58son/kesir.py) calculations cover the real parameter region in 23,535 and 7,025 terminal boxes. See the [run log](outputs/paralel58son/denetim.log), [selected real inequalities in Lean 4](outputs/paralel58son/Outside58.lean) and [Lean log](outputs/paralel58son/lean.log).

**Version 1.1.** [English addendum (PDF)](Yuksel-41488-Addendum.pdf) · [Proof of the 0.41488 bound](ADDENDUM.md) · [Shared arc lemma](SHARED.md)

The addendum uses Sections 1–5 of the original preprint and introduces a bound on overlaps between two lists of distances. Two exact box calculations exclude the remaining conditions on all real parameter values. The respective calculations have 17,543 and 5,442 terminal boxes. See the [integer code](outputs/paralel58/tam.py), [rational code](outputs/paralel58/kesir.py) and [output](outputs/paralel58/denetim.log).

**Version 1.0, coefficient 0.4141.** [Original preprint (PDF)](Yuksel-4141.pdf) · [English proof](PROOF.md) · [Appendix A](BASE.md)

* [Main argument in Turkish](outputs/paralel57/ISPAT.md) and [the preliminary two-fifths bound in English](BASE.md).
* [Geometric compression](outputs/paralel57g/ACI.md), [short-arm case](outputs/paralel57h/KORUMA.md), [nested sets](outputs/paralel57i/KESIM.md) and [assigning the chords](outputs/paralel57j/HAKEM.md).
* [Four-variable certificate](outputs/paralel57/agac.json) and [a separate three-variable reduction](outputs/paralel57i/KUTU.md). The two calculations share geometric ingredients.
* [Lean 4 tree calculation](outputs/paralel57/Grid57.lean), [selected real inequalities](outputs/paralel57/Numbers57.lean) and [compilation log](outputs/paralel57/lean.log).

The version 1.0 proof counts the changes in the order of distances to outside targets along the boundary. Applying the count separately to two nested sets gives constraints on the same four real parameters. The certificate partitions the full parameter simplex into 202 closed pieces and checks 7,070 positive rational coefficients. No sampling of polygons is used to infer the bound.

From the root of a clean checkout, using Python 3.9 or later and SymPy 1.13.1, run

~~~sh
python3 -B verify.py
~~~

For the integer calculation alone, using Lean 4.36.0, run

~~~sh
lean -j2 outputs/paralel57/Grid57.lean
~~~

To compile the two earlier arithmetic checks, supply a built Mathlib checkout at revision fc4f59e577feb1a4956671bc04ac18aaaf8cd842 and the Lean 4.36.0 binary directory.

~~~sh
python3 -B outputs/paralel57/lean.py --mathlib /path/to/mathlib --bin /path/to/lean/bin
python3 -B outputs/paralel58son/lean.py --mathlib /path/to/mathlib --bin /path/to/lean/bin
~~~

**Scope.** The Python programs in this repository reproduce the earlier exact arithmetic checks. For the complete geometric proof, see the linked Lean repository. Kernel acceptance concerns the stated propositions. No claim is made here of peer review, priority or the conjectured half bound.

## Context and disclosure

The problem concerns the maximum at a single vertex. See [Nivasch, Pach, Pinchasi and Zerbib](https://arxiv.org/abs/1207.1266), [Kominers](https://scottkom.com/assets/articles/Kominers_Distinct_Distances_from_a_Vertex.pdf), and [Puniru's December 2026 note, Theorem 1.1](https://github.com/Puniru01/erdos-982-note/blob/367255b5b1ded882e1b4fbfaae6600fba40fb9d3/01-General-Bounds/GeneralBounds.tex#L52-L59). The coefficients 0.41508 (version 1.3) and 0.41525 (version 1.4) exceed the 0.41 coefficient stated in that last uniform bound. Puniru's [separate large-order manuscript](https://github.com/Puniru01/erdos-982-note/blob/367255b5b1ded882e1b4fbfaae6600fba40fb9d3/05-Large-Orders-Working-Paper/REVIEW.md) proposes a stronger asymptotic result. This proof does not rely on that manuscript. No priority claim or external peer review is implied.

Doruk Yüksel directed the investigation. OpenAI ChatGPT and Codex, including parallel agents, developed mathematical arguments, prepared text, implemented checks and assisted with internal review. The computations are reproducible. The human author does not claim independent personal verification of every step.

The earlier [14–21 vertex project](https://github.com/dorukyksl/erdos-982) concerns a different partial result.
