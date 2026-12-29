# T008 — Margin transfer from an epsilon estimate to a proposed zero

## Name

Zero-guided exponent selection.

## Source

`TotientGaloisClasses/TopWin.lean:56-81` (`exists_small_eps`, `level_of_tiedWin`).

## Mathematical definition

Suppose \(\operatorname{Re}s_0>1/2\) and define

\[
m=\min\!\left(\operatorname{Re}s_0-\frac12,\frac12\right).
\]

Given an estimate with exponent \(1/2+c\varepsilon\), choose \(\varepsilon>0\) so \(c\varepsilon\le m/2\), and set

\[
\theta=\frac12+\frac m2.
\]

## Mathematical principle

The new exponent satisfies

\[
0<\theta<1,
\qquad
\frac12+c\varepsilon\le\theta<\operatorname{Re}s_0.
\]

Thus the same window estimate can be inserted into a zero-free criterion at a threshold that still excludes the proposed zero.

## Conditions of use

- A candidate zero strictly to the right of \(1/2\).
- Use of \(|c|+1\) in `exists_small_eps`, which removes any sign assumption on \(c\) and also enforces \(\varepsilon<\varepsilon_1\).
- A family of estimates uniform enough to remain valid after \(\varepsilon\) is chosen.
- A zero-free criterion accepting every \(\theta\in(0,1)\) with the required windows.

## Original application

It is the entire margin-management step in `level_of_tiedWin`.

## Role in this proof

It explains why an estimate whose exponent is merely \(1/2+O(\varepsilon)\) can prove nonvanishing throughout the open half-plane \(\operatorname{Re}s>1/2\), without taking a limit inside the \(L\)-function.

## Other potential applications

Similar arguments where a continuous parameter controls an upper-growth exponent and a zero-free criterion is available at every intermediate threshold.

## Limits and counterexamples to transfer

This step proves no estimate and does not handle the boundary \(\operatorname{Re}s=1/2\). If the window supply or estimate deteriorates as \(\varepsilon\to0\), the argument must recheck its quantifiers. It is not a substitute for uniformity.

## Literature comparison

This is standard proof bookkeeping in analytic arguments rather than a named independent theorem.

## Originality assessment

**E: reusable research method.** It has little claim to independent mathematical originality, but exposing it makes the formal proof understandable.

## Verification status

The real inequalities and their use in `level_of_tiedWin` were fully reconstructed from source.
