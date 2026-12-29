# 第 5 章 极点排除引理的解析预备

## 5.1 这一章要准备什么

第 16 章要证明：若 \(g(u)=Gm(F,e^u)\) 满足对数窗口条件，且 \(\Phi\) 是它的 Laplace 变换，则 \(\Phi\) 的极点实部不超过 \(\theta\)。证明由五块组成：

1. 归一化高阶导数的核估计；
2. 窗口内/窗口外的积分分解；
3. 零点集的局部有限性；
4. 最近极点与实/非实二分；
5. 指数增长矛盾。

本章把这些工具写成可引用的引理，具体计算留给第 16 章。

## 5.2 归一化核

对 \(a>0\)、\(u\ge0\)、\(k\in\mathbb N\)，有
\[
\frac{(au)^k}{k!}\le e^{au}.
\tag{5.1}
\]
因此
\[
\frac{u^k e^{-au}}{k!}\le a^{-k}.
\tag{5.2}
\]
并且
\[
\int_0^\infty \frac{u^k e^{-au}}{k!}\,du=a^{-(k+1)}.
\tag{5.3}
\]
**[P]** (5.1) 是 Taylor 系数非负； (5.3) 是 Gamma 积分的标准化形式。

这两个估计是把“高阶导数”换成“固定分母的幂”的关键。没有 (5.2)，极点项和窗口项无法在同一尺度比较。

## 5.3 窗口与尾部

固定 \(\sigma>2\)，令
\[
w_k(u)=\frac{u^k e^{-\sigma u}}{k!},
\qquad
h_k(u)=\frac{u^k e^{(2-\sigma)u}}{k!}.
\tag{5.4}
\]
对 \(z=\sigma+i\gamma\)，定义
\[
I_k(z)=\int_0^\infty g(u)\frac{u^k}{k!}e^{-zu}\,du.
\tag{5.5}
\]
则
\[
\|I_k(\sigma+i\gamma)\|
\le\int_0^\infty |g(u)|w_k(u)\,du,
\tag{5.6}
\]
\[
\operatorname{Re}I_k(\sigma)
=\int_0^\infty g(u)w_k(u)\,du.
\tag{5.7}
\]
把 \(|g|+g\) 拆成窗口内和窗口外：

- 窗口内：若 \(0\le R\) 且 \(g\le R\)，则
\[
|g|+g\le2R,
\qquad
w_k(u)\le\frac{e^{-\theta u}}{(\sigma-\theta)^k}.
\tag{5.8}
\]
因此窗口贡献不超过
\[
\frac{2}{(\sigma-\theta)^k}
\int_U^V R(u)e^{-\theta u}\,du.
\tag{5.9}
\]
- 窗口外：由 (4.4)，
\[
|g|+g\le2C_0e^{2u},
\]
所以尾部贡献不超过
\[
2C_0\int_{(0,\infty)\setminus[U,V]}h_k(u)\,du.
\tag{5.10}
\]

**[P]** (5.6)–(5.10) 是三角不等式、实部估计和积分拆分；不需要 \(g\) 的符号。

## 5.4 尾部参数

对 \(0\le l<s\)，有
\[
\int_{(0,\infty)\setminus[U,V]}
\frac{u^k e^{-su}}{k!}\,du
\le e^{-lV}(s-l)^{-(k+1)}
+e^{lU}(s+l)^{-(k+1)}.
\tag{5.11}
\]
证明要点：在右尾乘 \(e^{l(u-V)}\ge1\)，在左尾乘 \(e^{l(U-u)}\ge1\)，再用 (5.3)。

对固定 \(\delta>0\)，取
\[
l=2+\frac6\delta,\qquad
M=l(1+\delta),\qquad
\sigma=M(2+l).
\tag{5.12}
\]
对 \(U\ge1\)，取
\[
k=\left\lceil\left(1+\frac\delta2\right)\sigma U\right\rceil,
\qquad
V=(1+\delta)U.
\tag{5.13}
\]
则 \(k\ge U\)，且两个尾部项由 \(C/\sigma^k\) 控制，其中
\[
C=\frac{e}{\sigma-2-l}+\frac{1}{\sigma-2+l}.
\tag{5.14}
\]
**[P]** 这些参数的作用是让 \(k\) 随 \(U\) 线性增长，而尾部仍以固定底 \(\sigma^{-1}\) 指数衰减。

## 5.5 高阶导数与窗口不等式

由 (4.7)，
\[
\frac{(-1)^k\Phi^{(k)}(s)}{k!}=I_k(s).
\tag{5.15}
\]
取窗口 \(U,V=(1+\delta)U\)，设
\[
\int_U^V R(u)e^{-\theta u}\,du\le e^{\eta U}.
\tag{5.16}
\]
由 (5.9)、(5.10)，
\[
\begin{aligned}
&\left\|\frac{(-1)^k\Phi^{(k)}(\sigma+i\gamma)}{k!}\right\|
+\operatorname{Re}\left(\frac{(-1)^k\Phi^{(k)}(\sigma)}{k!}\right)\\
&\le
\frac{2e^{\eta U}}{(\sigma-\theta)^k}
+2C_0\frac{C}{\sigma^k}\\
&\le
\frac{(2+2C_0|C|)e^{\eta U}}{(\sigma-\theta)^k}.
\end{aligned}
\tag{5.17}
\]
最后一步用 \(0<\sigma-\theta<\sigma\) 和 \(1\le e^{\eta U}\)。**[P]** 这是第 16 章 `landau_window_key` 的数学内容。

## 5.6 零点集局部有限

若 \(Z\) 在正实部半平面内每一点都有去心邻域不含 \(Z\)，则对任意 \(z\) 和 \(r<\operatorname{Re}z\)，\(Z\cap\overline B(z,r)\) 有限。证明：闭球紧，每点有去心邻域，有限子覆盖后只剩有限个可能点。**[P]**

这一步只使用 `PoleData.iso`，不使用 RH。第 14 章会把 `iso` 从“L 函数不恒为零”推出。

## 5.7 实/非实二分

令
\[
F=Z\cap\overline B(\sigma,\sigma-\theta).
\tag{5.18}
\]
由 5.6，\(F\) 有限。

- 若 \(F=\varnothing\)，球内无极点，可直接进入最近非实极点路线。
- 否则选 \(\rho_s\in F\) 最小化 \(d(w)=\operatorname{dist}(w,\sigma)\)，令 \(d=d(\rho_s)\)。
- 若存在 \(\rho_1\in Z\) 使
\[
\sigma-\operatorname{Re}\rho_1<d,
\tag{5.19}
\]
则进入非实/最近极点路线。
- 否则所有最小距离点满足
\[
\operatorname{dist}(w,\sigma)\le\sigma-\operatorname{Re}w.
\tag{5.20}
\]
几何上这迫使
\[
w=\sigma-d\in\mathbb R.
\tag{5.21}
\]
这样的最近点只有一个；其他点有正的最小距离，取稍大的球就只剩这个实极点 \(\beta=\sigma-d\)。

**[P]** 这是 `landau_dichotomy` 的几何内容。实分支不是额外假设，而是有限集最小距离的必然结果。

## 5.8 最近非实极点

若 \(\rho_1\in Z\) 且
\[
\sigma-\operatorname{Re}\rho_1<D<\sigma,
\tag{5.22}
\]
取 \(\gamma\) 靠近 \(\operatorname{Im}\rho_1\)，令 \(z=\sigma+i\gamma\)。在 \(z\) 附近的有限极点半球中，选择距离最近的 \(\rho\)。

两个不同极点 \(a,b\) 与 \(z\) 等距，会迫使 \(\gamma\) 落在由 \(a,b\) 的实部/虚部决定的有限例外集。取 \(\gamma\) 避开这个有限集，最近极点唯一。再由有限性，存在 \(r\) 使
\[
\|z-\rho\|<r\le D,
\tag{5.23}
\]
且球内无其他极点。**[P/C]** 这是 `landau_nearest` 的数学内容；技术参数 \(\gamma\) 的作用就是打破等距。

## 5.9 Cauchy 与简单极点

对解析函数，Cauchy 估计给出常数 \(M\)，使
\[
\left\|\frac{\Phi^{(k)}(z)}{k!}\right\|\le\frac{M}{r'^k}.
\tag{5.24}
\]
若
\[
\Phi(s)=\frac{c}{s-\rho}+h(s),
\tag{5.25}
\]
则
\[
\frac{(-1)^k}{k!}\frac{d^k}{ds^k}\left(\frac{c}{s-\rho}\right)(z)
=\frac{c}{(z-\rho)^{k+1}}.
\tag{5.26}
\]
对余项 \(h\) 用 (5.24)，得到
\[
\left\|
\frac{(-1)^k\Phi^{(k)}(z)}{k!}
-\frac{c}{(z-\rho)^{k+1}}
\right\|\le\frac{M}{r'^k}.
\tag{5.27}
\]
**[P]** 极点主项是精确的，只有解析余项被估计。

## 5.10 指数矛盾

设 \(0<d<e\)，\(c>0\)。令
\[
L=\log\frac ed>0,\qquad
\eta=\frac L2,\qquad
U_0=\frac{2|C|}{cL}.
\tag{5.28}
\]
对 \(U\ge U_0\)、\(k\ge U\)，令 \(X=e^{\eta U}\)。由 \(1+\eta U\le X\) 和 \(U_0\) 的选择，
\[
|C|<cX.
\tag{5.29}
\]
又
\[
X^2=e^{LU}\le e^{kL},
\qquad
e^k=d^ke^{kL}.
\tag{5.30}
\]
因此
\[
\frac{Ce^{\eta U}}{e^k}
=\frac{CX}{d^ke^{kL}}
<\frac{cX^2}{d^ke^{kL}}
\le\frac{c}{d^k}.
\tag{5.31}
\]
**[P]** 这说明对任意大的 \(U,k\)，右端的“窗口/尾部项”严格小于极点主项的下界，矛盾。

第 16 章会把 (5.31) 分别用于非实极点和实极点。本章只准备工具。

## 5.11 本章的状态

- **[P]** 核估计 (5.2)–(5.3)、窗口/尾部 (5.6)–(5.10)、尾部参数 (5.11)–(5.14)、导数恒等式 (5.15)、局部有限 (5.6)、二分 (5.7)、Cauchy/极点 (5.24)–(5.27)、指数矛盾 (5.28)–(5.31)。
- **[I]** `PoleData` 的 `iso`/`pole` 字段、`WindowHypU` 的精确量词。
- **[C]** 标准 Gamma 积分、Cauchy 估计、复分析紧性。
- **[F]** 第 16 章还要核对 `d>0`、`d<σ−θ`、`Reρ<σ` 等边界；本章的抽象引理不替代那些逐点检查。
