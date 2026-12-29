# Candidate T001 — reflection with a cofactor-nonvanishing certificate

## Tool name

Reflection with a cofactor-nonvanishing certificate.

## Category

A. Mathematical tool; also B. Mathematical method. **Candidate only.**

## Original source

- `data/raw/upstream/mirror/src/Formalism/GammaFactorNonvanishing/RhOfRight.lean:5-62`.
- Pinned `riemannZeta_one_sub`: `data/raw/upstream/mathlib/Mathlib/NumberTheory/LSeries/RiemannZeta.lean:176-180`.
- Standard background cited by Agent A: E. C. Titchmarsh, *The Theory of the Riemann Zeta-Function*, Chapter II; Wolfram MathWorld, “Riemann Zeta Function,” functional-equation forms <https://mathworld.wolfram.com/RiemannZetaFunction.html>.

## Original mathematical problem

Convert nonvanishing of \(\zeta(w)\) for \(\operatorname{Re}(w)>1/2\), with \(w\ne1\), into confinement of nontrivial zeta zeros to \(\operatorname{Re}(s)=1/2\).

## Core idea

If a functional equation has the form

\[
F(s)=E(s)F(R(s)),
\]

and \(R(s)\) lies in a known zero-free region, then a zero \(F(s)=0\) is compatible with the equation only when the cofactor \(E(s)\) also vanishes. The zero problem therefore splits into a reflected-value certificate and a cofactor/exception-set certificate.

## Mathematical form

In the pilot, \(R(s)=1-s\) and

\[
\zeta(s)=E(s)\zeta(1-s),\qquad
E(s)=2(2\pi)^{-(1-s)}\Gamma(1-s)\cos\!\left(\frac{\pi(1-s)}2\right).
\]

On the branch \(\operatorname{Re}(s)<1/2\), the reflected point has positive real part greater than \(1/2\). If \(E(s)\ne0\) and \(\zeta(1-s)\ne0\), the product is nonzero, contradicting \(\zeta(s)=0\).

## Conditions of use

1. The functional equation must have the stated orientation and all of its hypotheses must be met.
2. The reflected point must lie in the known zero-free region and satisfy its extra exclusions.
3. Every cofactor factor must be certified nonzero, or its zeros must belong to the target's exceptional set.
4. The ambient algebraic structure must have no zero divisors for the final product contradiction.

In this instance, the Mathlib functional equation requires \(1-s\ne1\) and \(1-s\ne-n\) for every \(n\in\mathbb N\). The proof establishes these at `RhOfRight.lean:18-27`.

## Concrete application

- Complex-power factor: nonzero because \(2\pi\ne0\) (`RhOfRight.lean:31-32`).
- Gamma factor: nonzero because \(\operatorname{Re}(1-s)>0\) (line 33).
- Cosine factor: a zero would force \(s=-2k\). The cases \(k<0\), \(k=0\), and \(k>0\) are excluded respectively by the real-part inequality, \(\zeta(0)=-1/2\), and the negative-even-zero exclusion (lines 34-59).
- Reflected zeta value: nonzero by the premise (line 30).
- Final contradiction: line 60.

## Role in this proof

This is the engine of the left-half-plane branch. The right branch uses the nonvanishing premise directly, and the equality branch is immediate.

## Known scope

The abstract pattern applies to functions with an explicit reflection equation and controllable cofactors. It is especially relevant to completed and uncompleted \(L\)-function equations, but every new instance requires a fresh analysis of characters, poles, gamma factors, and exceptional zeros.

## Potential generalization

- Extract a reusable lemma for the cosine certificate used here. The mathematical statement is supported by the inspected proof, but no new Lean lemma has been written or checked.
- Compare with completed-\(L\)-function formulations that package the cofactor into one archimedean factor. This is a research direction, not a verified dependency reduction.

## Counterexamples and limits

If \(E(s)=0\), the argument cannot propagate nonvanishing. The negative even integers are exactly the exceptional cases relevant to the cosine factor here. At \(s=0\), the reflected point is \(1\), so the proof separately uses \(\zeta(0)=-1/2\). Omitting either exception breaks the explanation.

The tool supplies no proof of the initial right-half-plane nonvanishing premise.

## Novelty assessment

**Existing method used directly.** The functional-equation reflection and gamma/trigonometric facts are classical and already formalized in Mathlib. The candidate value is explicit organization and possible reuse, not mathematical originality.

## Verification status

- Complete project proof body inspected: source-level evidence.
- Mathematical substitution and integer case analysis independently reconstructed by Agent A and the coordinator: mathematical derivation checked.
- Independent formal review by Agent B found no source-visible defect; Agent C's two-pass critique agreed on the mathematical route.
- Pinned cosine, cpow, and Gamma statements were subsequently spot-checked by the coordinator; see `analysis/mathematics/integrated/library_evidence_addendum.md`.
- No local compilation, `#print axioms`, or kernel replay was performed. The candidate remains source- and derivation-reviewed, not a newly formalized reusable lemma.
