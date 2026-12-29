# Candidate T005 — Euler-factor-certified primitive transport

## Tool name

Euler-factor-certified transport between primitive and imprimitive Dirichlet \(L\)-functions.

## Category

B. Independently stateable mathematical lemma; E. Potential Lean refactoring technique. **Candidate only.**

## Source

- `Development/AutomorphicArithmetic/CharacterBoxes/Imprimitive.lean:5-35`, theorem `UpperTheory.Top.imprimitive`.
- `Development/AutomorphicArithmetic/CharacterBoxes/ClaimStrip.lean:7-33`, declarations `Claim.factor_ne_zero` and `Claim.prim_zero`.
- External mathematical interface: `DirichletCharacter.LFunction_changeLevel` and the associated primitive-character/conductor lemmas.

## Original problem

Two parts of the development need to cross the primitive/imprimitive interface in opposite directions:

1. extend a right-half-plane zero-free statement from primitive characters to all characters;
2. move a hypothetical zero of an imprimitive character to its primitive character so that the primitive functional equation can be applied.

## Accurate mathematical description

The change-of-level formula expresses \(L(\chi,s)\) as the product of \(L(\chi_{\mathrm{prim}},s)\) and finitely many factors

\[
1-\chi_{\mathrm{prim}}(p)p^{-s}.
\]

For prime \(p\) and \(\operatorname{Re}(s)>0\),

\[
\left|\chi_{\mathrm{prim}}(p)p^{-s}\right|
\le p^{-\operatorname{Re}(s)}<1,
\]

hence every such factor is nonzero. Consequently, in the region where the formula and its side conditions apply,

\[
L(\chi,s)=0
\quad\Longleftrightarrow\quad
L(\chi_{\mathrm{prim}},s)=0.
\]

Only the two forward directions used by the source are claimed as reviewed:

\[
L(\chi_{\mathrm{prim}},s)\ne0\Rightarrow L(\chi,s)\ne0,
\qquad
L(\chi,s)=0\Rightarrow L(\chi_{\mathrm{prim}},s)=0.
\]

The displayed biconditional is the mathematical abstraction of those product arguments, not a new Lean theorem already present in the project.

## Working principle

The finite Euler product is a nonzero algebraic bridge. In an integral domain:

- a product of two nonzero factors is nonzero;
- if a product is zero and the Euler factor is nonzero, the primitive \(L\)-value must be zero.

The analytic difficulty remains in the primitive \(L\)-function; the change-of-level step contributes only a finite, explicitly controlled correction.

## Conditions of use

1. The exact change-of-level formula and conductor divisibility must be available.
2. All finite-product indices must satisfy the prime and character-value hypotheses used in the norm estimate.
3. \(\operatorname{Re}(s)>0\) suffices for the local factor estimate; `imprimitive` has the stronger \(\operatorname{Re}(s)>1/2\).
4. Pole and trivial-character exclusions required by `LFunction_changeLevel` must be discharged explicitly.
5. Positive conductor and primitive-character API side conditions must be supplied; Lean uses `NeZero` instances.

## Concrete applications

- `imprimitive`: obtains `EveryCharacter` from `ZeroFreeAll` by proving the primitive \(L\)-value and all extra Euler factors nonzero.
- `Claim.prim_zero`: starts with \(L(\chi,s)=0\), excludes a zero Euler product with `factor_ne_zero`, and concludes \(L(\chi_{\mathrm{prim}},s)=0\).
- `Claim.strip`: composes the second application with `prim_reflect` to move a left-half-strip zero into the known right-half-plane zero-free region.

## Applicable boundaries

The estimate does not prove zero-freeness of any primitive \(L\)-function. It also does not replace the functional equation, gamma-factor analysis, or pole handling. For other \(L\)-function families, a different normalization or local factor may invalidate the bound \(|a_p p^{-s}|<1\); each family requires a fresh estimate.

## Corresponding established methods

This is the standard primitive/imprimitive decomposition through finite Euler products, together with the elementary fact that \(1-z\ne0\) when \(|z|<1\). No literature search supports a claim of originality, and none is made.

## Independence and novelty

The local factor lemma and zero-transport consequence are mathematically independent of the large Galois/theta construction. The candidate is an **existing method used directly in two places**, with a possible new shared formal interface. It is not a new mathematical construction.

## Current verification status

- Both complete local proof bodies were read from the pinned raw source.
- The norm estimate and zero-product reasoning were independently reconstructed by A/B/C and the coordinator.
- The exact external `DirichletCharacter` API was identified by call site; no local elaboration or kernel replay was run.
- No shared Lean lemma has been implemented, and no reduction in imports, axioms, or proof size has been measured.
