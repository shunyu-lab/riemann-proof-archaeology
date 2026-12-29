# Candidate T002 — completed-zeta packaging of reflection exceptions

## Tool name

Completed-zeta packaging of reflection exceptions.

## Category

B. Mathematical method; D. Lean/formalization technique. **Candidate only.**

## Original source

- Alternative project proof: `data/raw/upstream/mirror/src/Development/AutomorphicArithmetic/CharacterBoxes/RiemannHypothesisOfEveryCharacter.lean:211-231`.
- Pinned completed-zeta symmetry: `data/raw/upstream/mathlib/Mathlib/NumberTheory/LSeries/RiemannZeta.lean:104-108`.
- Pinned quotient representation: the same file, lines 154-156.
- Comparison target: `Formalism/GammaFactorNonvanishing/RhOfRight.lean:28-60`.

## Original mathematical problem

Decide whether the complex-power, Gamma, and cosine calculations in the uncompleted functional equation can be organized more legibly without changing the mathematical conclusion.

## Core idea

Package zeta with its archimedean factor,

\[
\Lambda(s)=\Gamma_{\mathbb R}(s)\zeta(s),
\qquad
\Lambda(1-s)=\Lambda(s).
\]

Reflection then concerns one completed function. A zero of \(\zeta(s)\) is divided into \(\Lambda(s)=0\) or \(\Gamma_{\mathbb R}(s)=0\); the latter has an explicit exceptional-point classification.

## Mathematical form

For the Lean representation, when \(u\ne0\),

\[
\zeta(u)=\frac{\Lambda(u)}{\Gamma_{\mathbb R}(u)}.
\]

In the left-half-plane branch, if \(\Lambda(s)=0\), symmetry gives \(\Lambda(1-s)=0\), and the quotient representation yields \(\zeta(1-s)=0\), contrary to the right-half-plane premise. If \(\Gamma_{\mathbb R}(s)=0\), `Complex.Gammaℝ_eq_zero_iff` supplies the cases \(s=0\) or \(s=-2(n+1)\), which are excluded by the existing hypotheses.

## Conditions of use

- Exact quotient and symmetry statements must be available with their totalized-function conventions.
- The quotient side conditions \(s\ne0\) and \(1-s\ne0\) must be established.
- The reflected zeta value still requires the original nonvanishing premise.
- Gamma-factor zeros must be classified rather than silently assumed absent.

## Concrete application

`UpperTheory.riemannHypothesis_of_everyCharacter` establishes the zeta premise by modulus-one specialization, handles \(s=0\) and \(1-s=1\), applies completed-zeta symmetry, and splits the zero quotient at `RiemannHypothesisOfEveryCharacter.lean:219-230`.

## Role in this proof

It is a local alternative organization of the same reflection mechanism. It shows which parts of `rh_of_right` are representation costs of the asymmetric functional equation and which parts are unavoidable exceptional-set reasoning.

## Known scope

Applicable when a completed-function symmetry and an archimedean-factor zero classification are already available. For general Dirichlet \(L\)-functions, reflection can change or conjugate the character, so the zeta proof cannot be copied mechanically.

## Potential generalization

A common completed-\(L\)-function reflection interface is a research hypothesis. The current pilot has only the zeta comparison and does not establish a reusable general interface.

## Counterexamples and limits

The completed equation alone does not imply \(\zeta(1-s)=0\); the quotient representation and its side conditions are essential. Lean's totalized Gamma and division conventions must not be read as ordinary analytic equalities at poles without explanation.

The alternative theorem takes `EveryCharacter`, not the exact `hz` argument of `rh_of_right`; it is not a drop-in replacement without refactoring.

## Novelty assessment

**Existing method and existing local implementation.** No new functional equation or RH proof is claimed. A future refactor could be a new application of an existing organization, but its value is currently unconfirmed.

## Verification status

- Full alternative proof body inspected: source-level evidence.
- Mathematical branch comparison reconstructed by Agent A and the coordinator.
- Agent C's challenge about meromorphic \(\Lambda\) versus entire \(\Lambda_0\), totalized division, and `Gammaℝ` zeros was resolved at source level in `analysis/mathematics/integrated/library_evidence_addendum.md`.
- Actual constant closures, axiom sets, elaboration time, and downstream replacement cost have not been compared.
- Claims that this route is shorter, simpler, or has fewer dependencies remain unverified.
