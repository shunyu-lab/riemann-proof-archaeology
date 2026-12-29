# Riemann Proof Archaeology — 手稿状态

## 主文件

- `riemann_proof_archaeology_full_draft.md`：22 章 + 附录 A–F 的合订稿。公开仓库按章节保存；运行 `python scripts/assemble_full_draft.py` 可生成本文件。

## 章节目录

- `part_i/`：第 0–2 章；
- `part_ii/`：第 3–5 章；
- `part_iii/`：第 6–9 章；
- `part_iv/`：第 10–13 章；
- `part_v/`：第 14–17 章（已修复并复核）；
- `part_vi/`：第 18–19 章；
- `part_vii/`：第 20–21 章；
- `appendices/`：附录 A–F。

## 状态

- 22 章已成文，结构完整；
- 第 14–17 章是 Landau 极点排除与单族零自由的证明模块；
- 第 10–13 章是最终路径上的账单层：`EAtH` 由 `hostOfField + boundedTw`
  装配，`CoreAtH` 由 `ChainTied` 重装，`core_gm` 由 `EAtH + CoreAtH`
  给出窗口上界；
- 第 6–9 章展开 `VWinAt/HostExW`、`TopG`、`FamilyClassConnected`、
  `ChainTied` 与 `ZeroFreeAll`；
- 源码最终路径为
  `Row0b → VWin → HostExW → TopG → ChainTied → CoreAtH → core_gm → ZeroFreeAll → EveryCharacter → RH`；
  `Main.lean` 的 `riemannHypothesis` 无参数；
- `VWinAt/HostExW` 的定义已定位；O1/O2 不是 `Main.lean` 的参数，而是
  证明体内部的构造义务；`JointWin/ThmBc/Counts` 与 `linkCore` 是第二条
  供给/构造路线，不是最终路径的必经节点；
- `shapeWin` 与 `shape_closed_link_n_of_green` 都由 `topDesWin` 的九项
  合成 `ChainTied`；两条路线都取 `Cabs=2,C0=3,eD=2,eL=0`，所以最终路径
  的 `core_gm` 指数是 `1/2+9ε`；
- 没有完成 Lean/Lake 编译、kernel replay，没有实际 PDF/Word 排版；2026-11-26 的 `lake build Main` 尝试因工作树/依赖未建全而失败，未生成项目 olean。

## 结论形式

源码声明层：

\[
\text{RH}\quad\text{（无参数）}.
\]

证明体内部：

\[
\text{O1/O2 的构造项}\Longrightarrow \text{RH}.
\]

不能把“源码未证明”与“本稿尚未逐字段重写 `shapeWin`/`core_gm`”混为一谈，
也不能把“无参数”写成“没有中间义务”。本轮已重写 `core_gm` 的 74 行和
`shapeWin` 的 `topDesWin` 九项合成；仍未逐行重写的是九项各自的证明体
与 `EAtH/CoreAtH` 的内部字段。

## 审计

- `../analysis/phase8_3/full_draft_audit.md`：全稿编排与一致性审计；
- `../analysis/phase8_4/source_final_path_audit.md`：源码最终路径审计（第二版，包含 `ChainTied/CoreAtH/core_gm`）；
- `../analysis/phase8_4/O1_O2_core_construction.md`：O1/O2 的精确展开与构造阶梯（注意其替代路线说明）；
- `../analysis/phase8_5/core_gm_line_by_line.md`：`core_gm` 的阈值、`CErr`、`hmain`、指数 7 逐行审计；
- `../analysis/phase8_5/shapewin_line_by_line.md`：`shapeWin`/`shape_closed_link_n_of_green` 的 `topDesWin` 九项与固定常数审计；
- `../analysis/phase8_2_integration_audit/phase8_2r_post_repair_review.md`：第 14–16 章修复后复核；
- `../analysis/phase8_3/chapter_17_review.md`：第 17 章验收。
