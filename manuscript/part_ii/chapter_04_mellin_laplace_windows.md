# 第 4 章 Mellin、Laplace 与窗口预备

## 4.1 从 \(y\) 到 \(u=\log y\)

第 3 章的 \(Gm(F,y)\) 是 \(y\) 的函数。Landau 极点排除需要一个复变量的 Laplace 变换，因此令
\[
g(u)=Gm(F,e^u),\qquad u\in\mathbb R.
\tag{4.1}
\]
在 \(y=e^u\) 下，乘法窗口
\[
[Y,Y^{1+\delta}]
\tag{4.2}
\]
变成加法窗口
\[
[\log Y,(1+\delta)\log Y].
\tag{4.3}
\]
若记 \(U=\log Y\)，就是 \([U,(1+\delta)U]\)。这一步只是换元，不改变 \(Gm\) 的值。

## 4.2 平方增长与 Laplace 收敛

由第 3 章的 (3.10)，
\[
|Gm(F,e^u)|\le C_F e^{2u}.
\tag{4.4}
\]
因此对 \(\operatorname{Re}s>2\)，积分
\[
\Phi(s)=\int_0^\infty g(u)e^{-su}\,du
\tag{4.5}
\]
绝对收敛，并在紧集上定义全纯函数。**[P]**

对 \(k\in\mathbb N\)，在积分号下求导：
\[
\Phi^{(k)}(s)
=\int_0^\infty g(u)(-u)^k e^{-su}\,du.
\tag{4.6}
\]
归一化后
\[
\frac{(-1)^k\Phi^{(k)}(s)}{k!}
=\int_0^\infty g(u)\frac{u^k}{k!}e^{-su}\,du.
\tag{4.7}
\]
**[P]** 求导合法性由 (4.4) 的局部控制给出；第 5 章会把它写成核估计。

## 4.3 `PoleData` 的七个字段

`PoleData` 不是“零点表”，而是“Laplace 变换在零点处的极点数据”。它的七个字段是：

1. `meas`：\(g\) 可测；
2. `growth`：\(|g(u)|\le C e^{2u}\)；
3. `laplace`：在 \(\operatorname{Re}s>2\) 上 (4.5) 成立；
4. `pos`：极点集 \(Z\) 满足 \(\operatorname{Re}\rho>0\)；
5. `diff`：\(\Phi\) 在 \(\{\operatorname{Re}s>0\}\setminus Z\) 上解析；
6. `iso`：\(Z\) 在正实部 half-plane 内局部有限/孤立；
7. `pole`：在每个 \(\rho\in Z\)，\(\Phi\) 有简单极点，留数为
\[
c=S\cdot\frac{-1}{\rho(\rho-1)},\qquad
S=\sum_i\frac{a_i}{2}(m_i+m_i')>0.
\tag{4.8}
\]

**[P]** 七个字段的数学含义可以直接从定义写出；**[I]** 具体构造由 `poleData_char`/`poleData_abstract` 完成，第 14 章展开。第 4 章只固定“`PoleData` 是什么”，不证明它对每个族都存在。

## 4.4 两类窗口

### 4.4.1 幂窗口

`WindowHyp(F,θ,δ)` 要求：对每个 \(\eta>0\) 和每个起点 \(Y_0\)，存在 \(Y\ge Y_0\) 以及非负控制函数 \(R\)，使得
\[
Gm(F,y)\le R(y)\qquad y\in[Y,Y^{1+\delta}],
\tag{4.9}
\]
并且
\[
\int_Y^{Y^{1+\delta}}R(y)y^{-\theta-1}\,dy\le Y^\eta.
\tag{4.10}
\]
**[I]** 这是源码 `CharFamily.lean:41-45` 的数学翻译；\(R\) 只要求在窗口上控制 \(Gm\)，不要求在窗口外。

### 4.4.2 对数窗口

`WindowHypU(g,θ,δ)` 要求：对每个 \(\eta>0\) 和每个 \(U_0\)，存在 \(U\ge U_0\) 以及非负 \(R\)，使得
\[
g(u)\le R(u)\qquad u\in[U,(1+\delta)U],
\tag{4.11}
\]
并且
\[
\int_U^{(1+\delta)U}R(u)e^{-\theta u}\,du\le e^{\eta U}.
\tag{4.12}
\]
**[I]** 这是 `LandauZeroFreeCriterion.lean:25-29` 的翻译；\(g(u)=Gm(F,e^u)\)。

## 4.5 从幂上界到幂窗口

若对任意远的 \(Y\) 都有
\[
Gm(F,y)\le C y^\theta,
\tag{4.13}
\]
则取 \(R(y)=|C|y^\theta\)。积分变成
\[
\int_Y^{Y^{1+\delta}}|C|y^\theta y^{-\theta-1}\,dy
=|C|\int_Y^{Y^{1+\delta}}\frac{dy}{y}
=|C|\delta\log Y.
\tag{4.14}
\]
因为 \(\log Y=o(Y^\eta)\)，对足够大的 \(Y\) 有
\[
|C|\delta\log Y\le Y^\eta.
\tag{4.15}
\]
而 (4.13) 的窗口可以取任意远，所以可选到 (4.15) 成立的窗口。故 (4.13) 推出 `WindowHyp(F,θ,δ)`。**[P/C]** 这是 `windowHyp_of_rpow` 的数学内容。

\(C\) 的符号不需要假设：\(R=|C|y^\theta\ge0\)，且 \(Gm\le Cy^\theta\le|C|y^\theta\)。

## 4.6 从幂窗口到对数窗口

令 \(U=\log Y\)，\(y=e^u\)。则 \(u\) 从 \(U\) 到 \((1+\delta)U\) 对应 \(y\) 从 \(Y\) 到 \(Y^{1+\delta}\)。雅可比为
\[
dy=e^u\,du.
\tag{4.16}
\]
于是
\[
R(y)y^{-\theta-1}\,dy
=R(e^u)e^{-\theta u}\,du.
\tag{4.17}
\]
上界 \(Y^\eta=e^{\eta U}\)。因此 `WindowHyp(F,θ,δ)` 推出 `WindowHypU(gm F,θ,δ)`。**[P]** 这是 `windowHypU_of_windowHyp`。

## 4.7 窗口与 `core_gm` 的接口

第 13 章的 `core_gm` 给出
\[
\Lambda.Gm(x)\le x^{1/2+(eD+eL+7)\varepsilon}.
\tag{4.18}
\]
若假定一个零点 \(s_0\) 满足 \(\operatorname{Re}s_0>1/2\)，取
\[
m=\min\left(\operatorname{Re}s_0-\frac12,\frac12\right)>0,
\qquad
\theta=\frac12+\frac m2,
\qquad
c\varepsilon\le\frac m2,
\tag{4.19}
\]
则在窗口上
\[
\Lambda.Gm(x)\le x^{1/2+c\varepsilon}
\le x^{1/2+m/2}=x^\theta.
\tag{4.20}
\]
这就是第 9 章“用假定零点压指数”的算术基础。第 4 章只固定窗口语言；具体的 Landau 矛盾在第 5、16 章。

## 4.8 本章的状态

- **[P]** 换元 (4.1)、(4.16)，Laplace 积分 (4.5)、(4.7)，幂窗口到对数窗口的推导 (4.14)–(4.17)。
- **[I]** `PoleData` 七字段的完整构造、`WindowHyp` 的量词细节、`R` 的可测性要求。
- **[C]** `windowHyp_of_rpow`、`windowHypU_of_windowHyp`、`core_gm` 的源码声明。
- **[F]** 若 `Gm` 的归一化在第 3 章改动，窗口积分核 (4.10) 也必须改；当前两章统一使用 \(y^{-\theta-1}\)。
