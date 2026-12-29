# Source, provenance, and redistribution notice

## Scope of this repository

This repository contains human-readable reconstructions, audit notes, derived indexes, reports, and lightweight scripts produced during the Riemann Proof Archaeology workflow. It is not the upstream Lean project and is not an official publication of the upstream author, Lean, Mathlib, or any independent verifier.

## Upstream material

The principal upstream reading mirror is:

- <https://github.com/CocoSgt/riemann-hypothesis-lean>
- pinned commit `7cbf7a0c32fca1badf05931879a37c3f8a2b03b4`

The community-preserved source line and public verification records are catalogued in `research/SOURCES.md` and `analysis/verification/`.

The project records state that the early inspected upstream material did not provide a clearly identified redistribution license. Accordingly, this curated publication does **not** vendor the upstream raw-source directory, the full Lean checkout, the author PDF, large proof exports, or third-party HTML copies. External materials remain available from their original locations.

Short source excerpts appearing inside audit documents are retained only where needed to identify and analyze a declaration. Their presence does not grant any additional rights over upstream code. Consult the upstream rights holders and the relevant repository terms before redistributing larger source portions.

## Generated artifacts

No license is added here on behalf of the upstream project. The absence of a root license file is intentional and must not be interpreted as a license to republish upstream source code or third-party material.

## Verification language

Public verification results are cited as external, timestamped records. They are not represented as commands rerun by this project. Conversely, this project's incomplete local build attempt is not evidence of a mathematical counterexample. See `analysis/verification/external_verification_baseline.md` and `manuscript/appendices/appendix_e_verification.md`.

## Reproduction notes

Some historical scripts expect selectively fetched files under `data/raw/upstream/`. Those files are intentionally absent here. Before running such a script, inspect its inputs, recreate only the required pinned sources from their canonical URLs, and direct outputs to a separate working directory. Do not treat lexical indexes as Lean kernel dependency certificates.
