# 第 20 章 函数方程与临界带反射

## 20.1 本章的数学任务

第 19 章给出了开右半平面上的非零性：
\[
\operatorname{Re}w>\frac12,\quad w\ne1
\Longrightarrow \zeta(w)\ne0.
\tag{20.1}
\]
要在整个临界带内证明零点都在临界线上，必须把左半平面的零点 \(s\) 反射到右半平面的 \(1-s\)，再用 (20.1) 排除。反射不是“由对称性显然”，而是函数方程、Gamma 因子、余弦因子和极点例外共同给出的一条计算。

本章先写 zeta 版本，再写 Dirichlet \(L\) 版本。两版的共同结构是：

\[
\boxed{
F(s)=E(s)F(1-s),\quad
F(1-s)\ne0,\quad E(s)\ne0
\Longrightarrow F(s)\ne0.
}
\tag{20.2}
\]

难点不在代数，而在 \(E(s)\) 的零点分类必须与目标中排除的平凡零点完全一致。

## 20.2 zeta 的函数方程

Mathlib 固定版本给出的方向是：若 \(w\ne1\) 且 \(w\notin-\mathbb N\)，则
\[
\zeta(1-w)
=2(2\pi)^{-w}\Gamma(w)
\cos\left(\frac{\pi w}{2}\right)\zeta(w).
\tag{20.3}
\]
**[C]** 这是经典函数方程；项目使用 Mathlib 的 `riemannZeta_one_sub`，本稿不重证。

令 \(w=1-s\)，得到本章实际使用的方向：
\[
\zeta(s)
=\underbrace{2(2\pi)^{-(1-s)}
\Gamma(1-s)
\cos\left(\frac{\pi(1-s)}2\right)}_{E(s)}
\zeta(1-s).
\tag{20.4}
\]
注意复指数是 \(-(1-s)\)，最后一个因子是 \(\zeta(1-s)\)。不能把 (20.4) 写成倒数方向，也不能把 \(E(s)\) 与 \(E(1-s)\) 混同。

## 20.3 右半平面分支

设 \(s\) 是 \(\zeta\) 的非平凡零点，\(s\ne1\)，且 \(s\) 不是负偶数。若 \(\operatorname{Re}s>1/2\)，由 (20.1) 直接得到矛盾。因此只需处理 \(\operatorname{Re}s<1/2\)；\(\operatorname{Re}s=1/2\) 就是目标。

## 20.4 左半平面分支

假设
\[
\operatorname{Re}s<\frac12,\qquad \zeta(s)=0,\qquad
s\notin\{-2,-4,-6,\ldots\},\qquad s\ne1.
\tag{20.5}
\]

先排除 \(s=0\)。若 \(s=0\)，则 \(\zeta(0)=0\)，与 \(\zeta(0)=-1/2\) 矛盾。因此 \(s\ne0\)。

令 \(w=1-s\)。则
\[
\operatorname{Re}w=1-\operatorname{Re}s>\frac12.
\]
并且 \(w\ne1\)，否则 \(s=0\)。由 (20.1)，\(\zeta(w)\ne0\)。

函数方程 (20.4) 还要求 \(w\notin-\mathbb N\)。对任意 \(n\in\mathbb N\)，
\[
\operatorname{Re}(-n)=-n\le0<\frac12<\operatorname{Re}w,
\]
故 \(w\ne-n\)。于是 (20.4) 的全部前提成立。代入 \(\zeta(s)=0\)：
\[
0=E(s)\zeta(1-s).
\tag{20.6}
\]
若 \(E(s)\ne0\)，则右边两个因子都非零，矛盾。

### 20.4.1 常数与复幂因子

\(2\ne0\)，\(\pi\ne0\)，故底数 \(2\pi\ne0\)。对非零复底数和任意复指数，复幂非零：
\[
2(2\pi)^{-(1-s)}\ne0.
\tag{20.7}
\]

### 20.4.2 Gamma 因子

由 \(\operatorname{Re}(1-s)>1/2>0\)，Gamma 在正实部半平面无零点：
\[
\Gamma(1-s)\ne0.
\tag{20.8}
\]
**[C]** 这是 Gamma 的经典非零性；Mathlib 形式化为 `Complex.Gamma_ne_zero_of_re_pos`。

### 20.4.3 余弦因子

反设
\[
\cos\left(\frac{\pi(1-s)}2\right)=0.
\]
复余弦的零点分类给出
\[
\frac{\pi(1-s)}2=\left(k+\frac12\right)\pi,
\qquad k\in\mathbb Z.
\]
消去 \(\pi\)：
\[
1-s=2k+1,\qquad s=-2k.
\tag{20.9}
\]
分三类：

- \(k<0\)：\(k\le-1\)，故 \(\operatorname{Re}s=-2k\ge2\)，与 \(\operatorname{Re}s<1/2\) 矛盾；
- \(k=0\)：\(s=0\)，已由 \(\zeta(0)\ne0\) 排除；
- \(k>0\)：令 \(n=k-1\in\mathbb N\)，则 \(s=-2(n+1)\)，与“非负偶数”假设矛盾。

故
\[
\cos\left(\frac{\pi(1-s)}2\right)\ne0.
\tag{20.10}
\]

这一步的数学内容是：余弦因子可能的零点恰好是偶整数；正偶数被左半平面条件排除，\(0\) 被 \(\zeta(0)\ne0\) 排除，负偶数正是目标定义排除的平凡零点。

### 20.4.4 合并

由 (20.7)、(20.8)、(20.10)，
\[
E(s)\ne0.
\]
又 \(\zeta(1-s)\ne0\)，与 (20.6) 矛盾。因此左半平面不存在满足 (20.5) 的零点。结合右半平面和临界线，得到
\[
\boxed{
\zeta(s)=0,\ s\notin\{-2,-4,\ldots\},\ s\ne1
\Longrightarrow \operatorname{Re}s=\frac12.
}
\tag{20.11}
\]

## 20.5 Dirichlet L 函数的反射

对原特征 \(\psi\)，用 completed \(L\)-函数
\[
\Lambda(\psi,s)=\Gamma_\psi(s)L(\psi,s)
\tag{20.12}
\]
和函数方程
\[
\Lambda(\psi,s)=\Lambda(\psi^{-1},1-s).
\tag{20.13}
\]
**[C]** 这是 Dirichlet \(L\) 函数的经典 completed 函数方程；源码对应 `completedLFunction_one_sub`。本章只使用其声明和 \(\Gamma_\psi\) 的非零性，不重证常数因子的具体形式。

设 \(0<\operatorname{Re}s<1\)，\(L(\psi,s)=0\)。由 (20.12)，\(\Lambda(\psi,s)=0\) 或 \(\Gamma_\psi(s)=0\)。Gamma 因子在 \(0<\operatorname{Re}s<1\) 内非零，所以
\[
\Lambda(\psi,s)=0.
\]
由 (20.13)，
\[
\Lambda(\psi^{-1},1-s)=0.
\]
再由商式 \(\Lambda=L\cdot\Gamma\)，并注意 \(1-s\ne0\)，得到
\[
L(\psi^{-1},1-s)=0.
\tag{20.14}
\]
而
\[
\operatorname{Re}(1-s)=1-\operatorname{Re}s>\frac12.
\]
若第 19 章的 `EveryCharacter` 已给出右半平面非零，则 \(L(\psi^{-1},1-s)\ne0\)，与 (20.14) 矛盾。因此原特征在临界带内的零点满足 \(\operatorname{Re}s=1/2\)。

非原特征由第 18 章的 change-of-level 公式化到原特征；这一步不改变实部，只增加有限 Euler 因子。于是所有 Dirichlet 特征的临界带零点都在临界线上。

## 20.6 端点与例外

以下端点必须显式处理，不能在压缩时省略：

1. \(s=0\)：zeta 分支用 \(\zeta(0)=-1/2\) 排除；L 分支用 \(1-s\ne1\) 的商式条件。
2. \(s=1\)：zeta 的极点；L 的主特征极点。两者都不进入零点结论。
3. 负偶数：zeta 的平凡零点；余弦因子恰在 \(s=-2k\) 退化，故目标定义必须排除它们。
4. \(\operatorname{Re}s=1/2\)：直接返回，不需要反射。
5. \(0<\operatorname{Re}s<1\)：Dirichlet 临界带分支的起点；临界带外的零点由其他论证处理，本章不混用。

## 20.7 本章的状态

- **[P]** 由函数方程 (20.4)、非零因子 (20.7)–(20.10) 和左半平面矛盾组成的 zeta 反射；Dirichlet 版本的商式/逆特征反射。
- **[C]** zeta 函数方程、Gamma 非零、余弦零点分类、completed L 函数方程。
- **[I]** `EveryCharacter` 的右半平面非零仍是第 19 章的条件输出；本章不把它当前提已证。
- **[F]** completed L 函数的精确常数因子、`gammaFactor` 的奇偶性分支、`changeLevel` 的有限指标集，未在本章逐行展开；这些是接口核对项，不影响反射的代数骨架，但影响“完全自足”的 claim。
