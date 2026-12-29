# 第 12 章 尺寸估计与指数账

## 12.1 本章要证的不等式

第 11 章把 `CoreAtH` 作为数据包交给 `core_gm`。在 `core_gm` 内部还要完成一步纯实数的尺寸估计：把平衡不等式收成
\[
G-4X\le 26\,x^{1/2+(C+21/8)\varepsilon},
\tag{12.1}
\]
再用 \(x^{3\varepsilon/8}\ge26\) 把它变成
\[
G-4X\le x^{1/2+(C+3)\varepsilon}.
\tag{12.2}
\]
这里 \(X=x^{1/2+\varepsilon}\)，\(C\) 是 `ch_core` 输入的指数参数。最终输出中的“第二个 3”就来自这一步：
\[
3=\frac{13}{8}+1+\frac{3}{8}.
\tag{12.3}
\]

## 12.2 平衡不等式

`ch_core` 先把 `CoreAtH` 的尺寸信息写成
\[
Q\cdot\frac{\delta}{2}(G-4X)
\le \mathrm{Err}+\frac{2Q}{x},
\tag{12.4}
\]
其中
\[
Q=n_T\,m\,b,\qquad \delta=\frac{n_{T2}}n.
\tag{12.5}
\]
`SizeWindows` 给出
\[
\delta\ge x^{-\varepsilon},\qquad
x^{3\varepsilon/8}\ge26.
\tag{12.6}
\]
这些是 `CoreAtH`/`ChainTied` 的字段，不是本章重新证明的。它们的存在性由
`shapeWin` 的 `ChainTied` 构造项提供，第 11 章只负责字段层的翻译。

## 12.3 误差括号的放大

`Err` 被放大为
\[
\mathrm{Err}\le 10\,x^{C\varepsilon}\,Y\,Q,
\qquad
Y=x^{1/2+13\varepsilon/8}.
\tag{12.7}
\]
系数 \(10\) 来自四条尺寸估计相加：
\[
10=2+2+4+2.
\tag{12.8}
\]
这四条分别对应 `SZ.T1`–`SZ.T4` 的上界；本章不重证每条 `SZ.Tj`，只使用它们的和。

## 12.4 消去 \(Q\) 与吸收 \(2/x\)

由 (12.4)、(12.7)，并用 \(Q>0\)：
\[
\frac{\delta}{2}(G-4X)
\le 10\,x^{C\varepsilon}Y+\frac{2}{x}.
\tag{12.9}
\]
把 \(2/x\le1\) 吸进右边（在 \(x\ge2\) 的阈值之后），再乘 \(2\)：
\[
\delta(G-4X)\le22\,x^{C\varepsilon}Y.
\tag{12.10}
\]
这里的 \(22=2\cdot10+2\)：先乘 \(2\) 得 \(20\)，再把 \(2/x\le1\) 换成 \(+1\)，总计 \(20+2\)。

## 12.5 用 \(\delta\) 换一个 \(x^\varepsilon\)

由 (12.6)，\(\delta\ge x^{-\varepsilon}\)，所以
\[
x^{\varepsilon}\delta\ge1.
\tag{12.11}
\]
把 (12.10) 两边乘 \(x^\varepsilon\)：
\[
G-4X\le22\,x^{C\varepsilon}Y\,x^\varepsilon.
\tag{12.12}
\]
指数相加：
\[
x^{C\varepsilon}\cdot x^{1/2+13\varepsilon/8}\cdot x^{\varepsilon}
=x^{1/2+(C+13/8+1)\varepsilon}
=x^{1/2+(C+21/8)\varepsilon}.
\tag{12.13}
\]
因此
\[
G-4X\le22\,x^{1/2+(C+21/8)\varepsilon}.
\tag{12.14}
\]
再用 \(x^{3\varepsilon/8}\ge26\) 把系数 \(22\) 吸收：
\[
22\,x^{1/2+(C+21/8)\varepsilon}
\le x^{1/2+(C+21/8+3/8)\varepsilon}
=x^{1/2+(C+3)\varepsilon}.
\tag{12.15}
\]
这就是 (12.2)。

## 12.6 两项 \(13/8\) 的来源

\(13/8\) 不是随手选的常数。它由三部分组成：
\[
\frac{13}{8}=\frac12+1+\frac18.
\tag{12.16}
\]
在 `Y=x^{1/2+13\varepsilon/8}` 中，\(\frac12\) 是平方根主项，\(1\) 来自 `n_{T2}/n` 的下界换来的一个完整 \(\varepsilon\)，\(\frac18\) 是把 \(x^{\varepsilon/8}\) 型的小因子收进同一幂次。第 13 章只需知道它的总和是 \(13/8\)，不需要在本章重新分配每个子因子的来源。

## 12.7 与最终指数 7 的关系

第 12 章的第二个 3 进入 `ch_core` 的输出：
\[
GmA\le x^{1/2+(eD+eL+6)\varepsilon}+SigA.
\tag{12.17}
\]
第 13 章再用 \(SigA\le4\Lambda.o\,x^{1/2+\varepsilon}\) 和 \(x^\varepsilon\ge1+4\Lambda.o\)，把 \(4\Lambda.o\) 吸收成额外的一个 \(\varepsilon\)，得到
\[
\frac12+(eD+eL+7)\varepsilon.
\tag{12.18}
\]
所以指数 7 的分解是
\[
7=(eD+eL+3\text{ 的误差份})+3\text{ 的尺寸份}+1\text{ 的系数吸收份}.
\tag{12.19}
\]
严格地说，第一份写成 \(eD+eL+3\)，其中 3 是 `CErr` 的三项；最终 7 是由 \(3+3+1\) 加上 \(eD+eL\) 构成的。第 13 章会逐项对应。

## 12.8 本章的状态

- **[P]** 从 (12.4) 到 (12.15) 的实数推导；系数 10、22、26 和指数 \(13/8\)、\(21/8\)、\(3/8\) 的算术。
- **[I]** `SizeWindows`、`SZ.T1`–`SZ.T4`、`ch_core` 的平衡不等式；它们来自 `CoreAtH`/`ChainTied`，本章不重证。
- **[C]** `proposition_size_bound` 的源码证明体位于 `LipschitzWeightAndMinimum.lean:507-592`；本稿按行重建，不做本机 kernel 回放。
- **[F]** 本章证明的是“给定尺寸数据后如何收成幂次”，不是“尺寸数据为什么存在”。后者的构造项在 `shapeWin` 的 `topDesWin` 九项里；九项合成已重写，九项各自的证明体尚未逐行重写，因此仍不能声称完成全链核验。
