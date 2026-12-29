# Candidate mathematical tool registry — Phase 2 pilot

All entries are **candidates**. None is promoted to a formal reusable result, a new theorem, or a verified simplification of RH.

## Novelty labels used

- **Existing method used directly:** the mathematical idea and relevant implementation already exist.
- **New combination:** existing ideas are organized together in a way worth testing, without a claim of mathematical novelty.
- **New application:** an existing method is applied to a new problem; none is confirmed in this pilot.
- **New construction/tool:** none confirmed in this pilot.
- **Innovation unconfirmed:** available evidence is insufficient for a stronger classification.

## Registry

| ID | Candidate | Category | Novelty | Verification state |
|---|---|---|---|---|
| T001 | [Reflection with a cofactor-nonvanishing certificate](T001_reflection_cofactor_certificate.md) | A mathematical tool; B mathematical method | Existing method used directly | Full source proof and mathematical derivation reviewed by A/B/C and coordinator; no new Lean lemma or local kernel check |
| T002 | [Completed-zeta packaging of reflection exceptions](T002_completed_zeta_packaging.md) | B mathematical method; D formalization technique | Existing local implementation; replacement value unconfirmed | Alternative source proof understood; totalized Gamma/division issues resolved at source level; dependency/refactor benefits unverified |
| T003 | [Modulus-one specialization](T003_modulus_one_specialization.md) | C narrow cross-domain transfer | Existing method used directly | Both local call sites and the pinned function equality checked; no general automorphic correspondence claimed |
| T004 | [Evidence-separated three-perspective theorem-card workflow](T004_three_perspective_workflow.md) | E AI research workflow | New combination; innovation unconfirmed | One bounded pilot completed; scalability and comparative effectiveness untested |

## What this round did not establish

- No candidate supplies the upstream proof of `EveryCharacter`.
- No candidate is a new RH proof or a verified global simplification.
- No full Lean constant dependency, axiom closure, compilation-cost, or kernel comparison was run.
- Stepapov, Fourier, theta-lift, and iterative methods remain upstream research leads rather than tools validated by this pilot; see `analysis/methodology/mathematical_connections/pilot_method_map.md`.
