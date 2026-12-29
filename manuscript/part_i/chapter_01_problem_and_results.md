# 第 1 章 问题与主要结论

## 1.1 问题

Riemann 猜想（RH）问：zeta 函数的非平凡零点是否都在临界线
\[
\operatorname{Re}s=\frac12
\]
上。等价地，对
\[
\zeta(s)=0,\qquad s\notin\{-2,-4,-6,\ldots\},\qquad s\ne1,
\]
是否必有 \(\operatorname{Re}s=1/2\)。

本稿还讨论其 Dirichlet \(L\) 函数版本：对所有正模特征 \(\chi\)，临界带内的零点是否都在临界线上，以及开右半平面 \(\operatorname{Re}s>1/2\) 是否无零点。

## 1.2 五个标题陈述

**定理 A（RH，Mathlib 形式）**
\[
\forall s\in\mathbb C,\quad
\zeta(s)=0,\quad
s\notin\{-2,-4,\ldots\},\quad
s\ne1
\Longrightarrow \operatorname{Re}s=\frac12.
\tag{1.1}
\]

**定理 B（显式零点形式）** 与 A 等价，写成
\[
\forall s,\quad
\zeta(s)=0\to
(\neg\exists n\in\mathbb N,\ s=-2(n+1))\to
s\ne1\to
\operatorname{Re}s=\frac12.
\tag{1.2}
\]

**定理 C（全体 Dirichlet 特征右半平面非零）**
\[
\forall N>0,\ \forall\chi\ \text{模 }N,\ \forall s,\quad
\frac12<\operatorname{Re}s,\quad
(\chi\ne1\lor s\ne1)
\Longrightarrow L(\chi,s)\ne0.
\tag{1.3}
\]

**定理 D（全体 Dirichlet 特征临界带零点）**
\[
\forall N>0,\ \forall\chi\ \text{模 }N,\ \forall s,\quad
0<\operatorname{Re}s<1,\quad L(\chi,s)=0
\Longrightarrow \operatorname{Re}s=\frac12.
\tag{1.4}
\]

**定理 E（原特征临界带零点）** 把 D 的量词限制到原特征。

这五个陈述对应源码 `Main.lean` 的五个定理；它们的定义在 `Statements.lean` 中固定。**[C]**

## 1.3 证明策略

整个证明不是“直接估计零点”，而是以下五段：

1. **窗口上界**：从窗口账单得到加权 Chebyshev 型函数的上界
\[
\Lambda.Gm(x)\le x^{1/2+(eD+eL+7)\varepsilon}.
\tag{1.5}
\]
2. **极点排除**：把 \(Gm\) 的 Laplace 变换在零点处写成简单极点，用高阶导数/留数/最近极点论证排除实部大于 \(\theta\) 的极点，得到单族零自由。
3. **原特征全局化**：把单族零自由组装成 `ZeroFreeAll`。
4. **Euler 因子**：把原特征非零推广到所有 Dirichlet 特征，得到 `EveryCharacter`。
5. **函数方程反射**：把左半平面零点反射到右半平面，得到临界线结论和 RH。

用依赖图表示：
\[
\boxed{
\begin{aligned}
&\text{窗口账单}+\text{Landau 极点排除}\\
&\quad\Longrightarrow \text{原特征 }ZeroFreeAll\\
&\quad\Longrightarrow \text{所有特征 }EveryCharacter\\
&\quad\Longrightarrow \text{zeta 右半平面非零}\\
&\quad\Longrightarrow \text{反射}\Longrightarrow \text{RH}.
\end{aligned}}
\tag{1.6}
\]

## 1.4 源码最终路径与本稿的重建路线

必须先区分两个层次。

**源码声明层。** `Main.lean` 给出的是无参数定理：

```lean
theorem riemannHypothesis : RiemannHypothesis := rhOfAll
```

`rhOfAll` 来自 `MainTheorems.lean` 的 `rh_of_every allChi`，`allChi` 来自 `everyCharacter`；`everyCharacter` 由 `everyCharacter_of_row` 和 `galoisLocalGlobalStrong_recParameter` 装配。`galoisLocalGlobalStrong_recParameter` 又由 `geoOne_holds` 与 `tLiftK` 给出。完整路径不是四步，而是：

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
\tag{1.7}
\]

这条链不含 `O1`/`O2` 作为**外部参数**：`VWin` 由 `vwin_of_row` 从 `Row0b` 造出；`HostExW` 由 `supplyChi` 从 `VWinAt` 造出；`EAtH` 的 `bdG/bdL` 由 `hostOfField` 与 `boundedTw` 供给；`ChainTied` 由 `FamilyClassConnected` 给出，而 `FamilyClassConnected` 由 `TopG` 给出，`TopG` 由 `shapeWin` 构造。

但必须同时承认：`ChainTied/CoreAtH/core_gm` **在路径上**。`zeroFreeAll_of_topG` 的 `Tied` 就是 `ChainTied`；`level_gm_le_on_family_scales` 又通过 `windowInequality_of_artinInputs` 调用 `core_gm`。上一版说“最终路径不经过 `core_gm`”，这是错误的。正确的区分是：

\[
\boxed{
\text{源码最终路径：无 O1/O2 参数；}
\qquad
\text{证明体内部：O1/O2 作为构造项被填充。}
}
\tag{1.8}
\]

`JointWin/ThmBc/Counts` 是 `VWinAt` 的第二条供给路线；`linkCore` 是 `ChainTied` 的第二条构造路线。它们可以独立成立，也可以被最终路径绕过；不能把它们的存在反过来说成“最终路径需要它们”。

## 1.5 本稿不主张什么

- 不主张本稿已经完成 Lean/Lake 编译、kernel replay 或 `#print axioms`；
- 不主张本稿已经独立核验源码最终路径的每一步；
- 不主张 theta/Howe–Siegel–Weil 文献接口已经逐条核实；
- 不主张第 10–13 章的 `EAtH/CoreAtH` 已由本稿逐字段重写；它们在最终路径上，但本稿只重建到接口层；
- 不主张本稿的页数是实际排版页数。

## 1.6 主要贡献的准确定位

在已读范围内，本稿的贡献是：

1. 把固定源码中的证明组织翻译成可逐章阅读的数学文本；
2. 重建窗口化 Landau 极点排除的完整抽象论证；
3. 明确区分源码最终路径、证明体内部构造义务、经典输入和未核验接口；
4. 给出源码最终路径的无参数形式，同时保留 `ChainTied/CoreAtH/core_gm` 作为路径内部结构，而不是把它们误写成外部假设或“替代路线”。

是否构成“新定理/新证明路线”，不在本稿的主张范围内；Phase 7.5 的贡献分层仍是当前最准确的评估。
