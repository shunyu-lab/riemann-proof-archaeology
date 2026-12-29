# T007 — Positive finite-family poles and real-residue sign

## Name

Symmetrized positive character-family Laplace/pole construction.

## Source

- `DedekindLFunctions/LandauZeroFreeCriterion.lean:15-29`
- `DedekindLFunctions/LandauTheorems/poleData.lean:248-400`
- `DedekindLFunctions/LandauTheorems/lemmaL.lean:13-24`

## Mathematical definition

For a finite family \((\chi_i,a_i)\), \(a_i>0\), construct

\[
g(u)=Gm(F,e^u),
\qquad
\Phi(s)=\sum_i\frac{a_i}{2}
\bigl(\Phi_{\chi_i}(s)+\Phi_{\chi_i^{-1}}(s)\bigr).
\]

On \(\operatorname{Re}s>2\), \(\Phi\) is the Laplace transform of \(g\). Its pole set is built from the zeros of all family members and their conjugates.

## Mathematical principle

Near \(\rho\) in the zero set,

\[
\Phi(s)=\frac{r_\rho}{s-\rho}+H_\rho(s),
\qquad
r_\rho=-\frac{S_\rho}{\rho(\rho-1)},
\qquad S_\rho>0.
\]

Positive weights and zero multiplicities imply \(S_\rho>0\). If \(\rho\) is real and \(0<\rho<1\), then \(r_\rho>0\). This sign prevents cancellation in the real-pole Landau branch.

## Conditions of use

- Positive finite weights.
- Character inverse/conjugation symmetry.
- Analytic continuation of the relevant \(L\)-functions and discrete zero sets.
- Logarithmic-derivative residue formulas.
- Nonvanishing on \(\operatorname{Re}s\ge1\), giving \(0<\rho<1\) for a real candidate pole.
- Appropriate treatment of the principal character's \(s=1\) pole.

## Original application

`poleData` packages these facts for `landau_window`; `lemmaL` uses the resulting pole bound to prove that no individual family member has a zero above \(\theta\).

## Role in this proof

It translates a collection of possible \(L\)-zeros into poles of one scalar meromorphic function whose growth can be tested on the positive real axis.

## Other potential applications

Finite positive combinations of logarithmic derivatives of other \(L\)-functions, provided real-pole residues have a controlled sign and the required Laplace representation exists.

## Limits and counterexamples to transfer

Arbitrary signed combinations can have cancellation at a common zero, destroying \(S_\rho>0\). Families without suitable conjugate symmetry may not represent the real Chebyshev sum in the required form. A pole at \(\rho=0\) or \(\rho=1\) also lies outside the displayed nonzero-residue formula.

## Literature comparison

The logarithmic-derivative residue of an analytic function at a zero is classical. The use of nonnegative coefficients and Landau-type singularities is classical; see the references in `method_map.md`. The specific `PoleData` packaging is a formal interface around those standard ideas.

## Originality assessment

**B: existing analytic tools in a structured combination.** No new residue formula is claimed. The finite symmetrized family and its sign certificate may be a useful implementation pattern, but that does not establish mathematical novelty.

## Verification status

The main pole formulas and positivity argument were reconstructed from source. The complete character-wise analytic dependencies were not elaborated locally.
