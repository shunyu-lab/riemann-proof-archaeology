# 第 7 章 文献接口与 theta 组装

## 7.1 这一章不是“背景介绍”

`Row0b` 给出自守—Galois 数据，但它本身不产生窗口估计。要得到 `VWin`，还需要一组 theta/Howe–Siegel–Weil 文献输入。源码把这些输入打包为 `OpenLiteratureStatements` 与 `HypsAlt`。本章的任务是把这些包拆成可读的数学对象，并明确哪些是定理、哪些只是字段。

**[I]** 本章不重证 Howe 对偶、Siegel–Weil 公式或 theta lift 的存在性；它只给出这些接口在证明中的位置和当前证据等级。

## 7.2 `OpenLiteratureStatements` 的字段

文献包可概括为七个输入：

\[
P,\ F,\ hA,\ hM,\ hX,\ hL,\ hN.
\tag{7.1}
\]

对应数学内容：

1. **\(P\)**：published results / Green 型结果。它提供 `greenRegularCharacters` 字段和若干全局构造。
2. **\(F\)**：first published results，提供 theta 积分、局部匹配和形状接口。
3. **\(hA\)**：theta integrals agreement。它断言不同构造路线给出的 theta 积分在所需测试向量上一致。
4. **\(hM\)**：local matching。它断言局部自守数据与 Galois/Weil–Deligne 数据在指定测试函数下匹配。
5. **\(hX\)**：covolume bound。它给出与体积/格相关的上界。
6. **\(hL\)**：`RecTExists` 的 GL 层提升，用来把局部对应送入全局 `HypsAlt`。
7. **\(hN\)**：由 `P.nLink` 和 `boundAtTwoThree_linked_of_recT` 派生的局部 `nLink` 界。它不是 `everyCharacter_of_row` 的第八个显式前提，而是 `Nonempty HypsAlt` 构造内部的输入。

**[F]** 这些字段名只是接口层的数学翻译。`published_results_eigen`、`published_results_first` 的完整定义、文献作者/版本/定理号没有在本稿核实；不能因为字段名像定理名就把它们写成“已引用定理”。

## 7.3 theta 组装的三层

### 7.3.1 第一层：几何/解析对象

`HypsAlt` 是非空假设包，包含：

- 局部延拓；
- linked bundle；
- Fourier 系数拟合；
- evaluation grid；
- covolume 条件；
- 测试向量与局部匹配；
- `DefiniteSideCondition`。

**[I]** `nonempty_hyps_definite_side_of_closed_bound` 的证明体从 Howe/Siegel–Weil 结果和测试向量构造这些对象。其内部顺序在源码中可读为：

1. 由 Howe/Siegel–Weil 得到泛函分离；
2. 由测试向量和 theta/local-matching 得到 `RowRat`；
3. 构造 Fourier 拟合和 evaluation grid；
4. 生成局部延拓、linked bundle 与 covolume；
5. 输出 `Nonempty (HypsAlt ... DefiniteSideCondition)`。

**[F]** 每一步的深层估计没有独立重建；本稿只记录它们如何进入非空假设包。

### 7.3.2 第二层：Green–VWin 到 `ZeroFreeAll`

由 \(P\) 的 `greenRegularCharacters` 得到 Green 输入 \(G\)。调用
\[
Z=\texttt{zero\_free\_all\_of\_green\_v\_win}(G,V,H).
\tag{7.2}
\]
它的分解是：

1. `shape_closed_link_n_of_green G` 给出 `TopShapeAlt`；
2. `forall_goal_of_shape_of_hyps` 把 `TopShapeAlt` 和非空 `H` 变成 `TopG`；
3. `supplyChi ψ (V ψ)` 给每个原特征所需的 `HostExW`；
4. `zeroFreeAll_of_topG` 输出 `ZeroFreeAll`。

**[P/I]** 第 1–2 步是接口组装；第 3 步是 `VWin` 供给；第 4 步是第 9 章的 `TopG` 引擎。

### 7.3.3 第三层：`ZeroFreeAll` 到 `EveryCharacter`

这是第 18–19 章的 Euler 因子/量词包装，不属于 theta 组装。把它混进第 7 章会让读者误以为 theta 直接给出所有 Dirichlet 特征的非零。

## 7.4 `HypsAlt` 的非空性不是零自由

`Nonempty (HypsAlt ...)` 只说明假设包可以被构造出来。它不说明：

- 窗口账单的数值比较成立；
- `EAtH/CoreAtH` 被证明；
- `VWin` 的每个窗口都可用；
- 零点被排除。

因此，
\[
\text{Nonempty Hyps}\ \not\Rightarrow\ \text{ZeroFreeAll}.
\tag{7.3}
\]
正确的方向是
\[
\text{Hyps}+\text{Green}+VWin
\Longrightarrow \text{ZeroFreeAll}.
\tag{7.4}
\]
`Hyps` 是三个输入之一，不是结论。

## 7.5 Howe/Siegel–Weil 的准确位置

Howe 对偶和 Siegel–Weil 公式在项目中出现为：

- theta 积分的泛函分离；
- 局部匹配的存在性；
- 体积/质量公式的等式；
- 测试向量的选择。

它们 **不** 直接给出：

- `etaSum`、`RestSize` 或 `CoreAtH` 的尺寸比较；
- `VWinAt` 的完整窗口数据；
- `EAtH` 的显式公式误差。

**[F/O2]** 项目只定位到字段和组装，没有核实到具体文献定理号、版本和假设。Phase 7.6 的窄文献核对确认：Chebyshev 型论证、Siegel–Weil 等式、Bost 斜率不等式都不是这条窗口账单的同形定理。未检索到不等于不存在，但当前稿不能把它们写成已引用。

## 7.6 本章的状态

- **[P]** 七个输入的分工、theta 组装的三层、`HypsAlt` 非空性与零自由的区分。
- **[I]** `OpenLiteratureStatements` 的完整字段、`nonempty_hyps_definite_side_of_closed_bound` 的内部。
- **[C]** Howe 对偶、Siegel–Weil 公式、theta lift 的标准背景。
- **[F/O2]** 文献作者/版本/定理号、局部匹配的精确假设仍未核实。`VWinAt` 与 `HostExW` 的完整定义已在 `ExistsPageN.lean:44`、`ThinScalesIffHostBound.lean:120` 定位；它们属于源码最终路径的接口，不是 theta 文献接口。第 7 章仍只能把 theta 文献部分写成“输入包”，不能写成“已证文献定理”；这不妨碍 `Main.lean` 的最终路径在声明层无参数。
