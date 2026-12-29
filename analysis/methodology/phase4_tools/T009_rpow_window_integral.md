# T009 — Power-window to weighted-integral conversion

## Name

Rpow-window majorant and logarithmic change of variables.

## Source

- `DedekindLFunctions/LandauTheorems/WindowHypOfRpow.lean:11-28`
- `DedekindLFunctions/LandauTheorems/WindowHypUOfWindowHyp.lean:9-47`

## Mathematical definition

If \(Gm(y)\le Cy^\theta\) on \([Y,Y^{1+\delta}]\), choose \(R(y)=|C|y^\theta\). Then

\[
\int_Y^{Y^{1+\delta}}R(y)y^{-\theta-1}\,dy
=|C|\delta\log Y.
\]

For every \(\eta>0\), this is at most \(Y^\eta\) once \(Y\) is large enough. With \(y=e^u\), the interval becomes \([U,(1+\delta)U]\) and the weighted measure becomes \(e^{-\theta u}du\).

## Mathematical principle

A power upper bound exactly cancels the singular weight in the Mellin integral, leaving only a logarithm. Logarithmic growth is dominated by every positive power, so the window hypothesis permits arbitrarily small exponential loss.

## Conditions of use

- \(0<\theta<1\) and \(\delta>0\) in the main application.
- Windows at arbitrarily large \(Y\), so one can choose \(Y\) beyond the threshold for \(\log Y\le Y^\eta\).
- Nonnegative majorant and required integrability.

## Original application

It turns the `FormB` power-window premise into the `WindowHypU` input of `landau_window`.

## Role in this proof

It is the elementary bridge between arithmetic growth and the Laplace-domain analytic criterion.

## Other potential applications

Any Mellin/Laplace argument where multiplicative windows carry power-law bounds and an arbitrarily small exponential loss is acceptable.

## Limits and counterexamples to transfer

A bound at only finitely many \(Y\) is insufficient. If the allowable loss is fixed rather than arbitrarily small, a sharper estimate may be needed. Nothing in this calculation controls values outside the windows.

## Literature comparison

Elementary calculus and the standard substitution \(y=e^u\); no novelty is claimed.

## Originality assessment

**A: existing tool.** The useful feature is its clean formal interface, not new mathematics.

## Verification status

The integral and change-of-variables steps were explicitly rederived and checked against the source statements.
