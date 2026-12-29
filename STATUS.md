# Full draft package — status

This repository contains the 22-chapter human-readable draft and its audit record. The manuscript is stored by chapter; `scripts/assemble_full_draft.py` reconstructs the combined Markdown file locally.

## What is complete

- Chapters 0–13 and 18–21 are written and arranged.
- Chapters 14–17 are the previously repaired and reviewed Part V text.
- The chapter set and appendices A–F are included.
- `core_gm` has been reconstructed line by line: the three thresholds, `C_in=max(eD+eL,0)+3`, `CErr=C.eDiv+C.eLoss+3`, the `hmain` argument mapping, and the final `3+3+1=7` exponent ledger.
- `shapeWin` and `shape_closed_link_n_of_green` have been reconstructed to the `topDesWin` nine-input layer: `LinkN`, `LinkEta`, `LinkIRR`, `SmallLevelRankEq`, `LinkDIVt`, `NuFullF ∧ MuRank`, `LinkG`, `LinkS`, `LinkGLOBAL`. The `DIVinN` and `LinkMu` sub-compositions are written out.
- The final-path constants are locked: both entry theorems call `topDesWin ... 2 3 2 0`, i.e. `(Cabs,C0,eD,eL)=(2,3,2,0)`. Hence the final `core_gm` bound is `1/2+9ε`, not an abstract `eD+eL`.

## What is not complete

- The nine `topDesWin` inputs are now explicit, but their individual proof bodies (`link_g`, `link_eta`, `link_irr`, `link_brest`, `link_alt`, `link_gl`, `link_ex`) are only traced to their signatures and call sites.
- `EAtH` and `CoreAtH` are reconstructed at the field/consumer level; their full internal constructions are not rewritten field by field.
- Lean/Lake compilation and kernel replay are not delivery requirements for this human-readable reconstruction. A 2026-11-26 attempt installed Lean 4.33.1 and ran `lake build Main`, but the checkout/dependency graph was incomplete and Lake returned `some modules have bad imports`; no project olean was produced. This is recorded as a footnote, not as a blocking gap.
- No actual PDF/Word pagination was performed; page numbers are estimates from character counts.

## Correct final form

- Source layer: `RH` (no parameters), as declared in `src/Main.lean`.
- Proof body: `EAtH/CoreAtH/ChainTied/core_gm` are internal construction obligations, not external parameters.
- `ChainTied` is produced by `topDesWin` from nine explicit closures; it is not an argument to `Main.lean`.
- `JointWin/ThmBc/Counts` and `linkCore` are second supply/construction routes, not the source's final path; `shapeWin` does not use `linkCore` internally.
- Do not write `O1 ∧ O2 ⇒ RH` as if O1/O2 were external hypotheses.
- Do not write “the final path does not pass through `ChainTied/CoreAtH/core_gm`”; that was the previous audit's error.

## Manuscript

See `manuscript/README.md`. The combined file is generated as `manuscript/riemann_proof_archaeology_full_draft.md` by the assembly script.

## Audit

- `analysis/phase8_3/full_draft_audit.md`
- `analysis/phase8_4/source_final_path_audit.md`
- `analysis/phase8_4/O1_O2_core_construction.md`（仅第二条供给/构造路线）
- `analysis/phase8_5/core_gm_line_by_line.md`
- `analysis/phase8_5/shapewin_line_by_line.md`
