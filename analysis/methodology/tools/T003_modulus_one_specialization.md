# Candidate T003 — modulus-one specialization from Dirichlet \(L\)-functions to zeta

## Tool name

Modulus-one specialization from an all-character nonvanishing statement to zeta nonvanishing.

## Category

C. Cross-domain transfer, with a deliberately narrow scope: transfer from a general Dirichlet-\(L\) statement to its classical zeta instance. **Candidate only; not a general automorphic correspondence.**

## Original source

- `data/raw/upstream/mirror/src/Formalism/GammaFactorNonvanishing/CritLine.lean:29-32`, theorem `Formalism.VW.rh_of_every`.
- Alternative use: `Development/AutomorphicArithmetic/CharacterBoxes/RiemannHypothesisOfEveryCharacter.lean:211-213`, theorem `UpperTheory.zeta_ne_zero_of_everyCharacter`.

## Original mathematical problem

The central premise concerns every positive-modulus Dirichlet character, while `rh_of_right` needs a statement only about \(\zeta\).

## Core idea

Instantiate the modulus as \(N=1\), choose the trivial character, and rewrite the resulting Dirichlet \(L\)-function as \(\zeta\) using `LFunction_modOne_eq`.

## Mathematical form

Starting from the exact `EveryCharacter` proposition, specialization produces

\[
\operatorname{Re}(s)>\frac12
\quad\Longrightarrow\quad
(\chi\ne1\ \lor\ s\ne1)
\quad\Longrightarrow\quad
L(1,s)\ne0.
\]

At modulus one, choosing `Or.inr hs1` retains the condition \(s\ne1\), and the library rewrite yields the zeta premise required by `rh_of_right`.

## Conditions of use

- The positive-modulus condition must be instantiated correctly; Lean uses `[NeZero N]`.
- The trivial-character/modulus-one rewrite must be the actual pinned library theorem, not an assumed equality from notation.
- The disjunction \((\chi \ne 1 \lor s \ne 1)\) must be handled explicitly; this proof uses its right branch.

## Concrete application

`rh_of_every` applies the all-character premise at \(N = 1\) and the trivial character, then calls `rh_of_right`. This connects `EveryCharacter` to both RH headline closures.

## Role in this proof

It is the short interface between the upstream Dirichlet statement and the classical zeta reduction studied in the pilot.

## Known scope

Only the modulus-one, trivial-character specialization is established here. No statement about a general automorphic form, other primitive character, or other \(L\)-function follows from this candidate alone.

## Potential generalization

A systematic family of similar specialization interfaces could be cataloged after more modules are studied. At present this is only a research direction.

## Counterexamples and limits

Dropping the \(s\ne1\) exception would make the interface incompatible with the zeta pole and with the exact source proposition. The specialization gives no explanation of why `EveryCharacter` holds and is not independent verification of that premise.

## Novelty assessment

**Existing method used directly.** This is elementary instantiation plus an existing Mathlib rewrite, not a new mathematical construction or a broad cross-domain equivalence.

## Verification status

Both local call sites and their role in the target closures were inspected. The coordinator checked the source-level argument and the pinned `LFunction_modOne_eq` statement: it is an equality of totalized functions, not merely a convergence-range equality. No local Lean elaboration was run.
