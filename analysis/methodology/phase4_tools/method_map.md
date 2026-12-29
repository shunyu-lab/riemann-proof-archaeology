# Phase 4 candidate mathematical tools

## Scope

These entries record tools exposed by the analytic-engine reconstruction. Classification distinguishes existing mathematics, new combinations, new applications, new constructions, and research method. No entry claims originality solely because it appears in the formal proof.

Verification status throughout is static source analysis unless stated otherwise. No local elaboration or kernel replay was performed.

| ID | Tool | Classification | Main limitation |
|---|---|---|---|
| T006 | Arbitrary far power windows to zero-free half-plane | Existing Landau/Laplace ideas in a specialized new combination | Requires finite-family `PoleData`; character-wise construction and `core_gm` remain open |
| T007 | Positive finite-family pole construction and real-residue sign | Existing logarithmic-derivative/residue tools in a structured combination | Needs positive weights, inverse/conjugate symmetry, and analytic control |
| T008 | Margin transfer from \(1/2+c\varepsilon\) to a proposed zero | Elementary proof method, not an independent analytic theorem | Only organizes the threshold; supplies no estimate itself |
| T009 | Power-window to weighted-integral conversion | Existing calculus and logarithmic change of variables | Requires arbitrarily far windows and the ability to enlarge \(Y\) |
| T010 | Subgroup-to-primitive finite-character family | Existing primitive transport in a reusable level interface | Primitive images and finite weights must be managed; does not prove nonvanishing |

## Most reusable

T006 is the primary candidate because it isolates a general implication from multiplicative-window Chebyshev bounds to zero-free regions. Its reuse boundary is precisely `PoleData` plus `WindowHyp`, not the name `tiedWin` or `cyc`.

T007 explains why a single real-weighted sum can control every character in a finite family and why real poles cannot cancel. This is the analytic reason that positive weights matter.

T010 is useful outside this proof as an organizational interface: it separates finite character-group combinatorics from the analytic zero-free criterion.

## Methodological lesson

The proof separates:

1. arithmetic production of window estimates;
2. conversion of those estimates into an abstract Laplace/pole hypothesis;
3. a general complex-analytic contradiction;
4. transport from primitive to imprimitive characters.

This separation is reusable as a research method. It also prevents a common misreading: the outer `zeroFreeOn_of_tiedWin_cyc` wrapper is not itself the analytic theorem.

## Literature comparison

Classical Landau's theorem for nonnegative Dirichlet series is presented in the ETH lecture notes:

- <https://people.math.ethz.ch/~mschwagen/lfunctions2021/talk1.pdf>

An integral Landau oscillation theorem and its use for \(L\)-functions are recalled in:

- <https://arxiv.org/pdf/2001.00764v2.pdf>

A modern discussion and extension of the nonnegative-coefficient theorem is:

- <https://arxiv.org/html/1009.0228v1>

These references establish the mathematical tradition behind T006/T007. They do not by themselves prove the source's sparse-window theorem or establish that its exact combination is new.
