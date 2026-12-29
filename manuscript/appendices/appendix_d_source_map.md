# 附录 D Lean 来源映射

## D.1 固定版本

- 源码提交：`7cbf7a0c32fca1badf05931879a37c3f8a2b03b4`
- 源码树：`b41b516b1f7baee4d83ced235ecc71fd43c97695`
- Lean：`v4.33.1`
- Mathlib：`0df444a3`
- 社区基线：`40e56bab`

源码根：`data/raw/upstream/mirror/src/`。

## D.2 章节—声明映射

| 章节 | 主要声明 |
|---|---|
| 6 | `Row0b`、`IsRecT`、`RecTExists`、`galoisLocalGlobalStrong_recParameter` |
| 7 | `OpenLiteratureStatements`、`nonempty_hyps_definite_side_of_closed_bound`、`boundAtTwoThree_linked_of_recT` |
| 8 | `VWinAt`、`HostExW`、`TopG`、`supplyChi` |
| 9 | `zeroFreeAll_of_topG`、`zeroFreeOn_of_tiedWin_cyc` |
| 10 | `EAtH`、`EAtH.explicit_formula_error_of_host_conditions` |
| 11 | `CoreAtH`、`RestSize`、`ChainTied`、`tiedCore_of_chainTied` |
| 12 | `proposition_size_bound`、`large_x_eventually` |
| 13 | `core_gm`、`sigA_le`、`ch_core` |
| 14 | `PoleData`、`poleData`、`poleData_char`、`poleData_abstract` |
| 15 | `WindowHypU`、`windowHypU_of_windowHyp` |
| 16 | `landau_window`、`landau_dichotomy`、`landau_nearest` |
| 17 | `lemmaL`、`ZeroFree`、`level_family` |
| 18 | `Imprimitive`、`LFunction_changeLevel` |
| 19 | `EveryCharacter`、`plugAll` |
| 20 | `rh_of_right`、`rh_of_every`、`critLine` |
| 21 | `MainTheorems`、`Main`、`Statements` |

## D.3 未定位声明

- `KBig`/`CErr` 完整定义式；
- `TieLocal` 深层字段；
- `OpenLiteratureStatements` 的文献内部。

`VWinAt`、`HostExW`、`HostConditions` 的定义已定位：

- `VWinAt`：`ExistsPageN.lean:44`；
- `HostExW`：`ThinScalesIffHostBound.lean:120`；
- `HostConditions`：`Analytic.lean:163`。

`zeroFreeOn_of_tiedWin_cyc` 的证明体已在 `TopWin.lean:68-93` 定位，并在第 9 章重写；它不再是“未定位声明”。它消费 `ChainTied/CoreAtH`，而 `ChainTied` 由 `FamilyClassConnected`/`TopG`/`shapeWin` 构造，`CoreAtH` 由 `tiedCore_of_chainTied` 重装；`core_gm` 是这条链上的窗口上界。源码最终路径由 `vwin_of_row → supplyChi → TopG → ChainTied → core_gm` 给出，O1/O2 是这条路径的内部构造义务，不是 `Main.lean` 的外部参数。

源码最终路径的声明位置：

- `Main.lean:4`：`riemannHypothesis := rhOfAll`；
- `Supplements/Kernels/MainTheorems.lean`：`allChi`、`rhOfAll`；
- `CharacterBoxes/MainConclusion.lean:10`：`everyCharacter`；
- `IntegralStructures/RowSrc.lean:6`：`galoisLocalGlobalStrong_recParameter`；
- `DenseThresholdCases/VwinOfRow.lean:4`：`vwin_of_row`；
- `CharacterBoxes/SupplyChi.lean:8`：`supplyChi`；
- `CharacterBoxes/EveryCharacter.lean:8`：`plugWin`。

这些条目在正文中标为 `[C]` 或 `[I]`，不作为本机已编译定理。
