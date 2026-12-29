# 第 17 章　回到特征族：`lemmaL` 与 `ZeroFree`

本章把第 14–16 章的条件性极点排除定理送回 `CharFamily` 的零点语言。核心结论只有一条：

\[
\operatorname{WindowHyp}(F,\theta,\delta)
\quad\Longrightarrow\quad
\operatorname{ZeroFree}(F,\theta),
\qquad 0<\theta<1,\quad 0<\delta .
\]

这里不证明 `WindowHyp` 的无条件来源，也不把 `ZeroFree` 直接改写成 `EveryCharacter` 或黎曼猜想。

## 17.1 两个定义的准确含义

对 `CharFamily F`，记其指标集为 \(\iota\)，第 \(i\) 个 Dirichlet 特征为 \(\chi_i\)。

### 定义 17.1（`ZeroFree`）

\[
\operatorname{ZeroFree}(F,\theta)
\]

表示：对每个指标 \(i\) 和每个复数 \(s\)，只要

\[
\theta<\operatorname{Re}s,
\]

就有
\[
L(\chi_i,s)\ne0.
\]

所以 `ZeroFree` 是一个**逐特征、逐点的全称命题**。它没有说所有 Dirichlet L 函数都在 \(\operatorname{Re}s>\theta\) 非零，除非另外给出特征族与目标族之间的对应。

### 定义 17.2（`WindowHyp` 的输入地位）

`WindowHyp F θ δ` 是第 15 章使用的乘法窗口假设：对每个 \(\eta>0\) 和每个 \(Y_0\)，存在任意远的 \(Y\ge Y_0\) 与包络 \(R\)，使 `Gm(F,·)` 在 \([Y,Y^{1+\delta}]\) 上受控，并满足相应的积分上界。

本章只消费这个命题，不重新证明它。由第 15 章：

\[
\operatorname{WindowHyp}(F,\theta,\delta)
\Longrightarrow
\operatorname{WindowHypU}(\operatorname{gm}F,\theta,\delta).
\]

## 17.2 本章的三个输入

### 输入 A：第 14 章的 `PoleData`

存在 \(\Phi\)，使

\[
(\operatorname{gm}F,\Phi,\operatorname{zeroSet}F)
\]

满足 `PoleData` 的七字段：可测、增长、Laplace、正实部、解析、孤立、简单极点与留数。

其中

\[
Z:=\operatorname{zeroSet}F
\]

包含满足 \(\operatorname{Re}\rho>0\) 且某个 \(L(\chi_i,\rho)=0\) 或 \(L(\chi_i,\overline\rho)=0\) 的点。

### 输入 B：第 15 章的 `WindowHypU`

`WindowHypU` 使用同一个函数

\[
\operatorname{gm}(F,u)=\operatorname{Gm}(F,e^u).
\]

因此第 16 章的 Laplace 函数、增长函数和窗口函数是同一个对象，不需要额外换名或新假设。

### 输入 C：第 16 章的极点排除

在 \(0<\theta<1\)、\(\delta>0\) 下，

\[
\operatorname{PoleData}+\operatorname{WindowHypU}
\quad\Longrightarrow\quad
\forall\rho\in Z,\quad \operatorname{Re}\rho\le\theta.
\tag{17.1}
\]

结论是非严格 \(\le\theta\)。这不影响本章，因为 `ZeroFree` 的前提也是严格的 \(\theta<\operatorname{Re}s\)。

## 17.3 右半平面 \(\operatorname{Re}s\ge1\) 的经典非零性

本章需要另一条与 Landau 窗口无关的输入：

### 引理 17.3（特征族的右侧非零性）

对任意 `CharFamily F`、指标 \(i\) 和复数 \(s\)，若

\[
1\le\operatorname{Re}s,
\]

则
\[
L(\chi_i,s)\ne0.
\]

证明分两种情形。

1. 若 \(N_i=1\)，由 `CharFamily.adm` 可知 \(\chi_i\) 是模 \(1\) 的主特征，其 L 函数归约为 \(\zeta\)。使用经典定理
   \[
   \operatorname{Re}s\ge1\Longrightarrow \zeta(s)\ne0.
   \]
2. 若 \(\chi_i\ne1\)，使用 Dirichlet L 函数的经典非零性：
   \[
   \operatorname{Re}s\ge1\Longrightarrow L(\chi_i,s)\ne0.
   \]

证毕。

这条引理在源码中由 `charFamily_LFunction_ne_zero_of_one_le_re` 给出；它本身调用 `riemannZeta_ne_zero_of_one_le_re` 和 Dirichlet L 版本的经典定理。本章不重建这些深层证明，只把它们作为精确的经典输入。

**主特征在 \(s=1\) 的读法：** \(\zeta\) 在 \(1\) 有极点，不是零点。形式库中的“非零值”陈述不应被读成“\(\zeta(1)\) 是一个有限的非零复数”。本章只用“不是零点”，不计算 \(s=1\) 的值。

## 17.4 定理 17.4（`lemmaL`）

设 \(F\) 是 `CharFamily`，\(0<\theta<1\)，\(\delta>0\)。若

\[
\operatorname{WindowHyp}(F,\theta,\delta),
\]

则
\[
\operatorname{ZeroFree}(F,\theta).
\]

### 证明

固定指标 \(i\) 和复数 \(s\)，假设

\[
\theta<\operatorname{Re}s.
\tag{17.2}
\]

目标是证明 \(L(\chi_i,s)\ne0\)。反设

\[
L(\chi_i,s)=0.
\tag{17.3}
\]

由第 14 章取 `PoleData`，由第 15 章把 `WindowHyp` 换成 `WindowHypU`，再由式 (17.1) 得

\[
\forall\rho\in Z,\qquad \operatorname{Re}\rho\le\theta.
\tag{17.4}
\]

现在按 \(\operatorname{Re}s\) 是否至少为 \(1\) 分两种情形。

#### 情形 1：\(\operatorname{Re}s\ge1\)

引理 17.3 给出 \(L(\chi_i,s)\ne0\)，与反设 (17.3) 矛盾。

这个分支不使用窗口，也不使用第 16 章；它是右侧经典非零性直接覆盖的区域。

#### 情形 2：\(\operatorname{Re}s<1\)

由 \(0<\theta\) 和式 (17.2)，有

\[
0<\theta<\operatorname{Re}s<1.
\]

因此 \(s\) 满足 `zeroSet` 的正实部条件。再由反设 \(L(\chi_i,s)=0\)，取该指标 \(i\) 和 `zeroSet` 定义中的左侧析取，得到

\[
s\in Z.
\]

这里不需要共轭零点，也不需要证明 \(s\) 是 \(\Phi\) 的实际极点；`zeroSet` 的成员条件已经足够。

将式 (17.4) 应用于 \(s\)，得到

\[
\operatorname{Re}s\le\theta.
\]

但这与严格假设 \(\theta<\operatorname{Re}s\) 矛盾。

两种情形都矛盾，所以反设 (17.3) 不成立，即 \(L(\chi_i,s)\ne0\)。由于 \(i,s\) 任意，`ZeroFree F θ` 成立。证毕。

## 17.5 为什么只需要非严格极点排除

第 16 章输出的是

\[
\rho\in Z\Longrightarrow \operatorname{Re}\rho\le\theta,
\]

而不是 \(<\theta\)。`ZeroFree` 要排除的是

\[
\theta<\operatorname{Re}s.
\]

这两个不等式正好互补：若零点同时满足二者，就有

\[
\theta<\operatorname{Re}s\le\theta,
\]

直接矛盾。因此不需要加强第 16 章，也不需要处理 \(\operatorname{Re}s=\theta\) 的边界。

同样，`zeroSet` 要求 \(\operatorname{Re}s>0\)，而 `ZeroFree` 只给 \(\operatorname{Re}s>\theta\)。正因为本章保留 \(0<\theta\)，才有 \(\operatorname{Re}s>0\)。如果省略 \(0<\theta\)，`zeroSet` 的成员证明会缺一个前提。

## 17.6 从 `CharFamily` 回到 `Level`

第 15 章已经引入 `level_family`。本章把它与 `lemmaL` 接起来。

### 定理 17.5（`level_family` 的零点量词对应）

对每个 `Level` \(\Lambda\)，存在 `CharFamily F`，使

\[
\forall y,\qquad \operatorname{Gm}(F,y)=\Lambda.Gm(y),
\tag{17.5}
\]

并且对每个 \(\theta\)，

\[
\operatorname{ZeroFree}(F,\theta)
\quad\Longleftrightarrow\quad
\Lambda.\operatorname{ZeroFreeAbove}(\theta).
\tag{17.6}
\]

证明要点：`level_family` 以 \(\Lambda.KEPT\) 为指标集。主特征权重取 \(1\)，非主特征权重取 \(\Lambda.wt(\psi)\)；这些权重为正，且满足 `CharFamily.adm`。

式 (17.5) 来自 `level_family_sum`：它把主特征项和非主特征项分别与 `Level.Gm` 的定义对齐。

式 (17.6) 只是指标量词的翻译：

- 从左到右，若 \(\psi\in\Lambda.KEPT\)，把它看成子类型指标 \(i=\langle\psi,h_\psi\rangle\)，应用 `ZeroFree F θ`；
- 从右到左，若给定 \(i:F.\iota\)，取其底层的 \(\psi=i.1\) 与成员证明 \(i.2\)，应用 \(\Lambda.ZeroFreeAbove\)。

证毕。

### 推论 17.6（条件性的 Level 零自由结论）

设 \(0<\theta<1\)、\(\delta>0\)，取定理 17.5 给出的 \(F\)。若

\[
\operatorname{WindowHyp}(F,\theta,\delta),
\]

则
\[
\Lambda.\operatorname{ZeroFreeAbove}(\theta).
\]

证明：定理 17.4 给出 `ZeroFree F θ`，再由式 (17.6) 的从左到右方向即可。证毕。

这一步只改变量词外壳，不增加新的零点定理。

## 17.7 条件链的完整写法

把第 13–17 章接起来，当前能严格写的是：

\[
\begin{aligned}
&EAtH+CoreAtH &&\text{（未由 O1 关闭）}\\
&\quad\Downarrow && core\_gm\\
&\Lambda.Gm(y)\le y^\alpha &&\text{逐尺度条件上界}\\
&\quad\Downarrow && \alpha<\theta,\ y\ge1\\
&\text{幂窗口}\ \Lambda.Gm(y)\le y^\theta\\
&\quad\Downarrow && windowHyp\_of\_rpow\\
&\operatorname{WindowHyp}(F,\theta,\delta)\\
&\quad\Downarrow && lemmaL\\
&\operatorname{ZeroFree}(F,\theta)\\
&\quad\Longleftrightarrow && level\_family\\
&\Lambda.ZeroFreeAbove(\theta).
\end{aligned}
\]

这里最容易发生的过度声称，是把第一条条件竖线删掉，然后把后面写成无条件定理。当前不允许这样做。

## 17.8 与 `EveryCharacter` 和 \(s=1\) 的边界

本章没有证明 `EveryCharacter`，原因有三层：

1. **族的范围不同**：`ZeroFree F θ` 只覆盖给定 `CharFamily` 的有限指标；`EveryCharacter` 还涉及所有目标特征及其装配。
2. **参数范围不同**：本章固定 \(0<\theta<1\)，没有执行任何 \(\theta\to1/2\) 或最终参数选择。
3. **主特征极点不同**：`ZeroFree` 的“不是零点”并不把 \(\zeta\) 在 \(1\) 的极点变成有限非零值；`EveryCharacter` 对 \(\chi=1,s=1\) 的例外仍需在第 19 章单独保留。

因此，本章不能把“\(\Phi\) 在 \(1\) 解析”与“最终结论没有 \(s=1\) 例外”混为一谈。

## 17.9 本章未证明的内容

- 没有证明 `WindowHyp` 的无条件来源；O1/O2 仍开放。
- 没有重建 \(\operatorname{Re}s\ge1\) 的 zeta/Dirichlet L 非零性证明，只使用其经典形式。
- 没有证明 `EveryCharacter`，没有覆盖所有特征。
- 没有把 \(\theta\) 推到 \(1/2\)，没有声称黎曼猜想。
- 没有处理 `TieLocal` 的秩、对偶测度、局部高度和分叉。
- 没有本地运行 Lean kernel；本章是固定源码的数学重构。

## 17.10 本章小结

本章证明并量词对齐了：

\[
\boxed{
0<\theta<1,\ \delta>0,\ \operatorname{WindowHyp}(F,\theta,\delta)
\Longrightarrow \operatorname{ZeroFree}(F,\theta)
}
\]

以及
\[
\boxed{
\operatorname{WindowHyp}(F,\theta,\delta)
\Longrightarrow \Lambda.ZeroFreeAbove(\theta)
}
\]

其中 \(F\) 来自 `level_family`。

证明只分两支：\(\operatorname{Re}s\ge1\) 用经典非零性；\(\theta<\operatorname{Re}s<1\) 用第 16 章的非严格极点排除。第 14–17 章由此形成连续的条件性 Part V 接口，但全局无条件结论仍取决于 O1/O2 和下游章节。
