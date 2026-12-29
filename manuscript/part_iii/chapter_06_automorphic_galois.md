# 第 6 章 自守—Galois 输入

## 6.1 输入包 `Row0b`

第 19 章的 `EveryCharacter` 不是从解析估计直接得到的。它的最上游是自守—Galois 数据包 `Row0b`。本章解释这个包在证明中的位置，不把包内的深层构造写成已证。

**[I]** `Row0b` 是一个命题类型，数学上可读为：

> 对每个 CM 数域 \(E\)、代数闭包 \(\Omega/E\)、素数 \(l\)、复嵌入 \(\iota:\overline{\mathbb Q}_l\simeq\mathbb C\)、权 \(a\ge1\)，以及满足正则代数性与极化对条件的尖点自守数据 \(\pi\) 和实子域上的 Hecke 特征 \(\chi\)，存在一个连续、半单的 \(l\)-adic Galois 表示
> \[
> r:G_{E,\Omega}\to GL_a(\overline{\mathbb Q}_l),
> \]
> 带有权 \(wt\)、Hodge–Tate 多重集 \(HT\)，并满足局部—全局相容条件 `PropsB`。

`PropsB` 的字段可概括为：

| 字段 | 数学内容 |
|---|---|
| `cont` | \(r\) 连续 |
| `ss` | \(r\) 半单 |
| `away` | 在远离 \(l\) 的素点与局部自守数据相容 |
| `weights` | \(r\) 的 Hodge–Tate 权与 \(\pi\) 的无穷特征标一致 |
| `weights_conj` | 权在复共轭下的关系与 CM 极化相容 |
| `above` | \(l\) 上方的晶体/de Rham/潜在半稳定与局部相容数据 |

**[F]** 这是结构化的数学阅读，不是对 `CuspSub`、`PolarizedPair`、`LocBridge`、`TypeLaw` 等自定义类型的逐字段重写。深层局部几何定义未在本稿展开。

## 6.2 局部对应 `IsRecT` 与 `RecTExists`

`Row0b` 的量词里有一个局部相容谓词 `IsRecT h rc`。它表示存在局部 Artin 映射 \(a\)，使 \(rc\) 满足一组 `LawsT`：

- 维度保持；
- 一维特征与 Artin 映射相容；
- Langlands 分段和；
- 尖点表示映到不可约 Weil–Deligne 数据；
- 归一化扭转；
- 中心特征的模与精确值；
- 特征扭转；
- 对偶/逆步相容；
- 在 `Good` 范围内的单射性；
- 深度与驯良性；
- `TypeLaw` 的有限域/惯性型条件。

`RecTExists` 则要求：对所有相关数域、代数闭包、赋值环和地方数据，存在某个 \(rc\) 满足 `IsRecT`。**[I]**

两者不可混同：
\[
\text{Row0b}\ \text{使用}\ \text{IsRecT}\ \text{作为局部相容判定},
\qquad
\text{RecTExists}\ \text{提供局部对应的存在性}.
\tag{6.1}
\]
`everyCharacter_of_row` 只显式接收一个 `row` 参数，但证明体内直接引用 `recTExists`；它是第二个输入，不是 `row` 的字段。

## 6.3 具体 `row` 从哪里来

主定理不使用“任意 `row` 作为公理”。源码使用具体项
\[
R_0=\texttt{galoisLocalGlobalStrong\_recParameter}.
\tag{6.2}
\]
它的上游路线是
\[
\texttt{geoOne\_holds}+\texttt{tLiftK}
\longrightarrow \texttt{CoreAll}
\longrightarrow \texttt{Row0}
\longrightarrow \texttt{Row0b}.
\tag{6.3}
\]
对应文件包括 `WeightOneGeometricRealization.lean`、`TLiftK.lean`、`Development.lean` 和 `GaloisRepresentationsOfThetaLift.lean`。

**[I]** `geoOne_holds` 的几何实现、`tLiftK` 的 theta-lift 输入、`coreAll_of` 和 `rest` 的内部证明未在本稿展开。它们是把 `Row0b` 变成具体项的上游，不是第 6 章能独立重写的解析估计。

## 6.4 `row` 提供什么，不提供什么

`row` 提供：

- 自守—Galois 的全局存在性；
- 局部—全局相容证书；
- 权/Hodge–Tate 信息；
- 进入文献接口和 `VWin` 的同一份数据包。

`row` **不提供**：

- 右半平面非零；
- 窗口账单的数值比较；
- `EAtH/CoreAtH`；
- Euler 因子非零；
- 函数方程反射。

因此不能把 `Row0b` 写成“非零定理”。它的作用是让第 7–9 章有输入对象，而不是直接给出零点排除。

## 6.5 `row` 进入两个分支

源码的 `everyCharacter_of_row` 把同一个 `row` 证明项分送两次：
\[
O=\langle R,R,R\rangle:\operatorname{OpenLiteratureStatements},
\qquad
V=\operatorname{vwin\_of\_row}(R).
\tag{6.4}
\]
两个 `R` 进入文献结构的不同字段（CarU/Caraiani 与 PairU），第三个 `R` 构造 `VWin`。**[I]** 这是接口复用，不是“同一个假设证明了两件不同的事”。`VWin` 的构造仍依赖 `automorphic_window_of_inputs` 和 theta/文献输入。

## 6.6 本章的状态

- **[P]** `Row0b` 的量词结构、`PropsB` 字段的数学翻译、`IsRecT/RecTExists` 的分工、`row` 到两个分支的接口。
- **[I]** `Row0b`、`PropsB`、`IsRecT`、`RecTExists` 的完整形式化定义；`geoOne_holds`/`tLiftK`/`coreAll_of` 的内部。
- **[C]** 自守—Galois 对应、局部 Langlands 相容、Hodge–Tate 权的标准背景。
- **[F/O2]** `VWin` 的完整定义、theta 文献接口的深层证明仍是第 7–8 章的未决项；本章不把 `row` 的存在性当作窗口账单。
