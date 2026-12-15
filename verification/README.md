# Verification record

The reference Lean source is [this fixed commit](https://github.com/dorukyksl/erdos-982-lean/tree/192b3ab9886000a32c1420cd569696627e0f17a3). [The printed statements](theorems.log) are read from the compiled Solution module. Their only reported axioms are propositional extensionality, classical choice and quotient soundness.

The original working tree used finer-grained files than the public proof. It was checked before grouping the same arguments into the public modules. The archived logs distinguish the two layouts.

* [Clean build of the cyclic result](fresh-build.log). This build reconstructed the certificate from explicit integer witnesses, recompiled the proof in a new directory and checked the exported result.
* [Cyclic export](cyclic-export.log) and [unordered-set export](hull-export.log). The Lean checker, Lean4Lean and Nanoda were used on exported declarations. They check a common proof, not three different mathematical arguments. Declaration totals may differ between checkers.
* [Rational replay](rational-replay.log). A separate exact rational calculation audited all 10,907 leaves. The formal theorem itself needs no Python execution.
* The formalization and the paper follow the same geometric argument. The short branch uses an equivalent integer cut, and a binary tree with tangent witnesses handles the long branch in Lean. The two older Python runs use different subdivisions.

To reproduce the public proof, use the commands in the [Lean project](https://github.com/dorukyksl/erdos-982-lean/tree/192b3ab9886000a32c1420cd569696627e0f17a3). The Challenge is a comparison target with intentional placeholders. The Solution and its dependencies carry the proofs.
