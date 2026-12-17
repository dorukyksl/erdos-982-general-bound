# Verification record

## Version 1.4 · 1661/4000

The reference Lean source is [commit 26f26fa](https://github.com/dorukyksl/erdos-982-lean/tree/26f26faceb5fce13354a0d599af9984e192d88c6), released as [Lean v1.2](https://github.com/dorukyksl/erdos-982-lean/releases/tag/v1.2). `Hull61.pinned` and `Pinned41525.realBound` depend only on propositional extensionality, classical choice and quotient soundness.

* [Palomar full mechanical preflight](https://github.com/dorukyksl/erdos-982-lean/actions/runs/49817234935): Comparator with the Lean kernel, con-ron and nanoda accepted the solution with no errors or warnings. This is a mechanical check, not a registry entry or peer review.
* [Exact replay](41525/replay.log): `python3 -B verification/41525/replay.py --lean ../erdos-982-lean` parses all 156,929 leaves and 3,083 cell theorems from the Lean sources, rejects two altered files as negative controls, rechecks the 1,024 bilinear comparisons of the short case and audits every leaf with rational arithmetic. Add `--regenerate` to rebuild the certificate tree from scratch.
* The Python programs check the arithmetic independently. The formal theorem itself needs no Python execution.

## Version 1.3 · 0.41508

The reference Lean source is [this fixed commit](https://github.com/dorukyksl/erdos-982-lean/tree/192b3ab9886000a32c1420cd569696627e0f17a3). [The printed statements](theorems.log) are read from the compiled Solution module. Their only reported axioms are propositional extensionality, classical choice and quotient soundness.

The original working tree used finer-grained files than the public proof. It was checked before grouping the same arguments into the public modules. The archived logs distinguish the two layouts.

* [Clean build of the cyclic result](fresh-build.log). This build reconstructed the certificate from explicit integer witnesses, recompiled the proof in a new directory and checked the exported result.
* [Cyclic export](cyclic-export.log) and [unordered-set export](hull-export.log). The Lean checker, Lean4Lean and Nanoda were used on exported declarations. They check a common proof, not three different mathematical arguments. Declaration totals may differ between checkers.
* [Rational replay](rational-replay.log). A separate exact rational calculation audited all 10,907 leaves. The formal theorem itself needs no Python execution.
* The formalization and the paper follow the same geometric argument. The short branch uses an equivalent integer cut, and a binary tree with tangent witnesses handles the long branch in Lean. The two older Python runs use different subdivisions.

To reproduce the public proof, use the commands in the [Lean project](https://github.com/dorukyksl/erdos-982-lean/tree/192b3ab9886000a32c1420cd569696627e0f17a3). The Challenge is a comparison target with intentional placeholders. The Solution and its dependencies carry the proofs.
