# 第 14 章　`PoleData` 七字段构造

## 14.1 本章的范围与输出

本章把一个有限特征族的零点数据装成一个 Laplace 变换的极点结构。输入是一个 `CharFamily`

\[
F=(\iota,N_i,\chi_i,a_i)_{i\in\iota},
\]

其中 \(\iota\) 有限，\(N_i\ge 1\)，\(\chi_i\) 是模 \(N_i\) 的 Dirichlet 特征，\(a_i>0\)，并且每个 \(i\) 满足

\[
N_i=1\quad\text{或}\quad \chi_i\ne 1.
\]

这个条件只排除“非模 1 的主特征”这种不合法的组合，不涉及零点位置。输出是第 16 章要使用的 `PoleData`。

**定理 14.1（`PoleData` 构造）.** 对每个上述 `CharFamily F`，存在复函数 \(\Phi\)，使

\[
\operatorname{PoleData}(\operatorname{gm}F,\Phi,\operatorname{zeroSet}F)
\]

成立。这里 `PoleData` 的七条字段将在 14.3 节逐条写出。

本章的证明只使用 Dirichlet L 函数的解析性质、Euler 积、`Re s\ge 1` 的经典非零性，以及标准复分析的零点阶与 Cauchy 型估计。它不使用 `WindowHyp`、`WindowHypU`、`EAtH` 或 `CoreAtH`，因此不依赖最终路径的账单构造层；它也不证明最终 `EveryCharacter` 在 \(\chi=1,s=1\) 的例外。

主特征的处理需要单独说明。\(\zeta\) 在 \(s=1\) 有极点，不能直接把 \(\zeta\) 送进“全纯且 \(g(1)\ne0\)”的抽象构造。源证明改用

\[
g(s)=
\begin{cases}
(s-1)\zeta(s),&s\ne1,\\
1,&s=1,
\end{cases}
\]

它在 \(s=1\) 被填成 \(1\)，从而成为全纯函数。

## 14.2 特征族、`Gchi`、`Gm` 与 `zeroSet`

### 定义 14.2（Chebyshev 型斜坡）

对复值函数 \(f:\mathbb N\to\mathbb C\) 和实数 \(y\)，令

\[
\operatorname{ramp}(f,y)
=\sum_{1\le n\le\lfloor y\rfloor}
\Lambda(n)f(n)\max\left(\frac yn-1,0\right),
\]

其中 \(\Lambda\) 是 von Mangoldt 函数。这个和是有限的；当 \(y<1\) 时为空和。

### 定义 14.3（单个特征的 `Gchi`）

设 \(\chi\) 是模 \(N\) 的 Dirichlet 特征。若 \(\chi=1\)（此时 \(N=1\)），定义

\[
G_\chi(y)=\operatorname{ramp}(\chi,y)-y\log y+(1+\gamma)y,
\]

其中 \(\gamma\) 是 Euler–Mascheroni 常数。若 \(\chi\ne1\)，定义

\[
G_\chi(y)=\operatorname{ramp}(\chi,y)
+y\,\frac{L'}{L}(\chi,1).
\]

主特征分支含 \(\log y\)，并承担 \(\zeta\) 在 \(1\) 的极点修正；非主特征分支使用全纯的 \(L(\chi,\cdot)\) 在 \(1\) 的对数导数。

### 定义 14.4（`Gm`、`gm` 与 `zeroSet`）

对 `CharFamily F`，令

\[
\operatorname{Gm}(F,y)=\sum_{i\in\iota}a_i\operatorname{Re}G_{\chi_i}(y),
\qquad
\operatorname{gm}(F,u)=\operatorname{Gm}(F,e^u).
\]

令

\[
\operatorname{zeroSet}(F)
=\left\{\rho\in\mathbb C:
\operatorname{Re}\rho>0,\ \exists i\in\iota,\ 
L(\chi_i,\rho)=0\ \text{或}\ L(\chi_i,\overline\rho)=0
\right\}.
\]

这里 \(L(\chi,\cdot)\) 是 Dirichlet L 函数；主特征的 \(L\) 在 \(1\) 的极点不在 `zeroSet` 的定义中使用，只通过下面的修正函数进入 \(\Phi\)。

### 引理 14.5（逆特征与共轭）

对每个 \(i\)，\(\chi_i^{-1}\) 也满足 \(N_i=1\) 或 \(\chi_i^{-1}\ne1\)。并且

\[
L(\chi_i^{-1},\rho)=0
\iff
L(\chi_i,\overline\rho)=0.
\]

证明：第一句来自 `CharFamily.adm` 对逆特征的封闭性：若 \(N_i\ne1\)，则 \(\chi_i\ne1\)，故 \(\chi_i^{-1}\ne1\)。第二句是 Dirichlet L 函数的共轭恒等式

\[
L(\chi^{-1},\overline s)=\overline{L(\chi,s)}
\]

在 \(s=\overline\rho\) 处的重写。它不是零点位置定理，也不移动实部。证毕。

## 14.3 `PoleData` 的七条字段

### 定义 14.6（`PoleData`）

设 \(g:\mathbb R\to\mathbb R\)，\(\Phi:\mathbb C\to\mathbb C\)，\(Z\subset\mathbb C\)。称三元组 \((g,\Phi,Z)\) 满足 `PoleData`，如果以下七条同时成立：

1. **可测性（`meas`）**：\(g\) 是 Borel 可测函数。
2. **平方增长（`growth`）**：存在实数 \(C\)，使对所有 \(u\ge0\)，
   \[
   |g(u)|\le C e^{2u}.
   \]
3. **Laplace 表示（`laplace`）**：对所有满足 \(\operatorname{Re}s>2\) 的 \(s\)，
   \[
   \Phi(s)=\int_0^\infty g(u)e^{-su}\,du.
   \]
4. **正实部（`pos`）**：对所有 \(\rho\in Z\)，\(\operatorname{Re}\rho>0\)。
5. **解析性（`diff`）**：\(\Phi\) 在 \(\{s:\operatorname{Re}s>0\}\setminus Z\) 上全纯。
6. **孤立性（`iso`）**：对每个满足 \(\operatorname{Re}z>0\) 的 \(z\)，存在 \(r>0\)，使当 \(0<|w-z|<r\) 时 \(w\notin Z\)。
7. **简单极点与留数（`pole`）**：对每个 \(\rho\in Z\)，存在 \(c\in\mathbb C\setminus\{0\}\)，使
   \[
   \rho\in\mathbb R\Longrightarrow 0<\operatorname{Re}c,\ \operatorname{Im}c=0,
   \]
   并且存在在 \(\rho\) 全纯的 \(h\)，使在 \(\rho\) 的去心邻域内
   \[
   \Phi(s)=\frac{c}{s-\rho}+h(s).
   \]

第 1、2 条把 \(g\) 变成可积输入；第 3 条绑定 \(\Phi\) 与 \(g\)；第 4 条限制极点在右半平面；第 5、6 条支撑 Cauchy 估计与有限性；第 7 条给出留数和两支极点论证。

## 14.4 可测性与平方增长

### 引理 14.7（`Gchi` 可测）

对每个模 \(N\ge1\) 的 Dirichlet 特征 \(\chi\)，函数 \(y\mapsto G_\chi(y)\) 是 Borel 可测的。

证明：固定 \(y\) 时，\(\operatorname{ramp}(\chi,y)\) 是有限和。把实轴按区间 \([k,k+1)\)（\(k\in\mathbb Z\)）分割；在每个区间上 \(\lfloor y\rfloor=k\)，于是该和是有限个连续函数 \(y\mapsto \max(y/n-1,0)\) 的线性组合，因而连续。可数多个区间上的 Borel 可测函数拼接仍可测。主特征分支的 \(-y\log y\) 在 \(y>0\) 连续，\(y=0\) 是单点；非主特征分支的线性项也连续。有限和与常数倍保持可测性。证毕。

### 引理 14.8（`Gchi` 的平方增长）

对每个 \(\chi\)，存在常数 \(C_\chi\ge0\)，使对所有 \(y\ge1\)，

\[
|G_\chi(y)|\le C_\chi y^2.
\]

证明：对 \(\operatorname{ramp}\)，由 \(\Lambda(n)\le n\)（\(n\ge1\)）和 \(\max(y/n-1,0)\le y/n\)，每项不超过 \(y\)。项数不超过 \(y+1\)，故

\[
|\operatorname{ramp}(\chi,y)|\le y(y+1)\le2y^2.
\]

若 \(\chi\ne1\)，线性项为 \(y\,L'/L(\chi,1)\)，其模不超过 \(|L'/L(\chi,1)|y^2\)（因为 \(y\ge1\)，\(y\le y^2\)）。取

\[
C_\chi=2+\left|\frac{L'}{L}(\chi,1)\right|.
\]

若 \(\chi=1\)，余项为 \(-y\log y+(1+\gamma)y\)。由 \(\log y\le y\)（\(y\ge1\)），

\[
|{-y\log y+(1+\gamma)y}|
\le y^2+(1+|\gamma|)y
\le(2+|\gamma|)y^2.
\]

取 \(C_\chi=2+2+|\gamma|\) 即可。证毕。

于是对 `CharFamily F`，

\[
|\operatorname{gm}(F,u)|
\le\left(\sum_i a_iC_{\chi_i}\right)e^{2u},
\qquad u\ge0,
\]

因为 \(e^u\ge1\)。可取 \(C_0=\sum_i a_iC_{\chi_i}\ge0\)。这给出 `growth`；与引理 14.7 合并，`gm F` 可测。注意这个 \(e^{2u}\) 只是打开 \(\operatorname{Re}s>2\) 的积分，不是第 13 章 `core_gm` 的半次幂窗口界。

## 14.5 Laplace 表示

本节把 \(\Phi\) 与 `gm F` 的 Laplace 变换对齐。先处理单个特征，再按权重相加。

### 引理 14.9（斜坡的 Mellin 积分）

设 \(f:\mathbb N\to\mathbb C\)，\(\operatorname{Re}s>2\)。则

\[
\int_1^\infty \operatorname{ramp}(f,y)y^{-s-1}\,dy
=\frac{1}{s(s-1)}\sum_{n\ge1}\Lambda(n)f(n)n^{-s},
\]

右端在给定半平面内绝对收敛。

证明：对单项

\[
\int_n^\infty \max\left(\frac yn-1,0\right)y^{-s-1}\,dy
=\frac1{n^s\,s(s-1)}.
\]

这里用到 \(\max(y/n-1,0)\) 在 \(y=n\) 处为零，且 \(\operatorname{Re}s>2\) 使边界项和积分绝对收敛。由于

\[
\sum_n \Lambda(n)|f(n)|n^{-\operatorname{Re}s}
\]

在 \(\operatorname{Re}s>2\) 时收敛，交换和与积分合法。证毕。

### 引理 14.10（非主特征的 Mellin 变换）

设 \(\chi\ne1\)，\(\operatorname{Re}s>2\)。则

\[
\int_1^\infty G_\chi(y)y^{-s-1}\,dy
=
-\frac{\dfrac{L'}{L}(\chi,s)-s\dfrac{L'}{L}(\chi,1)}{s(s-1)}.
\]

证明：由 Dirichlet L 函数的对数导数展开

\[
-\frac{L'}{L}(\chi,s)=\sum_{n\ge1}\Lambda(n)\chi(n)n^{-s},
\qquad \operatorname{Re}s>1,
\]

以及引理 14.9，

\[
\int_1^\infty \operatorname{ramp}(\chi,y)y^{-s-1}\,dy
=-\frac{L'/L(\chi,s)}{s(s-1)}.
\]

线性项满足

\[
\int_1^\infty y\,\frac{L'}{L}(\chi,1)y^{-s-1}\,dy
=\frac{L'/L(\chi,1)}{s-1}.
\]

合并两项，得到

\[
-\frac{L'/L(\chi,s)}{s(s-1)}
+\frac{L'/L(\chi,1)}{s-1}
=
-\frac{L'/L(\chi,s)-sL'/L(\chi,1)}{s(s-1)}.
\]

证毕。

### 引理 14.11（主特征的 Mellin 变换）

设 \(\chi=1\)（模 \(1\)），\(\operatorname{Re}s>2\)。则

\[
\int_1^\infty G_1(y)y^{-s-1}\,dy
=
-\frac{\dfrac{\zeta'}{\zeta}(s)+\dfrac1{s-1}+1-(1+\gamma)s}{s(s-1)}.
\]

证明：由引理 14.9（取 \(f=1\)）和 \(\zeta'/\zeta\) 的 Dirichlet 级数，

\[
\int_1^\infty \operatorname{ramp}(1,y)y^{-s-1}\,dy
=-\frac{\zeta'/\zeta(s)}{s(s-1)}.
\]

另一方面，

\[
\int_1^\infty (-y\log y)y^{-s-1}\,dy
=-\frac1{(s-1)^2},
\qquad
\int_1^\infty (1+\gamma)y\,y^{-s-1}\,dy
=\frac{1+\gamma}{s-1}.
\]

三项相加，并与右端通分。把

\[
-\frac1{(s-1)^2}
+\frac{1+\gamma}{s-1}
=
-\frac1{s(s-1)^2}
-\frac1{s(s-1)}
+\frac{1+\gamma}{s-1}
\]

代回，即得到括号中的 \(1/(s-1)+1-(1+\gamma)s\)。证毕。

### 引理 14.12（抽象 `poleData` 构造）

设 \(g:\mathbb C\to\mathbb C\) 全纯，\(g(1)\ne0\)，\(k\in\mathbb C\)。为避免与 Dirichlet 模数 \(N\) 混淆，记

\[
c=\frac{g'(1)}{g(1)},\qquad
Q(s)=\frac{g'(s)}{g(s)}-sc+k(1-s).
\]

则 \(Q(1)=0\)。函数 \(\Phi\) 在 \(s\ne0,1\) 时由

\[
\Phi(s)=-\frac{Q(s)}{s(s-1)}
\]

给出，并在 \(s=1\) 取连续延拓 \(\Phi(1)=-Q'(1)\)。它满足：

1. 对 \(s\ne0,1\)，
   \[
   \Phi(s)=-\frac{g'(s)/g(s)-s g'(1)/g(1)+k(1-s)}{s(s-1)}.
   \]
2. 在 \(g(s)\ne0\) 且 \(s\ne0\) 的点解析；特别是在 \(s=1\) 处，上述延拓解析。
3. 若 \(\rho\ne0\)、\(g(\rho)=0\)，则存在 \(m\in\mathbb N\)、在 \(\rho\) 全纯的 \(h\)，使
   \[
   \Phi(s)=\frac{m(-1/[\rho(\rho-1)])}{s-\rho}+h(s)
   \]
   在去心邻域内成立；\(m\) 是 \(g\) 在 \(\rho\) 的零点阶。
4. 对每个 \(z\)，存在 \(z\) 的某个去心邻域，使其中 \(g(w)\ne0\)。

证明：\(Q(1)=0\) 直接由定义。由于 \(Q\) 在 \(1\) 解析且 \(Q(1)=0\)，\(Q(s)/(s-1)\) 在 \(s=1\) 有可去奇异性，连续延拓值正是 \(Q'(1)\)；而 \(s=0\) 不属于本章的正实部区域。对 \(g(\rho)=0\)，写 \(g(s)=(s-\rho)^m u(s)\)，\(u(\rho)\ne0\)，则

\[
\frac{g'(s)}{g(s)}=\frac{m}{s-\rho}+\frac{u'(s)}{u(s)}.
\]

乘以 \(-1/[s(s-1)]\)，在 \(s=\rho\) 的常数因子为 \(-1/[\rho(\rho-1)]\)，得到所述主部。最后，若 \(g\) 的零点在某个 \(z\) 的任意去心邻域中都出现，则零点在 \(z\) 处聚积；全纯函数的恒等定理迫使 \(g\) 在全平面恒为零，与 \(g(1)\ne0\) 矛盾。因此第 4 条成立。证毕。

\(s=1\) 的可去奇异性由 \(Q(1)=0\) 给出；线性项按 \(c=g'(1)/g(1)\) 抵消，不是因为 \(g'(1)=0\)。

### 引理 14.13（单个特征的 `poleData_char`）

设 \(\chi\) 是模 \(N\) 的特征，且 \(N=1\) 或 \(\chi\ne1\)。则存在 \(\Phi_\chi\)，使：

1. 对 \(\operatorname{Re}s>2\)，\(\Phi_\chi(s)=\int_1^\infty G_\chi(y)y^{-s-1}dy\)。
2. 在 \(L(\chi,s)\ne0\) 且 \(s\ne0\) 处解析。
3. 在 \(L(\chi,\rho)=0\) 的 \(\rho\ne0\) 处，有零点阶 \(m\) 和全纯 \(h\)，使
   \[
   \Phi_\chi(s)=\frac{m(-1/[\rho(\rho-1)])}{s-\rho}+h(s).
   \]

证明：非主特征时取 \(g=L(\chi,\cdot)\)、\(k=0\)。它全纯，且 \(L(\chi,1)\ne0\)。由引理 14.10，引理 14.12 的 \(\Phi\) 的积分式正是 \(G_\chi\) 的 Mellin 变换。

主特征时取 \(g\) 为 14.1 节的分段函数、\(k=1\)。它全纯，\(g(1)=1\)，且 \(g'(1)=\gamma\)。由引理 14.11，引理 14.12 的 \(\Phi\) 与 \(G_1\) 的 Mellin 变换一致。证毕。

### 命题 14.14（族的 Laplace 表示）

对 `CharFamily F`，定义

\[
\Phi(s)=\sum_i\frac{a_i}{2}\left(\Phi_{\chi_i}(s)+\Phi_{\chi_i^{-1}}(s)\right).
\]

则对 \(\operatorname{Re}s>2\)，

\[
\Phi(s)=\int_0^\infty \operatorname{gm}(F,u)e^{-su}\,du.
\]

证明：由 `Gchi` 的共轭恒等式

\[
\overline{G_\chi(y)}=G_{\chi^{-1}}(y),
\]

有

\[
\operatorname{Re}G_\chi(y)=\frac{G_\chi(y)+G_{\chi^{-1}}(y)}2.
\]

于是

\[
\operatorname{gm}(F,u)
=\sum_i\frac{a_i}{2}\left(G_{\chi_i}(e^u)+G_{\chi_i^{-1}}(e^u)\right).
\]

每个 \(G_{\chi_i}\) 和 \(G_{\chi_i^{-1}}\) 在 \(u\ge0\) 由平方增长控制，故可积。令 \(y=e^u\)，则 \(du=dy/y\) 且 \(\operatorname{gm}(F,u)=\operatorname{Gm}(F,y)\)，所以
\[
\int_0^\infty \operatorname{gm}(F,u)e^{-su}\,du
=\int_1^\infty \operatorname{Gm}(F,y)y^{-s-1}\,dy.
\]
逐项积分并用引理 14.13 的 Mellin 等式，得到所述结果。证毕。

## 14.6 七字段的逐项验证

现在验证定义 14.6 的每一条。

### 14.6.1 `meas`

由引理 14.7，每个 \(u\mapsto G_{\chi_i}(e^u)\) 可测；取实部、乘以常数 \(a_i\)、有限和，仍可测。故 `gm F` 可测。

### 14.6.2 `growth`

由引理 14.8 和 \(e^u\ge1\)，

\[
|\operatorname{gm}(F,u)|
\le C_0e^{2u},
\qquad C_0=\sum_i a_iC_{\chi_i}.
\]

这是 `growth`。

### 14.6.3 `laplace`

由命题 14.14，\(\Phi\) 在 \(\operatorname{Re}s>2\) 等于 `gm F` 的 Laplace 变换。

### 14.6.4 `pos`

`zeroSet` 的定义第一项就是 \(\operatorname{Re}\rho>0\)，所以 `pos` 是定义展开，不是零自由定理。

### 14.6.5 `diff`

设 \(s\) 满足 \(\operatorname{Re}s>0\) 且 \(s\notin Z\)。对每个 \(i\)，若 \(L(\chi_i,s)=0\)，则 \(s\in Z\)；若 \(L(\chi_i^{-1},s)=0\)，则由引理 14.5，\(L(\chi_i,\overline s)=0\)，而 \(\operatorname{Re}\overline s=\operatorname{Re}s>0\)，也推出 \(s\in Z\)。因此两个 L 函数都不为零。由引理 14.13，\(\Phi_{\chi_i}\) 与 \(\Phi_{\chi_i^{-1}}\) 在 \(s\) 解析；有限和解析。故 `diff` 成立。

### 14.6.6 `iso`

设 \(\operatorname{Re}z>0\)。对每个 \(\chi\)，令 \(g_\chi=L(\chi,\cdot)\)（非主特征）或 \(g_\chi(s)=(s-1)\zeta(s)\) 并在 \(1\) 填成 \(1\)（主特征）。两种情形都有 \(g_\chi\) 全纯且不恒为零：非主特征用 \(L(\chi,1)\ne0\)，主特征用 \(g_\chi(1)=1\)。由引理 14.12 第 4 条，\(g_\chi\) 在 \(z\) 的某个去心邻域内没有零点；在 \(z\ne1\) 时，这与 \(L(\chi,\cdot)\) 在该去心邻域内没有零点相同，而在 \(z=1\) 时，主特征的 \(g_\chi(1)=1\) 直接给出同样的无零点邻域。对有限的 \(\chi_i\) 与 \(\chi_i^{-1}\) 取这些邻域的交，仍是一个去心邻域；其中不可能出现 `zeroSet` 的点。故 `iso` 成立。

### 14.6.7 `pole`

设 \(\rho\in Z\)。取 \(i_0\) 使 \(L(\chi_{i_0},\rho)=0\) 或 \(L(\chi_{i_0},\overline\rho)=0\)。若第二种，用引理 14.5 换成 \(L(\chi_{i_0}^{-1},\rho)=0\)。对每个 \(i\)，令 \(m_{1,i}\) 为 \(L(\chi_i,\cdot)\) 在 \(\rho\) 的零点阶，\(m_{2,i}\) 为 \(L(\chi_i^{-1},\cdot)\) 在 \(\rho\) 的零点阶；若不为零则阶为 \(0\)。至少 \(m_{1,i_0}\) 或 \(m_{2,i_0}\) 为正。令

\[
S=\sum_i\frac{a_i}{2}(m_{1,i}+m_{2,i})>0,\qquad
c=S\,\frac{-1}{\rho(\rho-1)}.
\]

由引理 14.13，两个单特征的主部系数分别是

\[
m_{1,i}\frac{-1}{\rho(\rho-1)},\qquad
m_{2,i}\frac{-1}{\rho(\rho-1)}.
\]

按 \(a_i/2\) 相加，恰好得到 \(c/(s-\rho)\)，其余项相加为全纯 \(h\)，故 `pole` 的展开成立。还需验证 \(c\ne0\)：由 `pos` 得 \(\rho>0\)，所以 \(\rho\ne0\)。若 \(\rho=1\)，则 `Re s>=1` 的经典非零性给出 \(L(\chi_i,1)\ne0\) 与 \(L(\chi_i^{-1},1)\ne0\)（主特征在 \(1\) 处是极点，也不是零点），与 \(\rho\in Z\) 矛盾。因此 \(\rho\ne1\)，结合 \(S>0\) 得 \(c\ne0\)。

最后验证实极点的正性。设 \(\rho\in Z\) 为实数。由 `pos`，\(\rho>0\)。若 \(\rho\ge1\)，则对每个 \(i\)，`Re s>=1` 的经典非零性给出 \(L(\chi_i,\rho)\ne0\) 与 \(L(\chi_i^{-1},\rho)\ne0\)，与 \(\rho\in Z\) 矛盾。因此 \(0<\rho<1\)，从而

\[
\rho(\rho-1)<0,\qquad
\frac{-1}{\rho(\rho-1)}>0.
\]

于是 \(c=S(-1/[\rho(\rho-1)])\) 是正实数。这个正性只用 `Re s>=1` 的经典非零性，不用 `landau_window`，也不把实数极点以外的情况套上正留数。

## 14.7 定理 14.1 的装配

把 14.6 节七条合并：取命题 14.14 的 \(\Phi\)，则

\[
(\operatorname{gm}F,\Phi,\operatorname{zeroSet}F)
\]

满足 `PoleData`。这就证明了定理 14.1。

七字段与第 16 章用途的对应如下：

| 字段 | 数学内容 | 在第 16 章的作用 | 来源/状态 |
|---|---|---|---|
| `meas` | `gm F` Borel 可测 | 定义 Laplace 积分 | `measurableGchi`；已重建 |
| `growth` | \(\lvert gm\rvert\le C_0e^{2u}\) | 打开 `Re s>2` 的积分与窗外尾界 | `GchiGrowth`；已重建 |
| `laplace` | \(\Phi\) 是 `gm` 的 Laplace 变换 | 定义 \(I_k\)、积分下求导 | `poleData_char`/Mellin 模块；已重建 |
| `pos` | \(Z\) 只在右半平面 | 保证 \(\rho\ne0\)，进入极点论证 | `zeroSet` 定义；定义展开 |
| `diff` | \(\Phi\) 在 \(\{Re>0\}\setminus Z\) 全纯 | Cauchy 估计与主项展开 | `poleData_char`/共轭；已重建 |
| `iso` | \(Z\) 在右半平面局部孤立 | 有限性、最近极点唯一性 | `poleData_abstract` 的非局部零性；已重建 |
| `pole` | 简单极点、阶数、正实留数 | 下界 \(c/d^{k+1}\) 与 N/R 分支 | `LogDerivLocal`/`CharFamilyLFunctionNeZeroOfOneLeRe`；已重建 |

这里的“已重建”是源码级数学重构，不是本地 kernel 重跑。七个字段的深层模块来源和行号见 `chapter_14_source_traceability.md`。

## 14.8 主特征、零点阶与两个需要区分的对象

主特征的处理有三层，不能压成一句“用 \(\zeta\)”：

1. **解析修正**：\(\zeta\) 在 \(1\) 有极点，故定义 \(g=(s-1)\zeta\) 并在 \(1\) 填成 \(1\)。这使 \(g\) 全纯、\(g(1)=1\)，并使 \(\Phi\) 在 \(1\) 没有极点。它不把 \(\zeta\) 在 \(1\) 的极点当成零点。
2. **零点阶**：若 \(\rho\ne1\) 是 \(\zeta\) 的零点，\(g\) 与 \(\zeta\) 在 \(\rho\) 的零点阶相同。\(m\) 保留在 `PoleData.pole` 的留数中；本章没有把重零点改成一阶零点。
3. **最终例外**：`PoleData` 只描述 \(\Phi\) 的极点；最终 `EveryCharacter` 的 \(\chi=1,s=1\) 例外仍由第 19 章保留。第 14 章不把 \(s=1\) 的最终例外消掉，也不把 `ZeroFree` 在 \(1\) 的接口与 \(\Phi\) 的解析性混为一谈。

非主特征的 \(G_\chi\) 的线性项是 \(yL'/L(\chi,1)\)，不是 \(y\log y\)。

## 14.9 本章没有证明的内容

- 没有证明 `CharFamily F` 的最终来源；若 \(F\) 来自 `level_family`，`Gm(F,y)=\Lambda.Gm(y)` 的等式属于第 15 章和第 13 章的接口。本章的 `poleData` 对任意 `CharFamily` 成立，不依赖 `EAtH`/`CoreAtH`。
- 没有证明 O1/O2；`PoleData` 的构造不使用窗口账单。
- 没有给出“所有 L 函数在 \(\operatorname{Re}s\ge1\) 非零”的完整证明；本章把它作为经典的 `Re s>=1` 非零性输入，只用于实极点的正留数。
- 没有处理 `TieLocal` 的秩、对偶测度和分歧；那属于第 8/11 章的窗口账单，不是本章的 `PoleData` 字段。
- 没有本地重跑 Lean；所有“已重建”均指源码阅读和数学改写。

第 16 章直接使用本章的 \(g,\Phi,Z\)；接口核对见 `chapter_16_interface_check.md`。
