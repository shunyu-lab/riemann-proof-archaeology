# 附录 B 长技术估计与公共引理

## B.1 核与尾部

对 \(a>0\)、\(u\ge0\)、\(k\in\mathbb N\)：
\[
\frac{u^k e^{-au}}{k!}\le a^{-k},
\qquad
\int_0^\infty\frac{u^k e^{-au}}{k!}\,du=a^{-(k+1)}.
\tag{B.1}
\]

对 \(0\le l<s\)：
\[
\int_{(0,\infty)\setminus[U,V]}
\frac{u^k e^{-su}}{k!}\,du
\le e^{-lV}(s-l)^{-(k+1)}+e^{lU}(s+l)^{-(k+1)}.
\tag{B.2}
\]

## B.2 尺寸估计

\[
Q\cdot\frac\delta2(G-4X)\le \mathrm{Err}+\frac{2Q}{x},
\tag{B.3}
\]
\[
\mathrm{Err}\le10\,x^{C\varepsilon}Y\,Q,\qquad
Y=x^{1/2+13\varepsilon/8}.
\tag{B.4}
\]

由此
\[
G-4X\le22\,x^{1/2+(C+21/8)\varepsilon}.
\tag{B.5}
\]

再用 \(x^{3\varepsilon/8}\ge26\)：
\[
G-4X\le x^{1/2+(C+3)\varepsilon}.
\tag{B.6}
\]

## B.3 极点局部展开

\[
\Phi(s)=\frac{c}{s-\rho}+h(s),
\tag{B.7}
\]
\[
\frac{(-1)^k}{k!}\frac{d^k}{ds^k}\left(\frac{c}{s-\rho}\right)(z)
=\frac{c}{(z-\rho)^{k+1}}.
\tag{B.8}
\]

Cauchy 余项：
\[
\left\|\frac{\Phi^{(k)}(z)}{k!}\right\|\le\frac{M}{r'^k}.
\tag{B.9}
\]

## B.4 指数矛盾

若 \(0<d<e\)、\(c>0\)，令
\[
L=\log\frac ed>0,\qquad \eta=\frac L2,\qquad U_0=\frac{2|C|}{cL}.
\tag{B.10}
\]
则对 \(U\ge U_0\)、\(k\ge U\)，
\[
\frac{Ce^{\eta U}}{e^k}<\frac{c}{d^k}.
\tag{B.11}
\]
这与极点主项给出的下界方向矛盾。

## B.5 公共引理清单

| 引理 | 用途 | 正文位置 |
|---|---|---|
| `landau_kernel_max` | 核的 \(a^{-k}\) 界 | 第 5.2 节 |
| `kernel_integral` | Gamma 积分 | 第 5.2 节 |
| `landau_window_ineq` | 窗口/尾部拆分 | 第 5.3–5.4 节 |
| `landau_finite` | 局部有限零点集 | 第 5.6 节 |
| `landau_dichotomy` | 实/非实分支 | 第 5.7 节 |
| `landau_nearest` | 最近极点唯一 | 第 5.8 节 |
| `landau_cauchy` | 解析余项 | 第 5.9 节 |
| `landau_growth_contra` | 指数矛盾 | 第 5.10 节 |
| `proposition_size_bound` | 尺寸幂次 | 第 12 章 |
| `windowHyp_of_rpow` | 幂上界→幂窗口 | 第 4.5 节 |
| `windowHypU_of_windowHyp` | 幂窗口→对数窗口 | 第 4.6 节 |

以上引理均按固定源码的声明/证明体重建，未做本机 kernel replay。
