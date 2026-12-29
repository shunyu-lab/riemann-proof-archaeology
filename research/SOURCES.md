# Source catalog

Audit time: 2026-11-23 01:45 CST (2026-11-22 17:45 UTC). This catalog separates author-published material, third-party mirrors, existing libraries, and independent verification records. URLs inside backticks are plain source identifiers, not claims that the full referenced artifact was downloaded.

## 1. Canonical materials and versions

| Material | Role | Canonical location and version | Local status |
|---|---|---|---|
| Levent Alpöge's four-page note | Author's public explanation and only author-hosted entry point found | <https://alpo.ge/remark.pdf>; no version number in the PDF | Fetched; SHA-256 below |
| Original Lean archive | Author-published source archive | `https://alpo.ge/lean.tar.gz.part01` through `part14`; verification records report 239,275,554 joined bytes and SHA-256 `9631b4f020199e580ba86178cb56c6e9b09f690c2369a80dc4334aa93f49c7fc` | **Not downloaded**; size/resource decision required |
| CocoSgt mirror | Convenient third-party source mirror used only for small, pinned raw-file fetches | <https://github.com/CocoSgt/riemann-hypothesis-lean>; `main` resolved locally to `7cbf7a0c32fca1badf05931879a37c3f8a2b03b4` | Selected small files fetched at that commit |
| Lean/Mathlib community verification repository | Comparator setup, challenge statements, verification notes, and source-history information | <https://github.com/leanprover-community/riemann-hypothesis>; inspected `main` at `8f328277481a6178eb0dbbb262b2419a3c8bfe02`; notes identify pristine source commit `40e56bab` | README, challenge, and notes fetched at inspected commit |
| Lean community joint statement | Public independent verification summary | <https://leanprover-community.github.io/blog/posts/riemann-hypothesis/>; dated 2026-11-21 13:55 | HTML fetched |
| Andrew Sutherland's verification page | Detailed build, axiom, comparison, export, and kernel-check record | <https://math.mit.edu/~drew/grh/>; page states last update 2026-11-22 04:35 UTC | HTML fetched |
| Deicyde repository | Another mirror/Comparator line cited by the MIT provenance record | <https://github.com/Deicyde/riemann-hypothesis>; `main` resolved to `c259b55f5b1e0c29f82abf235e21a48ad2f9e34e` | Inspected remotely, not used as the local pristine source |
| Mathlib | Existing external mathematical library, not newly released project code | <https://github.com/leanprover-community/mathlib4>; commit `0df444a360eaa60ab8c11dca51a86af692955474`, identified in verification notes as tag `v4.33.1` | One defining source file fetched at the commit |

### Mirror cross-check

`logs/mirror_crosscheck.log` records a three-file comparison. `Main.lean`, `Statements.lean`, and `Supplements/Kernels/MainTheorems.lean` from the CocoSgt mirror are byte-identical to the Lean community's pristine `40e56bab` versions. The same files at Deicyde's inspected current `main` differ; this MVP does not infer why they differ and does not use that current branch as the pristine source.

### Toolchain and dependency pins

The fetched `lean-toolchain` contains `leanprover/lean4:v4.33.1`. The fetched Lake files pin the following existing dependencies. Their presence in the manifest is not evidence of mathematical novelty.

| Package | Revision |
|---|---|
| mathlib | `0df444a360eaa60ab8c11dca51a86af692955474` |
| plausible | `b7eb3304aeae834b12dda98993a37f6a41f6f0bb` |
| LeanSearchClient | `5f4d51b81cbd3f6b32b156bfad9056621a040404` |
| importGraph | `16f02aa7642864af59f1ff0e384a015994db9118` |
| proofwidgets | `4be2e3d5087eeb272cf5a8853b8f9dd025ef5957` |
| aesop | `3448c0bcc5ce01b2d1546e483ec3620e32df3d0e` |
| Qq | `92c15be17b7caf78c2ad767ec40f89052d908d81` |
| batteries | `4488d40d070b9700d4d5a6aa342f0d40c31b2a2d` |
| Cli | `6130a47896ce867c6a4a55373441e59e565bad0f` |

## 2. Locally fetched source files

There are 24 fetched source files totaling 375,446 bytes. Each also has a neighboring `.fetch.json` metadata file, giving 48 files and 393,285 bytes in the recursive raw-source inventory. Raw source files are read-only; derived indexes live outside `data/raw/upstream`.

| Local file | Source URL | Retrieved UTC | Bytes | SHA-256 |
|---|---|---|---:|---|
| `data/raw/upstream/author/remark.pdf` | https://alpo.ge/remark.pdf | 2026-11-22T17:22:00.674490+00:00 | 245114 | `3fc97784b71ddd44ff8aa0a177e99622a1c61b13cfa843a0989ee4a7a0cfeb8d` |
| `data/raw/upstream/community/lean-verification-2026-11-21.html` | https://leanprover-community.github.io/blog/posts/riemann-hypothesis/ | 2026-11-22T17:22:09.382004+00:00 | 8501 | `f1bc87e6bf7aa9285fc0507377b850cfa166c9035c8fbc6394a182655f0a9a35` |
| `data/raw/upstream/mathlib/Mathlib/NumberTheory/LSeries/RiemannZeta.lean` | https://raw.githubusercontent.com/leanprover-community/mathlib4/0df444a360eaa60ab8c11dca51a86af692955474/Mathlib/NumberTheory/LSeries/RiemannZeta.lean | 2026-11-22T17:37:02.693565+00:00 | 12306 | `db9f37f08bcce379c502549f604c0e98bf4a39b3a3440606861bbac847f2a1a9` |
| `data/raw/upstream/mirror/README.md` | https://raw.githubusercontent.com/CocoSgt/riemann-hypothesis-lean/7cbf7a0c32fca1badf05931879a37c3f8a2b03b4/README.md | 2026-11-22T17:22:01.455319+00:00 | 8726 | `2c613919744434c3499c5f75c8019f5686673bc85e2487189f619ca76980cf89` |
| `data/raw/upstream/mirror/lake-manifest.json` | https://raw.githubusercontent.com/CocoSgt/riemann-hypothesis-lean/7cbf7a0c32fca1badf05931879a37c3f8a2b03b4/lake-manifest.json | 2026-11-22T17:22:06.126354+00:00 | 3221 | `fee57ee9ed399d0a638ca955e5ad40a37a36eeb9b6dfd9f5964114fa7bbe4774` |
| `data/raw/upstream/mirror/lakefile.toml` | https://raw.githubusercontent.com/CocoSgt/riemann-hypothesis-lean/7cbf7a0c32fca1badf05931879a37c3f8a2b03b4/lakefile.toml | 2026-11-22T17:22:05.420146+00:00 | 1619 | `b831ad8cac0babb7bf713433259bdfe5163e58c90734e86d71536d4e30ddec4c` |
| `data/raw/upstream/mirror/lean-toolchain` | https://raw.githubusercontent.com/CocoSgt/riemann-hypothesis-lean/7cbf7a0c32fca1badf05931879a37c3f8a2b03b4/lean-toolchain | 2026-11-22T17:22:04.750985+00:00 | 25 | `3aac669c7a910ec2389f4e4f921b605adf6ebf2d1e0c9b9cd0be4d33f3f5db71` |
| `data/raw/upstream/mirror/src/Development/AutomorphicArithmetic/AutomorphicVarieties/SmallClassNumbers/CorGKOf.lean` | https://raw.githubusercontent.com/CocoSgt/riemann-hypothesis-lean/7cbf7a0c32fca1badf05931879a37c3f8a2b03b4/src/Development/AutomorphicArithmetic/AutomorphicVarieties/SmallClassNumbers/CorGKOf.lean | 2026-11-22T17:37:02.108046+00:00 | 2445 | `dead7d59980802faa38ff894560be1f3635254f042cf389527937c588b445376` |
| `data/raw/upstream/mirror/src/Development/AutomorphicArithmetic/CharacterBoxes/ClaimStrip.lean` | https://raw.githubusercontent.com/CocoSgt/riemann-hypothesis-lean/7cbf7a0c32fca1badf05931879a37c3f8a2b03b4/src/Development/AutomorphicArithmetic/CharacterBoxes/ClaimStrip.lean | 2026-11-22T17:37:00.731892+00:00 | 5193 | `74498552f19df4bd5b3c296ed247d25d40cabd1057647dd4db1ee7ba1c57ea03` |
| `data/raw/upstream/mirror/src/Development/AutomorphicArithmetic/CharacterBoxes/EveryCharacter.lean` | https://raw.githubusercontent.com/CocoSgt/riemann-hypothesis-lean/7cbf7a0c32fca1badf05931879a37c3f8a2b03b4/src/Development/AutomorphicArithmetic/CharacterBoxes/EveryCharacter.lean | 2026-11-22T17:39:35.673145+00:00 | 1215 | `31f6e49936226cfc3d71b15685347bd2874db0aef384e5cf4fea7d09ba68dc71` |
| `data/raw/upstream/mirror/src/Development/AutomorphicArithmetic/CharacterBoxes/HalfPlane.lean` | https://raw.githubusercontent.com/CocoSgt/riemann-hypothesis-lean/7cbf7a0c32fca1badf05931879a37c3f8a2b03b4/src/Development/AutomorphicArithmetic/CharacterBoxes/HalfPlane.lean | 2026-11-22T17:39:36.358043+00:00 | 505 | `6d03105a1174a42db5e15350f3def0fb5ea6fc98c24d19215bac05f4416346f7` |
| `data/raw/upstream/mirror/src/Development/AutomorphicArithmetic/CharacterBoxes/MainConclusion.lean` | https://raw.githubusercontent.com/CocoSgt/riemann-hypothesis-lean/7cbf7a0c32fca1badf05931879a37c3f8a2b03b4/src/Development/AutomorphicArithmetic/CharacterBoxes/MainConclusion.lean | 2026-11-22T17:37:01.380696+00:00 | 1213 | `a5f71e107087e37b2c598709795b0f56c0a6741cf1e8ab99ee1f97e2fce0fe34` |
| `data/raw/upstream/mirror/src/Development/AutomorphicArithmetic/CharacterBoxes/RiemannHypothesisOfEveryCharacter.lean` | https://raw.githubusercontent.com/CocoSgt/riemann-hypothesis-lean/7cbf7a0c32fca1badf05931879a37c3f8a2b03b4/src/Development/AutomorphicArithmetic/CharacterBoxes/RiemannHypothesisOfEveryCharacter.lean | 2026-11-22T17:39:37.003492+00:00 | 20673 | `80d57d0936668a1cde784b87c67f680d017962b6cecf0710a51a32b9d8549880` |
| `data/raw/upstream/mirror/src/Formalism/GammaFactorNonvanishing/CritLine.lean` | https://raw.githubusercontent.com/CocoSgt/riemann-hypothesis-lean/7cbf7a0c32fca1badf05931879a37c3f8a2b03b4/src/Formalism/GammaFactorNonvanishing/CritLine.lean | 2026-11-22T17:37:00.038714+00:00 | 1825 | `5b1552ac13442150f6900f37b9b44eff1491fad1bebe2ec07a959eecb9bcfe02` |
| `data/raw/upstream/mirror/src/Formalism/GammaFactorNonvanishing/RhOfRight.lean` | https://raw.githubusercontent.com/CocoSgt/riemann-hypothesis-lean/7cbf7a0c32fca1badf05931879a37c3f8a2b03b4/src/Formalism/GammaFactorNonvanishing/RhOfRight.lean | 2026-11-22T17:39:37.627782+00:00 | 2459 | `7e2c0b519ee420192cad8fb281c2d2bfebae2ba553342fd579c81c2aa0bd3dc5` |
| `data/raw/upstream/mirror/src/Main.lean` | https://raw.githubusercontent.com/CocoSgt/riemann-hypothesis-lean/7cbf7a0c32fca1badf05931879a37c3f8a2b03b4/src/Main.lean | 2026-11-22T17:22:02.099106+00:00 | 433 | `017645ca448f2fd1f6fd5c4c2cb2c6e96e472725be13f6e180ca6e1574360939` |
| `data/raw/upstream/mirror/src/Statements.lean` | https://raw.githubusercontent.com/CocoSgt/riemann-hypothesis-lean/7cbf7a0c32fca1badf05931879a37c3f8a2b03b4/src/Statements.lean | 2026-11-22T17:22:02.756560+00:00 | 783 | `79ef7ca776e42abe1f46caee13ea09bd19f1e2d0b1620d8d5d200258f33b47bf` |
| `data/raw/upstream/mirror/src/Supplements/Kernels/MainTheorems.lean` | https://raw.githubusercontent.com/CocoSgt/riemann-hypothesis-lean/7cbf7a0c32fca1badf05931879a37c3f8a2b03b4/src/Supplements/Kernels/MainTheorems.lean | 2026-11-22T17:22:03.413106+00:00 | 740 | `1e734200b9b6a6d2a968743bd0c433d614bd6606cf538ac6d4f0ff70044dde53` |
| `data/raw/upstream/mirror/src/Supplements/Kernels/MainTheoremsAll.lean` | https://raw.githubusercontent.com/CocoSgt/riemann-hypothesis-lean/7cbf7a0c32fca1badf05931879a37c3f8a2b03b4/src/Supplements/Kernels/MainTheoremsAll.lean | 2026-11-22T17:22:04.080485+00:00 | 136 | `a209a6a2f6ea1cc4abe865996b909bfeef391adcb89d3a948858874cb5956fec` |
| `data/raw/upstream/mirror/src/Supplements/Kernels/MainTheoremsCritical.lean` | https://raw.githubusercontent.com/CocoSgt/riemann-hypothesis-lean/7cbf7a0c32fca1badf05931879a37c3f8a2b03b4/src/Supplements/Kernels/MainTheoremsCritical.lean | 2026-11-22T17:36:59.360743+00:00 | 319 | `793147c70274844b23a7977b41390e404910653c963fcdd5c84918185d7ff2bd` |
| `data/raw/upstream/verification/README.md` | https://raw.githubusercontent.com/leanprover-community/riemann-hypothesis/8f328277481a6178eb0dbbb262b2419a3c8bfe02/README.md | 2026-11-22T17:22:06.504559+00:00 | 8127 | `b3eff82d981f090aa8dd73ecaeccde037286ef690349085c4f188d73f2cfcfeb` |
| `data/raw/upstream/verification/mit-grh.html` | https://math.mit.edu/~drew/grh/ | 2026-11-22T17:22:10.893937+00:00 | 27863 | `020ef13ef25ccabe796b4ec7da9bb4242c3e71fb5a5e5d5019526ca3feb4dc78` |
| `data/raw/upstream/verification/src/Challenge.lean` | https://raw.githubusercontent.com/leanprover-community/riemann-hypothesis/8f328277481a6178eb0dbbb262b2419a3c8bfe02/src/Challenge.lean | 2026-11-22T17:22:07.651636+00:00 | 1222 | `a3cebbf30be6b9268a0ed413c9bbc256dfa9f4bfa04f1a75f144d135da5e21a5` |
| `data/raw/upstream/verification/verification/NOTES.md` | https://raw.githubusercontent.com/leanprover-community/riemann-hypothesis/8f328277481a6178eb0dbbb262b2419a3c8bfe02/verification/NOTES.md | 2026-11-22T17:22:08.286289+00:00 | 20783 | `b98f9898c825d80ab47f1272b1966060895e4b9d5487247f2d001be22a49a90f` |

## 3. Machine-readable provenance

- `indexes/files/files.json` and `.csv`: recursive raw-source inventory, sizes, MIME guesses, timestamps, and SHA-256.
- `data/manifests/sha256_manifest.txt`: standard checksum manifest.
- `data/processed/file_scan_state.json`: incremental size/mtime/hash state.
- `indexes/declarations/declarations.jsonl`: one stable record per scanned declaration, including source URL and SHA-256 when fetch metadata exists.
- `logs/source_fetch.log`: fetch-tool output.
- `logs/mirror_crosscheck.log`: three-file comparison against two other repository lines.
