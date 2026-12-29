# 版本对应

判断标准：本地文件的字节是否等于公开核验所针对的那棵源码树。核验树是 `leanprover-community/riemann-hypothesis` 的 `40e56bab026552e089d7afcfeff08d2defb9c005`。该提交说明认定它是 `lean.tar.gz`（SHA-256 `9631b4f020199e580ba86178cb56c6e9b09f690c2369a80dc4334aa93f49c7fc`）解压后的 `lean/` 目录。

本项目从 `CocoSgt/riemann-hypothesis-lean` 的 `7cbf7a0c32fca1badf05931879a37c3f8a2b03b4` 取文件。GitHub API 给出的对象编号：

| 路径 | 对象 | 状态 |
|---|---|---|
| `src` | 树 `b41b516b1f7baee4d83ced235ecc71fd43c97695` | 两个 commit 相同，整棵源码树已确认对应 |
| `lakefile.toml` | blob `07e85dc8afcf28b4885a8f092154c8b74c8cf800` | 已确认对应 |
| `lake-manifest.json` | blob `b4d1ec31575a26b2159ec3a262b482bc051f3f6f` | 已确认对应 |
| `lean-toolchain` | blob `a8afa7d1b02d96f0671eba854a8dc4b416beb473`，内容 `leanprover/lean4:v4.33.1` | 已确认对应 |
| Mathlib pin | `0df444a360eaa60ab8c11dca51a86af692955474` | 与核验记录中的 Mathlib `v4.33.1` 一致 |
| CocoSgt `README.md` | 镜像说明 | 不在原始树中，不参与证明 |

另外把本地 `data/raw/upstream/mirror` 下全部 99 个 `.lean`、`lakefile.toml`、`lake-manifest.json` 和 `lean-toolchain` 与 `40e56bab` 的同路径原始文件做了 SHA-256 比较：99 个一致，0 个不一致，0 个缺失。这是整树对象相同之外的抽查，抽查集合就是本项目读过的全部 Lean 文件。

因此 Phase 5 和 Phase 6 写到的每一个本地 Lean 文件都标记为已确认对应。没有尚未确认的已分析源文件。

未纳入对应表的东西：本机没有的其余源文件。它们属于同一棵 `src` 树，但本项目没有逐个打开。数学结论只对已经阅读的文件负责。

社区仓库在 `40e56bab` 之后的提交改过 `src/`，包括删文件和缩短证明。那些后续提交不是本表里的核验树。Deicyde 当前 `main` 上的 `Main.lean` 与这份原始树不一致，见 `logs/mirror_crosscheck.log`。本项目不使用那条当前分支。
