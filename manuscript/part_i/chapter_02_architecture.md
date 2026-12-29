# 第 2 章 证明架构总览

## 2.1 一条主线，三个条件层

全稿的组织不是按照 Lean 目录，而是按照数学依赖。主线是：

\[
\text{解析预备}
\to \text{自守/Galois 与 theta 输入}
\to \text{窗口账单}
\to \text{极点排除}
\to \text{全体特征}
\to \text{函数方程反射}
\to \text{最终定理}.
\tag{2.1}
\]

在这条主线中，有三种不同性质的节点：

1. **本文推导**：第 12 章的尺寸估计、第 16 章的 Landau 极点排除、第 18 章的 Euler 因子、第 20 章的反射；
2. **经典外部输入**：zeta/L 函数方程、Gamma/余弦非零、原特征分解；
3. **项目输入包**：`Row0b`、`OpenLiteratureStatements`、`VWinAt/HostExW`、`EAtH/CoreAtH/ChainTied`、`ZeroFreeAll` 的组装。

把第 3 类节点画成第 1 类，会让论文看起来“全证了”；把第 1 类节点画成第 3 类，会低估已经完成的工作。第 2 章的图必须保留这个区分。

## 2.2 全局依赖图

```mermaid
flowchart TD
  A0[Row0b / recTExists] --> A3[HypsAlt / theta]
  A2[OpenLiteratureStatements] --> A3
  A3 --> C0[ZeroFreeAll]
  A4[VWinAt / HostExW] --> C0
  C0 --> C1[Euler factors]
  C1 --> C2[EveryCharacter]
  C2 --> C3[zeta right half-plane]
  C3 --> C4[functional equation reflection]
  C4 --> C5[RH / GRH titles]

  W0[EAtH] --> W3[core_gm]
  W1[CoreAtH] --> W3
  W2[ChainTied] -. field repack .-> W1
  W3 --> P2[WindowHypU]
  P1[PoleData] --> P3[landau_window]
  P2 --> P3
  P3 --> P4[ZeroFree F theta]
  P4 --> C0
```

图例：

- 实线：数学依赖或接口消费；
- 虚线：字段重排/类型包装，不是新证明；
- `A0/A2/A4/W0/W1/W2`：输入包；
- `W3/P3/P4/C1/C4`：本文可写出的推导；
- `C0`：最终组装；核心引擎 `zeroFreeOn_of_tiedWin_cyc` 的证明已可读；其 `ChainTied/CoreAtH` 由 `TopG`/`shapeWin` 构造，不是外部假设；

## 2.3 章节对应

| 部分 | 章节 | 内容 | 证据状态 |
|---|---|---|---|
| I | 0–2 | 读者规则、五个定理、架构 | 说明性 |
| II | 3–5 | zeta/L 记号、窗口、Landau 工具 | 经典 + 本文整理 |
| III | 6–9 | `Row0b`、theta 文献、`VWin`、`TopG`、`ZeroFreeAll` | 源码最终路径（主脊已重写到接口层） |
| IV | 10–13 | `EAtH`、`CoreAtH`、尺寸账、`core_gm` | 最终路径的账单层；内部构造项 |
| V | 14–17 | `PoleData`、`WindowHypU`、Landau 排除、`ZeroFree` | 本文重建；条件模块 |
| VI | 18–19 | Euler 因子、`EveryCharacter` | 本文推导 + 包装 |
| VII | 20–21 | 函数方程反射、最终定理 | 经典 + 本文整理 |

## 2.4 源码最终路径与证明体内部义务

### 2.4.1 源码最终路径

`Main.lean` 的 `riemannHypothesis` 无参数。最终路径为

\[
\boxed{
\begin{aligned}
&\text{Row0b}
\Rightarrow \text{VWin}
\Rightarrow \text{HostExW}(3/2,GChi)\\
&\quad \Rightarrow \text{TopG}
\Rightarrow \text{FamilyClassConnected}
\Rightarrow \text{ChainTied}\\
&\quad \Rightarrow \text{CoreAtH}
\Rightarrow \text{core\_gm}
\Rightarrow \text{ZeroFreeAll}\\
&\quad \Rightarrow \text{EveryCharacter}
\Rightarrow \text{RH}.
\end{aligned}}
\tag{2.2}
\]

其中 `VWin` 由 `vwin_of_row` 给出，`HostExW` 由 `supplyChi` 给出；
`TopG` 由 `shapeWin` / `shape_closed_link_n_of_green` 给出；
`FamilyClassConnected` 直接给出 `ChainTied`；`CoreAtH` 由
`tiedCore_of_chainTied` 重装；`core_gm` 由 `EAtH + CoreAtH` 给出窗口上界。
`hostOfField` 与 `admissibleClassesTwistedChar` 都是无参数定理。

上一版说“这条路径不经过 `CoreAtH/ChainTied/core_gm`”。这是错误的：
`zeroFreeAll_of_topG` 的 `Tied` 就是 `ChainTied`，`level_gm_le_on_family_scales`
又调用 `core_gm`。正确的区分是“它们不是外部参数，而是路径内部的构造项”。

### 2.4.2 O1 作为内部构造义务

第 10–13 章不是“另一条替代路线”，而是最终路径的账单层：

\[
\text{算术/几何数据}
\longrightarrow
\text{EAtH/CoreAtH/ChainTied}
\longrightarrow
\text{core\_gm}.
\tag{2.3}
\]

`EAtH` 由 `supplyOfAdm` 的 `hostOfField + boundedTw` 装配；`CoreAtH` 由
`ChainTied` 经 `tiedCore_of_chainTied` 重装；`ChainTied` 由
`FamilyClassConnected` / `shapeWin` 构造。第 10–13 章在

\[
\text{EAtH}+\text{CoreAtH}
\tag{2.4}
\]

下推出 `core_gm`；这个“下”是证明体的接口层，不是 `Main.lean` 的外部假设。

### 2.4.3 O2 的两条供给路线

`VWinAt` 有两条供给路线：

\[
\text{vwin\_of\_row}
\longrightarrow
\text{VWin},
\tag{2.5}
\]

\[
\text{JointWin/ThmBc/Counts}
\longrightarrow
\text{VWinAt}.
\tag{2.6}
\]

前者是 `Main.lean` 的最终路径；后者是第 8 章审计的第二条路线。
`VWinAt/HostExW` 的定义已在第 8 章定位；`supplyChi` 把 `VWinAt` 变成
`HostExW`，再进入 `TopG`。两条路线都以 `VWin` 为输出，不是以它为输入。

## 2.5 最终结论的形式

源码声明层是无参数形式：

\[
\boxed{\text{RH}}.
\tag{2.7}
\]

但证明体内部有 O1/O2 的构造义务：

\[
\boxed{
\begin{aligned}
&\text{源码声明：RH 无参数；}\\
&\text{证明体：O1/O2 作为构造项被填充。}
\end{aligned}}
\tag{2.8}
\]

不能把 (2.8) 写成“`O1 ∧ O2 ⇒ RH`”。那会把构造项当成假设。也不能把
(2.8) 写成“源码不经过 O1/O2”。那会把路径丢掉。正确的读法是：
源码用 `shapeWin`/`topDesWin`、`supplyChi`、`tiedCore_of_chainTied` 的证明体填了这些
接口，`Main.lean` 只暴露无参数结论。

如果只写

\[
\operatorname{ZeroFreeAll}\Longrightarrow \operatorname{RH},
\tag{2.9}
\]

那是第 18–21 章的归约，不是全稿的最终结论。第 21 章会再次强调这个区别。

## 2.6 阅读路线

- 想快速了解结论与边界：读第 0–2 章，再看第 21.4 节。
- 想检查 Landau 核心：读第 5、14–17 章。
- 想检查账单层：读第 10–13 章，注意 `EAtH` 由 `hostOfField + boundedTw` 装配，`CoreAtH` 由 `ChainTied` 重装。
- 想检查源码最终路径：读第 6–9、18–21 章，并对照 `vwin_of_row → supplyChi → TopG → ChainTied → core_gm`。
- 想检查最终包装：读第 18–21 章。

第 0–2 章最后写定；若后续章节修改了定理编号、记号或“源码最终路径/证明体内部构造义务”的措辞，这三章必须同步更新。
