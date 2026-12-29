# 第 3 章 解析数论约定

## 3.1 这一章的作用

后续所有窗口、极点、留数和函数方程都建立在同一套记号上。若同一符号在不同章节含义不同，整篇论文就无法逐行核对。本章只固定最终证明实际使用的版本，不重讲标准解析数论。

本章使用以下标签：

- **[C]** 经典定义或定理；
- **[P]** 由定义直接推出的恒等式；
- **[I]** 项目形式化中的接口约定，尚需与教科书记号逐一对应；
- **[F]** 仍需核对的细节。

## 3.2 zeta 与 Dirichlet L 函数

对 \(\operatorname{Re}s>1\)，定义
\[
\zeta(s)=\sum_{n=1}^\infty n^{-s},
\qquad
L(\chi,s)=\sum_{n=1}^\infty \chi(n)n^{-s},
\tag{3.1}
\]
其中 \(\chi\) 是模 \(N\) 的 Dirichlet 特征，\(N\ge1\)。两个级数在 \(\operatorname{Re}s>1\) 绝对收敛并在紧集上一致收敛，因此给出全纯函数。**[C]**

通过解析延拓：

- \(\zeta\) 延拓为 \(\mathbb C\setminus\{1\}\) 上的全纯函数，在 \(s=1\) 有简单极点，留数 \(1\)；
- 非主特征 \(L(\chi,\cdot)\) 延拓为整函数；
- 主特征 \(L(\mathbf1,\cdot)\) 与 \(\zeta\) 相差有限 Euler 因子，在 \(s=1\) 有简单极点。

**[C]** 这些是标准事实。第 20 章只使用函数方程和 Gamma/余弦的非零性，不在本章重证延拓。

## 3.3 Euler 积与对数导数

对 \(\operatorname{Re}s>1\)，
\[
L(\chi,s)=\prod_p\left(1-\chi(p)p^{-s}\right)^{-1},
\tag{3.2}
\]
其中乘积按素数取。取对数导数：
\[
-\frac{L'}{L}(\chi,s)
=\sum_p\sum_{m\ge1}\chi(p)^m(\log p)p^{-ms}.
\tag{3.3}
\]
**[P]** 由 (3.2) 逐项求对数导数得到；绝对收敛由 \(\operatorname{Re}s>1\) 保证。

对主特征，\(\chi(p)=1\)（在未分歧素数上），(3.3) 退化为 zeta 的 Dirichlet 级数：
\[
-\frac{\zeta'}{\zeta}(s)=\sum_{n\ge1}\Lambda(n)n^{-s},
\tag{3.4}
\]
其中 \(\Lambda(n)\) 是 von Mangoldt 函数。**[C]**

第 18 章的有限 Euler 因子使用 (3.2) 的局部因子，而不是 (3.3) 的整条级数。第 10–13 章的误差项则使用 (3.3) 的对数导数形式；两者不能混同。

## 3.4 Chebyshev 型函数

定义实值函数
\[
G_z(x)=\sum_{n\le x}\frac{\Lambda(n)}{n},
\tag{3.5}
\]
以及特征版本
\[
G_\chi(x)=\sum_{n\le x}\frac{\chi(n)\Lambda(n)}{n}.
\tag{3.6}
\]
**[I]** 这里采用项目源码的归一化：分母是 \(n\)，不是 \(1\) 或 \(\log n\)。不同教科书可能采用 \(\psi(x)=\sum_{n\le x}\Lambda(n)\) 或 \(\sum_{n\le x}\Lambda(n)/n\)；本稿固定 (3.5)–(3.6)，后续公式全部按此版本。

对有限特征族 \(F=\{(\chi_i,a_i)\}_{i=1}^r\)，\(a_i>0\)，定义
\[
Gm(F,x)=G_z(x)+
\sum_{i=1}^r a_i\operatorname{Re}G_{\chi_i}(x).
\tag{3.7}
\]
若族中包含主特征，则 (3.7) 已经带有它的实部贡献；第 14 章的 `poleData` 会对主特征单独用 \((s-1)\zeta(s)\) 修正。

`Level` 版本记为
\[
\Lambda.Gm(x)=G_z(x)+
\sum_{\psi\in\Lambda.KEPT\setminus\{1\}}
\Lambda.wt(\psi)\operatorname{Re}G_{\psi.\chi}(x),
\tag{3.8}
\]
其中非主权重在循环 level 上取
\[
\Lambda.wt(\psi)=(3\Lambda.o+1)^{-1}.
\tag{3.9}
\]
**[I]** `wt` 的完整定义还包含 `psK` 特例；第 14 章会说明主特征权的处理。

## 3.5 增长与阈值

以下两个增长界在不同位置使用：

1. **平方增长界**：对 \(y\ge1\)，
\[
|G_\chi(y)|\le C_\chi y^2.
\tag{3.10}
\]
它只用于打开 \(\operatorname{Re}s>2\) 的 Laplace 积分，不用于窗口矛盾。

2. **窗口上界**：第 13 章的 `core_gm` 给出
\[
\Lambda.Gm(x)\le x^{1/2+(eD+eL+7)\varepsilon}.
\tag{3.11}
\]
它只在 \(x\) 足够大、且窗口数据满足 `EAtH/CoreAtH` 时成立。

把 (3.10) 与 (3.11) 混用会得到错误结论：平方增长是全局粗界，窗口上界是局部精细界；前者用于收敛，后者用于零点排除。

## 3.6 常数记号

本稿固定以下记号：

- \(eD,eL\)：`CoreAtH` 中的除法/损失预算指数；
- \(CErr=C.eDiv+C.eLoss+3\)：显式公式误差指数；
- \(K,KBig,cHH,eK,CL\)：只影响阈值、不进入最终指数的常数；
- \(\Lambda.o\)：`Level` 的指数，等于 `Frame` 的 \(\varphi.o\)；
- \(\theta\)：零点排除的目标实部界，满足 \(0<\theta<1\)；
- \(\delta\)：窗口宽度参数，\(\delta>0\)；
- \(\varepsilon\)：小参数，满足 \(0<\varepsilon\)，并按窗口阈值取足够小。

**[I]** \(KBig\) 和 \(CErr\) 的完整定义式尚未逐行展开；本稿只使用它们在 `core_gm` 中的上界关系。第 12–13 章会说明这不影响指数账。

## 3.7 本章的状态

- **[C]** zeta/L 函数的级数、Euler 积、解析延拓和函数方程。
- **[P]** 对数导数公式、\(Gm\) 的线性组合定义、权重关系。
- **[I]** `G_\chi` 的精确归一化、`wt` 的完整定义、`Level.Gm` 的主特征项。
- **[F]** 若后续章节使用 \(\sum\Lambda(n)\) 而非 \(\sum\Lambda(n)/n\)，必须回到本章改记号；当前稿统一使用 (3.5)–(3.8)。
