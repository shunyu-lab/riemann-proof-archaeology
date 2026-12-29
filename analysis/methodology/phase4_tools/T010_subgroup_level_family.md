# T010 — Subgroup-to-primitive finite-character family

## Name

Finite `Level` and `CharFamily` transport.

## Source

- `TotientGaloisClasses/ExplicitFormulaErrorOfHostConditions.lean:105-127`
- `PrimitiveCosets/LevelFamily.lean:8-52`

## Mathematical definition

For a finite subgroup \(\Xi\) of Dirichlet characters modulo \(M\), `Level.ofSub` keeps the primitive-character images of its elements and records \(o=|\Xi|\). For \(\Xi=\langle\psi.\chi\rangle\), this is `Level.cyc ψ`.

`level_family` then constructs a finite positive-weight `CharFamily` whose `Gm` and zero-free predicate are exactly those of the level.

## Mathematical principle

Finite character-group combinatorics is handled once at the interface. The analytic theorem can then operate on a uniform finite-family type without repeatedly managing conductors, primitive images, membership, and weights.

## Conditions of use

- A subgroup of a finite Dirichlet-character group.
- Well-defined primitive-character images.
- Closure under inverses and inclusion of the principal character.
- Positive weights and the admissibility conditions required by `CharFamily`.

## Original application

It proves \(\psi\in(Level.cyc\,\psi).KEPT\), supplies the finite family used by `formB`, and gives the simplified cyclic-level weights.

## Role in this proof

It separates the cyclic-group choice from the general Landau mechanism. The analytic criterion works for an arbitrary level; `cyc` is one way to provide a level containing the selected character.

## Other potential applications

Other finite subgroups or distinguished character families, including situations where a noncyclic subgroup provides the relevant estimates.

## Limits and counterexamples to transfer

Passing to primitive images does not itself prove any nonvanishing statement. A replacement subgroup must still satisfy the window estimates. Conductor changes and possible identification of primitive images require care even though the finite-set interface hides some of that bookkeeping.

## Literature comparison

Primitive-character transport and finite character groups are standard algebraic/analytic-number-theory tools. The formal `Level` interface is an implementation-specific organization.

## Originality assessment

**B: existing tools in a reusable interface.** No new character theory is claimed.

## Verification status

`Level.ofSub`, `Level.cyc`, `Level.mem_cyc`, and `level_family` were read and mathematically reconstructed. No Lean elaboration was run.
