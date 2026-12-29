# 外部形式化核验基线

本文件记录公开核验，不记录本机编译。本项目没有重新安装 Lean，没有重编 175,187 个模块，也没有重放 kernel。这些结果仍作为形式化基线：未在本地重做，不把它们写成未验证。

本项目自己的工作是源码审查和数学重构。二者分开。

## 核验对象

| 项目 | 公开记录 |
|---|---|
| 作者与公布 | Levent Alpöge，与 Claude 合作；2026-11-20，https://alpo.ge/remark.pdf |
| 原始归档 | `https://alpo.ge/lean.tar.gz.part01` 至 `part14`，拼接后 239,275,554 字节 |
| 归档 SHA-256 | `9631b4f020199e580ba86178cb56c6e9b09f690c2369a80dc4334aa93f49c7fc` |
| 与归档逐字节对应的 Git 树 | `leanprover-community/riemann-hypothesis` 的 `40e56bab026552e089d7afcfeff08d2defb9c005`。提交说明写明这是解压后的 `lean/` 目录，没有改文件 |
| 本项目阅读用的镜像 | `CocoSgt/riemann-hypothesis-lean` 的 `7cbf7a0c32fca1badf05931879a37c3f8a2b03b4` |
| 源码树对象 | 两边的 `src` 树都是 `b41b516b1f7baee4d83ced235ecc71fd43c97695` |
| Lean | `leanprover/lean4:v4.33.1`。MIT 记录里的 Lean commit 是 `819816b2` |
| Mathlib | `0df444a360eaa60ab8c11dca51a86af692955474`，标签 `v4.33.1` |

`lakefile.toml`、`lake-manifest.json`、`lean-toolchain` 的 Git blob 在两个 commit 上相同。CocoSgt 的 `README.md` 是镜像说明，不在原始树里。本地 99 个源文件与 `40e56bab` 逐字节一致。日志：`logs/phase6_version_correspondence.txt`。对应关系表：`version_correspondence.md`。

本机没有重新下载 239 MB 的 tar.gz。整树对应性来自 Git 树对象相同，以及社区提交说明把该树认定为上述归档。

## 联合声明

- 机构：Lean 与 Mathlib 社区，Lean FRO 与 Mathlib Initiative 背书
- 日期：2026-11-21 13:55 UTC
- 链接：https://leanprover-community.github.io/blog/posts/riemann-hypothesis/
- 本地早期副本：`data/raw/upstream/community/lean-verification-2026-11-21.html`，抓取于声明发布当天，内容与上述页面的四条结论一致

声明认定：Mathlib 中的黎曼猜想陈述是所证命题；库能够编译；五个标题定理与只 import Mathlib 的挑战文件经 `comparator` 和 `con-leche --compare` 比对一致；导出证明由 Lean 官方 kernel、`con-leche`、`con-ron` 以及其他独立检查器接受。检查跑在导出的证明上，不执行源码里的元程序。

## MIT 记录

- 研究者：Andrew Sutherland（MIT），页面写明检查与 Claude Code 一起运行
- 链接：https://math.mit.edu/~drew/grh/
- 本项目在 2026-11-23 读到的页内更新时间：2026-11-22 16:20 UTC
- 仓库里的 HTML 副本抓取更早，页内时间是 2026-11-22 04:35 UTC。基线以下表为准，不以那份较早副本里尚未写上的行为准

该页在 16:20 UTC 写出的结果：

| 检查 | 结果 |
|---|---|
| 175,187 个模块，Lean v4.33.1，Mathlib v4.33.1 | 编译通过，零错误 |
| 五个标题定理的公理 | 只有 `propext`、`Classical.choice`、`Quot.sound` |
| 环境中的 axiom | 15 个，都在 `Init` |
| Mathlib `.olean` | 与官方缓存逐字节一致 |
| 沙箱中重新 `lake build Main` | 通过，导出与公布导出逐字节相同 |
| `leanchecker` 对每个模块的 kernel replay | 175,187 / 175,187 通过 |
| `nanoda` 对完整导出 | 接受 |
| `con-leche` master 对完整导出 | 接受，1,468,418 个声明 |
| `con-leche --compare` 与 `con-ron --compare` | 五个定理均由解答证成 |
| `lean4lean` 对编译模块 | 175,187 / 175,187 通过；其中 5 个在提高步数上限后通过 |
| 导出文件上的 Lean 默认 kernel 与 paranoid kernel，以及 `lake comparator` 的 kernel 阶段 | 该时间点仍标为 running。模块级 `leanchecker` 已经通过。联合声明则把官方 kernel 对导出的检查写为已完成 |

范围说明也在该页：这里的 GRH 是全体 Dirichlet L 函数，不包括 Dedekind zeta、Hecke L 或一般自守 L 函数。

## 本项目没有做的事

没有本地 `lake build`，没有本地 `#print axioms`，没有本地 kernel replay，没有另建服务器。形式化结论引用上表和联合声明。数学重构引用本地源码行号，那些文件与 `40e56bab` 的 `src` 树是同一个 Git 对象。
