# Phase 7.6 结论：窗口账单的声明级来源

日期：2026-11-24。对象：固定提交 `7cbf7a0c32fca1badf05931879a37c3f8a2b03b4` 的已定位声明链。范围只限回答一个问题：窗口账单究竟由可除性与格尺寸的比较证明，还是 Chebyshev、Siegel–Weil、Bost 斜率不等式等已点名定理的直接代入。

## 结论

**No-Go。**

在已定位的源码声明链中，二者都不是：

1. `EAtH` 由 `HostConditions` 装配，不由窗口账单的比较证明产生。
2. `CoreAtH` 是一个存在性数据包；`ChainTied` 是另一个条件包。账单的尺寸要求写在谓词字段里，没有一条声明从可除性、格尺寸或体积比较推出这些字段。
3. `windowInequality_of_artinInputs` 明确把 `Tied → FamCoreConstantBounds` 当作输入定理；`tiedCore_of_chainTied` 只是把 `ChainTied` 的字段重排成 `CoreAtH`。这里没有新的数值比较。
4. 没有发现 Chebyshev、Siegel–Weil 或 Bost 斜率不等式被作为一个具名数值定理直接代入，从而产生 `EAtH`、`CoreAtH` 或主不等式。相关名称出现为输入包、字段名或上游接口，不出现为这条账单的证明体。

因此，Phase 7.6 不把窗口供给记成“已证明的比较”，也不把字段名记成“直接代入”。候选 F 保持未评级；VWin、theta、Siegel–Weil 的证明内部仍未分类。

## 最短证据链

`EAtH` 的字段是 `o_eq`、`kept`、`ps`、`shares`、`bdG`、`bdL`（`ExplicitFormulaErrorOfHostConditions.lean:144-151`）。其中 `shares` 只比较 `TT` 的局部计数与 `φ.lam`，不是全局格尺寸。唯一的构造定理 `EAtH.explicit_formula_error_of_host_conditions`（同文件 `:155-164`）从 `HostConditions`、`Shares` 和常数界得到 `EAtH`；它不调用可除性比较。

`CoreAtH`（`CoreAtH.lean:29-41`）要求存在 `U0`、`W`、`Top`、`Dd`、`C`、`ell`、`N`、`TT`、`T2`、`a`、`w` 等，并同时满足 `SizeData₂`、`ErrWindows`、`BNBoundsU`、`SizesA`、`ThinScales`、`CostWindows`、`RestSize`。它是一个 `Prop`，不是一条已证明的估计。

`ChainTied`（`TieGlobal.lean:97-114`）把 `TiePts`、`TieGlobal`、`TieLocal`、`TieArith` 与上述尺寸字段一起打包。`tiedCore_of_chainTied`（`LevelGmLeOnFamilyScales.lean:13-26`）拆开这个包，替换 `TT` 的表示，再把同一组字段重装为 `CoreAtH`；第 22–24 行没有新增不等式。

`windowInequality_of_artinInputs`（`WindowInequalityOfArtinInputs.lean:17-25`）的假设就是

\[
\forall Fm,\ Tied(Fm)\Rightarrow \exists i,\ CoreAtH(Fm.D(x,i)).
\]

它调用 `core_gm` 得到 \(\Lambda.Gm(x)\) 的指数上界。`core_gm`（`CoreGm.lean:12-15`）本身以 `EAtH` 和 `CoreAtH` 为前提。故 `core_gm` 是账单之后的加权上界，不是账单的来源。

工作稿所称的主不等式 `(M)` 在 Lean 中没有同名声明。离它最近的结构性载体是 `CoreAtH` 的存在性字段和 `ChainTied` 的条件包；两者都只规定数据必须满足哪些尺寸与预算关系，没有给出这些关系的证明。因此不能把 `core_gm` 或 `windowInequality_of_artinInputs` 反过来当作 `(M)` 的 Lean 证明。

## 最接近“比较”的两处

**`RestSize`**（`SChain.lean:53-58`）确实列出一组计数与尺度的比较，包括

\[
a_E\le 2xb,\quad x^{-\varepsilon/8}n/2\le n_T,\quad x^{-\varepsilon}\le n_{T2}/n,
\]
\[
x^{1/2-\varepsilon}\le m,\quad k\le n^2x^{1/2-\varepsilon}.
\]

但它是 `ChainTied`/`CoreAtH` 的字段，不是从可除性或其他算术数据证明出来的定理。它只规定数据必须满足的尺寸关系。

**`divinN_at`**（`DivinNOfHypV.lean:76-115`）是本轮唯一看到的、带实际证明的局部账目比较：在 `LinkN_at`、`vvTerm` 可和且 \(\sum vvTerm \le b\) 的前提下，把 `etaSum` 收成 `DIVinN_at`。它仍是条件性的；`LinkN_at` 没有被证明，`VVle` 相关的 `vvRecord`（同文件 `:17-57`）也以 `VVle` 为假设。它没有产生 `EAtH` 或 `CoreAtH`，也不是主不等式。

这两处合起来只说明：形式化内部存在一些“计数/预算吸收”引理；它们不等于窗口账单的比较证明。

## 文献窄核对

本轮只核对上述比较的陈述形态，不重做文献综述。

- Chebyshev 型论证比较整数的整除性与它的大小，误差含地板函数，结论停在常数倍上界；不是 \(\Lambda.Gm(x)\) 的窗口上界。
- Siegel–Weil 公式给出 theta 积分或质量公式的等式；不是 `etaSum`、`RestSize` 或 `CoreAtH` 的尺寸比较。
- Bost 斜率不等式约束算术曲面/向量丛的斜率；不是这里的 `CoreAtH` 数据包，也没有在已定位源码中作为具名数值引理出现。

没有检索到与这条账单同形的独立定理。但按协议，**未检索到不等于原创**。本阶段不据此给 F 任何原创性评级。

## 开放边界

本结论针对已定位声明链，不是对整个仓库的 kernel 级穷举。`VWinAt` 与 `HostExW` 的完整定义、`CoreAtH` 是否在未取文件中另有构造子、以及 `VWin` 的完整字段，仍需做一次定点来源核对。若找不到新的构造子或具名比较，No-Go 维持。

`divinN_at` 只登记为待评估观察，不升级为候选，不重建整段证明；它没有满足“脱离项目记录仍可独立陈述”的标准化条件。

## 状态

- 候选 F：未评级，不变。
- A、B、C、D、E：不改写。
- VWin、theta、Siegel–Weil 的证明内部：继续未分类。
- `core_gm`：仍是 K3 候选，不是全局原创性判决。
