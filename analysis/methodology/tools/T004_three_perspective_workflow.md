# Candidate T004 — evidence-separated three-perspective theorem-card workflow

## Tool name

Evidence-separated three-perspective theorem-card workflow.

## Category

E. AI research workflow. **Candidate only; one pilot is not evidence of general scalability.**

## Original source

The Phase 2 research protocol and its actual execution on `Formalism.VW.rh_of_right`, with outputs under `analysis/mathematics/agent_A/`, `analysis/verification/agent_B/`, `analysis/open_questions/agent_C/`, and `analysis/mathematics/integrated/`.

## Original problem

Turn a bounded Lean proof into a human-readable mathematical explanation without confusing fluent reconstruction with formal verification or counting repeated agent conclusions as independent evidence.

## Core idea

Separate the three tasks before synthesis:

1. A reconstructs the mathematics from raw declarations and literature.
2. B independently checks formal statements, hypotheses, and dependencies without reading A.
3. C first challenges the raw proof without A/B, then receives their reports for a distinct second-pass critique.
4. A coordinator resolves disagreements only by returning to raw mathematics and pinned source evidence.

## Formal organization

For each theorem, maintain a state

\[
X=(S,F,D,Q,O),
\]

where \(S\) is the exact statement, \(F\) the formal evidence table, \(D\) the mathematical derivation, \(Q\) the critique log, and \(O\) the explicitly open questions. A card is source-level complete only when:

- every premise in \(S\) is accounted for in \(F\) and \(D\);
- every resolved criticism in \(Q\) has a raw-source resolution;
- every unresolved item remains in \(O\);
- environment-level claims are excluded unless actual environment evidence exists.

This is a workflow invariant, not a mathematical proof of correctness.

## Conditions of use

- A bounded, readable raw module and its defining sources must be available.
- B must not see A's conclusion during its initial review.
- C's initial raw-only critique must be preserved before it sees A/B.
- The coordinator must be able to inspect original sources and record corrections to its own claims.
- Absent Lean tools must result in open environment questions, not simulated `#print axioms` results.

## Concrete application in this pilot

The process produced one complete theorem card and three independent research records. It caught and resolved:

- imprecise evidence labels for library lemmas;
- the difference between meromorphic `completedRiemannZeta` and entire `completedRiemannZeta₀`;
- totalized Gamma and division conventions;
- the exact modulus-one function equality;
- an incorrect coordinator citation of `HalfPlane.lean` instead of `EveryCharacter.lean`.

No source-visible gap was found in the main proof route, but the workflow correctly left the upstream nonvanishing premise and kernel closure open.

## Role in this proof study

It linked Lean source inspection, mathematical reconstruction, independent challenge, library spot checks, candidate-tool extraction, and a final theorem card without allowing the synthesis to erase disagreement history.

## Known scope

Most suitable for bounded reduction lemmas or small modules whose important definitions are locally available. One successful conditional reduction does not show that the same process will scale to a large automorphic construction with many unfetched dependencies.

## Potential generalization

The next meaningful test is `Claim.strip`, which combines primitive characters, Euler factors, gamma factors, and reflection. A larger upstream test should begin only after targeted source closure around `everyCharacter_of_row`. These are proposed tests, not validated extensions.

## Counterexamples and limits

- The agents share the same underlying model family and execution infrastructure; their independence is procedural, not a guarantee of independent expertise.
- C's first-pass source restriction produced questions that later source expansion closed. Review budgets must distinguish “not inspected” from “not true.”
- Repeated agreement cannot detect a shared mathematical blind spot or replace Lean kernel checks.
- The coordinator can introduce its own errors; the pilot's corrected citation shows why raw-source rechecking must apply to the coordinator too.
- The workflow is more expensive than a single summary and is unjustified for trivial wrappers.

## Novelty assessment

**New combination of existing review practices; innovation unconfirmed.** Independent reconstruction, formal review, adversarial reading, and evidence tables are established research practices. The candidate is their explicit sequencing and record-keeping in this project, not a new verification method.

## Verification status

Completed once on a bounded source-level pilot. No controlled comparison with a single-agent workflow, no inter-rater measurement, and no test on a large upstream module has been performed. Promotion beyond “candidate workflow” is unjustified.
