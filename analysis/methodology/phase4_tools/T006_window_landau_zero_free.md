# T006 — Arbitrary far power windows to a zero-free half-plane

## Name

Multiplicative-window Landau zero-free criterion.

## Source

- `DedekindLFunctions/LandauTheorems/ZeroFreeOfRpowWindow.lean:11-14`
- `DedekindLFunctions/LandauTheorems/WindowHypOfRpow.lean:11-28`
- `DedekindLFunctions/LandauTheorems/lemmaL.lean:13-24`
- `DedekindLFunctions/LandauTheorems/landauWindow.lean:83-166`
- `PrimitiveCosets/Imports.lean:8-19`

## Mathematical definition

Let \(F\) be a finite character family with Chebyshev-type real function \(Gm(F,y)\). Let \(0<\theta<1\), \(\delta>0\), and suppose that for every \(Y_0\) there is \(Y\ge Y_0\) such that

\[
Gm(F,y)\le Cy^\theta,
\qquad y\in[Y,Y^{1+\delta}].
\]

The theorem concludes that every \(L\)-function in \(F\) is nonzero for \(\operatorname{Re}s>\theta\).

## Mathematical principle

The power bound gives a weighted-integral window estimate. In logarithmic coordinates this controls high derivatives of a Laplace/log-derivative transform. A zero above \(\theta\) creates a simple pole whose local growth is incompatible with those derivative bounds. Real poles are excluded using positivity of the residue; nonreal poles use nearest-pole and Cauchy estimates.

## Conditions of use

- A finite family with positive weights and appropriate character symmetry.
- A valid `PoleData` construction: Laplace representation, analytic continuation away from the zero set, isolated simple poles, nonzero residues, and real-pole sign control.
- Standard nonvanishing on \(\operatorname{Re}s\ge1\).
- Arbitrary far multiplicative windows at a fixed \(\delta>0\).
- The relevant measurability, integrability, and global exponential-growth bounds.

## Original application

`formB` applies the criterion with \(C=1\) and \(\delta=la-1\) to the finite family associated with a `Level`. `level_of_tiedWin` then chooses \(\theta\) from a proposed zero and the available \(\varepsilon\)-window estimate.

## Role in this proof

This is the main conversion from arithmetic window estimates to complex zero exclusion. It is more substantive than the outer `zeroFreeOn_of_tiedWin_cyc` wrapper.

## Other potential applications

Any finite \(L\)-family for which one can construct analogous `PoleData` and obtain sparse-window Chebyshev bounds. The abstract separation means that a new family need not repeat the final Landau argument, though it must prove all pole and growth inputs.

## Limits and counterexamples to transfer

- Arbitrary far windows do not imply an eventual global bound. A theorem requiring a bound for every large \(y\) cannot be substituted without extra coverage estimates.
- Signed or cancelling coefficients may destroy real-residue positivity.
- The criterion does not produce the arithmetic window estimate itself, nor the character-wise `PoleData` construction.

## Literature comparison

Classical Landau's theorem for nonnegative Dirichlet series and its Taylor-series argument are given in the ETH notes (<https://people.math.ethz.ch/~mschwagen/lfunctions2021/talk1.pdf>, Theorem 1.12). An integral Landau oscillation theorem is recalled in <https://arxiv.org/pdf/2001.00764v2.pdf>. The present formal proof belongs to this general Landau/Laplace tradition but contains a specific sparse-window and pole-dichotomy organization.

## Originality assessment

**B: existing tools in a specialized combination.** Current evidence does not justify calling the implication a new mathematical principle. Determining whether this exact window formulation appears in the literature would require a broader literature review.

## Verification status

The main source proof and interfaces were read. The rpow-to-integral calculation, final zero exclusion, and all abstract Landau helper mechanisms were reconstructed in `landau_core_details.md`. The character-wise construction of `PoleData` and the upstream arithmetic estimate remain separate audit items. No local Lean elaboration or kernel verification was run.
