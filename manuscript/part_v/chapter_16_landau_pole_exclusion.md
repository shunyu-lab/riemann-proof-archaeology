# 第 16 章　Landau 极点排除

## 16.1 本章的范围

本章证明窗口化 Laplace 变换的极点排除定理。它是最终证明中“窗口上界如何排除右半平面极点”的核心解析步骤。

本章只讨论一个抽象函数 \(g\)、它的 Laplace 变换 \(\Phi\) 和极点集 \(Z\)。特征族、窗口账单和 \(core\_gm\) 的责任在上一部分；本章把它们的输出作为明确的数学输入，不把输入条件改写成已证结论。

本章证明一个窗口化版本；它不复述经典 Landau 定理，也不把某条外部定理作为黑箱直接代入。证明中使用的 Gamma 积分与 Cauchy 系数估计属于标准复分析事实，书目记录见来源追踪文件。

本章的结论是
\[
\rho\in Z\quad\Longrightarrow\quad \operatorname{Re}\rho\le \theta .
\]
它不是严格不等式。实部恰好等于 \(\theta\) 的极点不在排除范围内。

本章使用两个上游对象：

- `PoleData`：把 \(g,\Phi,Z\) 的解析性质打包；
- `WindowHypU`：给出任意远窗口上的正包络控制。

这两个对象在全局证明中的来源分别属于 Part IV 的窗口账单和 Part IV–V 的换元。O1（`EAtH`/`CoreAtH`/`ChainTied` 的账单来源）和 O2（`VWinAt`/`HostExW`/theta 接口）不在本章解决；它们对本章的影响只到“这两个对象是否真的可由上游数据构造”。本章只证明：**只要 `PoleData` 和 `WindowHypU` 成立，极点排除成立。**

## 16.2 输入条件

本章固定

\[
g:\mathbb R\to\mathbb R,\qquad \Phi:\mathbb C\to\mathbb C,\qquad Z\subset\mathbb C,
\]

并固定实数 \(0<\theta<1\) 和 \(\delta>0\)。

### 定义 16.1（`PoleData` 的数学内容）

称三元组 \((g,\Phi,Z)\) 满足 `PoleData`，如果：

1. **可测性**：\(g\) 在 \(\mathbb R\) 上可测。
2. **指数增长**：存在实数 \(C_0\ge 0\)，使
   \[
   |g(u)|\le C_0 e^{2u}\qquad(u\ge 0).
   \]
3. **Laplace 表示**：对 \(\operatorname{Re}s>2\)，
   \[
   \Phi(s)=\int_0^\infty g(u)e^{-su}\,du.
   \]
4. **正实部**：每个 \(\rho\in Z\) 满足 \(\operatorname{Re}\rho>0\)。
5. **解析性**：\(\Phi\) 在
   \[
   \{s:\operatorname{Re}s>0\}\setminus Z
   \]
   上全纯。
6. **孤立性**：对每个 \(\operatorname{Re}z>0\)，存在 \(r>0\)，使
   \[
   0<|w-z|<r\quad\Longrightarrow\quad w\notin Z.
   \]
   也就是说，去心邻域中不含 \(Z\) 的点；若 \(z\in Z\)，被排除的中心 \(z\) 本身不受这条结论约束。
7. **简单极点与留数**：对每个 \(\rho\in Z\)，存在 \(c\in\mathbb C\setminus\{0\}\) 和在 \(\rho\) 全纯的函数 \(h\)，使在 \(\rho\) 的某个去心邻域内
   \[
   \Phi(s)=\frac{c}{s-\rho}+h(s).
   \]
   若 \(\rho\) 为实数，则还要求
   \[
   c>0,\qquad c\in\mathbb R.
   \]

第 2 条是固定的增长指数 \(2\)，不是任意指数。第 3 条的初始收敛半平面是 \(\operatorname{Re}s>2\)。第 7 条只允许一阶极点；留数的正性只在实极点分支使用。

### 定义 16.2（`WindowHypU` 的数学内容）

称 \((g,\theta,\delta)\) 满足 `WindowHypU`，如果对每个 \(\eta>0\) 和每个实数 \(U_0\)，存在 \(U\ge U_0\) 以及函数 \(R:\mathbb R\to\mathbb R\)，使：

1. \(u\mapsto R(u)e^{-\theta u}\) 在闭区间
   \[
   I_U:=[U,(1+\delta)U]
   \]
   上可积；
2. 在 \(I_U\) 上 \(R(u)\ge 0\)；
3. 在 \(I_U\) 上 \(g(u)\le R(u)\)；
4. 窗口积分满足
   \[
   \int_U^{(1+\delta)U}R(u)e^{-\theta u}\,du\le e^{\eta U}.
   \]

量词顺序必须保留：

\[
\forall \eta>0\;\forall U_0\in\mathbb R\;\exists U\ge U_0\;\exists R.
\]

先给定 \(\eta\) 和 \(U_0\)，再选择 \(U\) 与 \(R\)。\(R\) 可以依赖窗口，也可以依赖 \(\eta\) 和 \(U_0\)。窗口外没有 \(g\le R\) 的要求；包络只在 \(I_U\) 上控制 \(g\)。

### 定理 16.3（窗口化 Landau 极点排除）

设 \((g,\Phi,Z)\) 满足 `PoleData`，\((g,\theta,\delta)\) 满足 `WindowHypU`，且 \(0<\theta<1\)。则
\[
\forall \rho\in Z,\qquad \operatorname{Re}\rho\le\theta.
\]
因此 \(\Phi\) 在开半平面
\[
\{s:\operatorname{Re}s>\theta\}
\]
上全纯。

证明分五段：

1. 建立导数 \(I_k\) 的窗口上界；
2. 排除 \(\operatorname{Re}\rho>2\) 的极点；
3. 用几何二分把任意候选极点分成“非实最近极点”与“唯一实极点”两支；
4. 对两支分别用极点主项与窗口上界作指数比较；
5. 合并矛盾并得到结论。

## 16.3 记号与预备事实

对 \(k\in\mathbb N\)、\(a>0\)、\(u\ge0\)，令
\[
w_{k,a}(u)=\frac{u^k e^{-au}}{k!}.
\]

对 \(\operatorname{Re}s>2\)，令
\[
I_k(s)=\int_0^\infty g(u)\frac{u^k}{k!}e^{-su}\,du.
\]

积分存在性由 `PoleData` 的增长条件保证：当 \(\operatorname{Re}s>2\) 时，
\[
\int_0^\infty \frac{|g(u)|u^k}{k!}e^{-\operatorname{Re}(s)u}\,du
\le \frac{C_0}{k!}\int_0^\infty u^k e^{-(\operatorname{Re}(s)-2)u}\,du<\infty.
\]
下一小节会把它与 \(\Phi^{(k)}\) 联系起来。

### 引理 16.4（阶乘界）

若 \(a>0\)、\(u\ge0\)，则
\[
w_{k,a}(u)\le a^{-k}.
\]

证明：由 \((au)^k/k!\le e^{au}\) 得
\[
\frac{u^k e^{-au}}{k!}\le a^{-k}.
\]
证毕。

### 引理 16.5（Gamma 积分）

若 \(a>0\)，则
\[
\int_0^\infty w_{k,a}(u)\,du=a^{-(k+1)}.
\]

证明：作替换 \(t=au\)，利用
\[
\int_0^\infty t^k e^{-t}\,dt=k!
\]
即可。端点 \(u=0\) 不影响积分。证毕。

### 引理 16.6（积分下求导）

在 \(\operatorname{Re}s>2\) 上，
\[
\Phi^{(k)}(s)=\int_0^\infty g(u)(-u)^k e^{-su}\,du,
\]
从而
\[
I_k(s)=\frac{(-1)^k\Phi^{(k)}(s)}{k!}.
\]

证明：固定 \(s\) 且 \(\sigma_0=\operatorname{Re}s>2\)，取
\[
r_s=\frac{\sigma_0-2}{2}>0.
\]
在圆盘 \(|z-s|<r_s\) 内，\(\operatorname{Re}z\ge 2+r_s\)。对 \(u>0\)，
\[
|g(u)(-u)^k e^{-zu}|
\le C_0u^ke^{-(2+r_s)u}.
\]
右端在 \((0,\infty)\) 上可积。对 \(z\) 求导只会把 \((-u)^k\) 换成 \((-u)^{k+1}\)，而控制函数仍为
\[
C_0u^{k+1}e^{-(2+r_s)u},
\]
它与 \(z\) 无关且可积。因此可在积分号下求复导数。对 \(k\) 归纳，得到第一式。再由 \((-1)^k/k!\) 的定义得到第二式。这里使用了 `PoleData` 的 Laplace 表示：在 \(\operatorname{Re}s>2\) 的一个邻域内 \(\Phi\) 与该积分相等，故导数相等。证毕。

### 引理 16.7（Cauchy 系数估计）

设 \(\Phi\) 在圆盘 \(B(z,r)\) 上全纯。若 \(0<r'<r\)，则存在只依赖 \(\Phi,z,r'\) 的常数 \(M\)，使对每个 \(k\ge0\)，
\[
\left|\frac{\Phi^{(k)}(z)}{k!}\right|\le \frac{M}{r'^k}.
\]

证明：由 Cauchy 积分公式，
\[
\frac{\Phi^{(k)}(z)}{k!}
=\frac{1}{2\pi i}\int_{|\zeta-z|=r'}
\frac{\Phi(\zeta)}{(\zeta-z)^{k+1}}\,d\zeta.
\]
取 \(M\) 为 \(|\Phi|\) 在该圆周上的最大值除以 \(2\pi\)（或取圆周平均的相应上界），即得。证毕。

这里的 \(M\) 不要求显式。它在后续指数比较中先于 \(\eta\) 和 \(U\) 固定，因此存在性足够。

### 引理 16.8（紧圆盘内极点的有限性）

若 \(r<\operatorname{Re}z\)，则
\[
Z\cap \overline B(z,r)
\]
是有限集。

证明：闭圆盘紧且完全落在 \(\{\operatorname{Re}s>0\}\) 内。由 `PoleData` 的孤立性，\(Z\) 中每个点都有去心邻域不含 \(Z\) 的其他点；\(Z\) 在右半平面内没有聚点。紧集上的离散闭集只能有有限多个点。证毕。

## 16.4 导数的窗口上界

本节固定 \(\delta>0\)，先选只依赖 \(\delta\) 的高度 \(\sigma>2\) 和尾常数 \(C_*\)，再证明对任意远窗口有一致的高阶导数上界。

令
\[
\ell=2+\frac6\delta,\qquad
M_\ell=\ell(1+\delta),\qquad
\sigma=M_\ell(2+\ell).
\]
于是
\[
\ell>2,\qquad M_\ell>\ell,\qquad \sigma>2,\qquad \ell<\sigma-2.
\]
再令
\[
C_*=\frac{e}{\sigma-2-\ell}+\frac{1}{\sigma-2+\ell}>0.
\]

### 引理 16.9（窗口外的指数尾）

设 \(U\ge1\)，
\[
k=\left\lceil\left(1+\frac\delta2\right)\sigma U\right\rceil.
\]
则 \(k\ge U\)，并且
\[
\int_{(0,\infty)\setminus[U,(1+\delta)U]}
\frac{u^k e^{-(\sigma-2)u}}{k!}\,du
\le \frac{C_*}{\sigma^k}.
\]

证明：先对一般的 \(s>\ell\) 和 \(U\le V\) 计算补集。对
\(u\in(0,\infty)\setminus[U,V]\)，若 \(u>V\)，则
\[
e^{-su}\le e^{-su+\ell(u-V)};
\]
若 \(u<U\)，则
\[
e^{-su}\le e^{-su+\ell(U-u)}.
\]
两项相加，得到对所有补集点成立的
\[
e^{-su}\le e^{-su+\ell(u-V)}+e^{-su+\ell(U-u)}.
\]
乘上 \(u^k/k!\) 后在补集上积分，并用 Gamma 积分：
\[
\int_{(0,\infty)\setminus[U,V]}w_{k,s}(u)\,du
\le e^{-\ell V}(s-\ell)^{-(k+1)}
+e^{\ell U}(s+\ell)^{-(k+1)}.
\]

现在取 \(s=\sigma-2\)、\(V=(1+\delta)U\)。由构造
\[
(1+\delta/2)\sigma>1
\]
可得 \(k\ge U\)。

记
\[
a_+=\sigma-2-\ell>0,\qquad
a_-=\sigma-2+\ell>0.
\]
右尾为
\[
e^{-\ell V}a_+^{-(k+1)}.
\]
由
\[
\frac{\sigma-a_+}{a_+}=\frac1{M_\ell-1},\qquad
\left(1+\frac\delta2\right)\sigma=M_\ell(M_\ell-1).
\]
第二式不是无条件恒等式。由 \(\ell=2+6/\delta\) 得
\[
\delta\ell=6+2\delta,\qquad
\left(1+\frac\delta2\right)(2+\ell)=\ell(1+\delta)-1=M_\ell-1.
\]
再乘 \(M_\ell\) 并用 \(\sigma=M_\ell(2+\ell)\)，便得到第二式。又由 \(k<(1+\delta/2)\sigma U+1\)，得到
\[
-\ell V+k\frac1{M_\ell-1}<1.
\]
因此
\[
e^{-\ell V}a_+^{-(k+1)}
\le \frac{e}{a_+\sigma^k}.
\]

左尾为
\[
e^{\ell U}a_-^{-(k+1)}.
\]
由
\[
\frac{\sigma-a_-}{a_-}=-\frac{\ell-2}{a_-}
\]
以及 \(k\ge(1+\delta/2)\sigma U\)、\((1+\delta/2)(\ell-2)=\ell+1\)，有
\[
k(\ell-2)\ge(\ell+1)\sigma U.
\]
又由 \(\sigma=\ell(1+\delta)(\ell+2)\) 和 \(\delta\ell=6+2\delta\) 直接计算：
\[
(\ell+1)\sigma-\ell(\sigma-2+\ell)
=\ell(\delta\ell+4+2\delta)>0,
\]
故
\[
\ell U\le k\frac{\ell-2}{a_-},
\]
即
\[
\ell U+k\frac{\sigma-a_-}{a_-}\le0.
\]
于是
\[
e^{\ell U}a_-^{-(k+1)}\le\frac1{a_-\sigma^k}.
\]
两项相加，并注意 \(a_+,a_->1\)，得到
\[
\int_{(0,\infty)\setminus[U,V]}w_{k,\sigma-2}(u)\,du
\le \frac{C_*}{\sigma^k}.
\]
证毕。

### 引理 16.10（同一条 \(g\) 的窗口与补集上界）

在定理 16.3 的条件下，存在只依赖 \(\delta,C_0,\theta\) 的常数
\[
C=2+2C_0C_*
\]
使下述结论成立：对每个 \(\eta>0\)、每个 \(U_0\)，存在 \(U\ge\max(U_0,1)\) 和整数 \(k\ge U\)，使对每个实数 \(\gamma\)，
\[
|I_k(\sigma+i\gamma)|+\operatorname{Re}I_k(\sigma)
\le \frac{C e^{\eta U}}{(\sigma-\theta)^k}.
\]
其中 \(\sigma\) 是第 16.4 节开头由 \(\delta\) 选定的数。

证明：给定 \(\eta>0\) 和 \(U_0\)，对 \(\max(U_0,1)\) 应用 `WindowHypU`，得到 \(U\ge\max(U_0,1)\) 和 \(R\)。取引理 16.9 中的 \(k\)。

令
\[
V=(1+\delta)U,\qquad w(u)=w_{k,\sigma}(u)=\frac{u^k e^{-\sigma u}}{k!}.
\]
在窗口 \(I_U=[U,V]\) 上，
\[
|g(u)|+g(u)\le2R(u),
\]
因为 \(R\ge0\) 且 \(g\le R\)。由阶乘界，
\[
w(u)\le(\sigma-\theta)^{-k}e^{-\theta u}.
\]
因此
\[
\int_U^V(|g|+g)w\,du
\le\frac2{(\sigma-\theta)^k}
\int_U^V R(u)e^{-\theta u}\,du
\le\frac{2e^{\eta U}}{(\sigma-\theta)^k}.
\]

补集上，
\[
|g|+g\le2|g|\le2C_0e^{2u},
\]
所以
\[
\int_{(0,\infty)\setminus[U,V]}(|g|+g)w\,du
\le2C_0\int_{(0,\infty)\setminus[U,V]}
\frac{u^ke^{(2-\sigma)u}}{k!}\,du
\le\frac{2C_0C_*}{\sigma^k}.
\]

对实数 \(\gamma\)，
\[
|I_k(\sigma+i\gamma)|
\le\int_0^\infty|g|w\,du,
\]
而
\[
\operatorname{Re}I_k(\sigma)=\int_0^\infty gw\,du.
\]
因此
\[
|I_k(\sigma+i\gamma)|+\operatorname{Re}I_k(\sigma)
\le\int_0^\infty(|g|+g)w\,du.
\]
把积分拆成窗口和补集，代入上面两段估计：
\[
|I_k(\sigma+i\gamma)|+\operatorname{Re}I_k(\sigma)
\le\frac{2e^{\eta U}}{(\sigma-\theta)^k}
+\frac{2C_0C_*}{\sigma^k}.
\]
因为 \(0<\sigma-\theta<\sigma\)、\(e^{\eta U}\ge1\)，
\[
\frac1{\sigma^k}\le\frac{e^{\eta U}}{(\sigma-\theta)^k}.
\]
故可取 \(C=2+2C_0C_*\)。证毕。

参数顺序是：\(\delta\) 先决定 \(\sigma,C_*\)；\(\eta,U_0\) 后给定；然后选择 \(U,R,k\)。\(C_0\) 由 `PoleData` 固定。这个顺序在后面的指数比较中不能交换。

## 16.5 极点不能落在 \(\operatorname{Re}s>2\)

### 引理 16.11

在 `PoleData` 下，若 \(\rho\in Z\)，则
\[
\operatorname{Re}\rho\le2.
\]

证明：设 \(\rho\in Z\) 且 \(\operatorname{Re}\rho>2\)。取
\[
\sigma_0=\frac{2+\operatorname{Re}\rho}{2}>2.
\]
当 \(\operatorname{Re}s\ge\sigma_0\) 时，
\[
|\Phi(s)|
\le\int_0^\infty C_0e^{-(\sigma_0-2)u}\,du
=\frac{C_0}{\sigma_0-2}.
\]
于是
\[
(s-\rho)\Phi(s)\to0\qquad(s\to\rho).
\]
但由简单极点表示，
\[
(s-\rho)\Phi(s)=c+(s-\rho)h(s)\to c\ne0,
\]
矛盾。证毕。

因此后面统一取第 16.4 节的 \(\sigma>2\)，所有 \(\rho\in Z\) 都满足
\[
\operatorname{Re}\rho<\sigma.
\]

## 16.6 几何二分

固定一个候选极点 \(\rho_0\in Z\)，假设
\[
\operatorname{Re}\rho_0>\theta.
\]
本章用反证法，最终要否定这个假设。

令
\[
Z_0=Z\cap\overline B(\sigma,\sigma-\theta).
\]
由 \(\sigma-\theta<\sigma\) 和引理 16.8，\(Z_0\) 有限。这里改用 \(Z_0\)，以免与第 14–15 章的特征族 \(F\) 混淆；下文的 (R) 只是实极点分支标签，也不是 `WindowHypU` 中的包络函数 \(R(u)\)。

### 引理 16.12（最近极点的二分）

下列两种情形至少有一种成立：

- **(N)** 存在 \(D\le\sigma-\theta\)，使 \(B(\sigma,D)\cap Z=\varnothing\)，且存在 \(\rho_1\in Z\) 满足
  \[
  \sigma-\operatorname{Re}\rho_1<D.
  \]
- **(R)** 存在实数 \(\beta\in(\theta,\sigma)\) 和半径 \(r\)，使
  \[
  \sigma-\beta<r\le\sigma-\theta,
  \]
  且 \(B(\sigma,r)\cap Z=\{\beta\}\)。

证明：若 \(Z_0=\varnothing\)，取 \(D=\sigma-\theta\)。则 \(B(\sigma,D)\cap Z=\varnothing\)，而
\[
\sigma-\operatorname{Re}\rho_0<\sigma-\theta=D,
\]
故 (N) 成立。

以下设 \(Z_0\ne\varnothing\)。令
\[
d=\min_{w\in Z_0}|w-\sigma|.
\]
若存在 \(\rho_1\in Z\) 满足
\[
\sigma-\operatorname{Re}\rho_1<d,
\]
则取 \(D=d\)。若 \(B(\sigma,D)\) 含有 \(Z\) 的点 \(w\)，则 \(|w-\sigma|<d\)，并且由于 \(d\le\sigma-\theta\)，\(w\) 属于 \(Z_0\)，这与 \(d\) 的最小性矛盾。因此 (N) 成立。

否则，对每个 \(w\in Z_0\) 都有
\[
d\le\sigma-\operatorname{Re}w.
\]
特别地，对满足 \(|w-\sigma|=d\) 的 \(w\)，写 \(w=a+ib\)，则
\[
d^2=(\sigma-a)^2+b^2\le(\sigma-a)^2.
\]
故 \(b=0\) 且 \(a=\sigma-d\)。于是 \(Z_0\) 中离 \(\sigma\) 最近的点是唯一的实数
\[
\beta=\sigma-d.
\]
由引理 16.11，\(\sigma>2\) 时点 \(\sigma\) 不属于 \(Z\)，故 \(d>0\)，即 \(\beta<\sigma\)。

接下来证明 \(d<\sigma-\theta\)。若 \(d=\sigma-\theta\)，则由 \(\operatorname{Re}\rho_0>\theta\) 得
\[
\sigma-\operatorname{Re}\rho_0<\sigma-\theta=d.
\]
这正是上面已经排除的 (N) 情形：取 \(\rho_1=\rho_0\)、\(D=d\) 即可。因此必有 \(d<\sigma-\theta\)，从而 \(\beta=\sigma-d>\theta\)。

其余 \(Z_0\) 中的点与 \(\sigma\) 的距离严格大于 \(d\)。由于 \(Z_0\) 有限，可以取 \(r\) 满足
\[
d<r\le\sigma-\theta
\]
且小于其余点的最小距离（若没有其余点，任取 \(d<r\le\sigma-\theta\)）。若 \(w\in B(\sigma,r)\cap Z\)，则 \(r\le\sigma-\theta\) 保证 \(w\in Z_0\)；按 \(r\) 的取法，\(w\) 只能是 \(\beta\)。故
\[
B(\sigma,r)\cap Z=\{\beta\}.
\]
所以 (R) 成立。证毕。

## 16.7 N 分支：最近极点的选取

假设情形 (N) 成立。先记录引理 16.11 给出的统一实部界：对所有 \(w\in Z\)，
\[
\operatorname{Re}w\le2<\sigma.
\]
这不仅保证后面的最近点不是中心 \(z\)，也保证任意两个不同极点的“等距高度”至多一个。令
\[
\varepsilon=\frac12\min\bigl(D-(\sigma-\operatorname{Re}\rho_1),\ \sigma-D\bigr)>0.
\]
考虑闭圆盘
\[
\overline B(\sigma+i\operatorname{Im}\rho_1,D+\varepsilon).
\]
它包含在 \(\{\operatorname{Re}s>0\}\) 内，因为 \(D+\varepsilon<\sigma\)。由引理 16.8，它与 \(Z\) 的交是有限集，记为 \(F_1\)。

对 \(F_1\) 中任意两个不同的点 \(\zeta_1,\zeta_2\)，使它们到 \(\sigma+i\gamma\) 等距的实数 \(\gamma\) 至多有一个。理由是把
\[
|\sigma+i\gamma-\zeta_1|^2-|\sigma+i\gamma-\zeta_2|^2=0
\]
展开，它是关于 \(\gamma\) 的一次方程；若一次项系数为零，则两点的虚部相同，距离差为常数。若有无穷多个等距高度，这个常数必须为零，于是两点的实部或者相同，或者关于 \(\sigma\) 对称；后者被刚刚记录的 \(\operatorname{Re}\zeta_1,\operatorname{Re}\zeta_2<\sigma\) 排除，前者再结合相同虚部给出两点相同，矛盾。因此只有有限多个“禁止高度”。

在区间
\[
(\operatorname{Im}\rho_1-\varepsilon,\operatorname{Im}\rho_1+\varepsilon)
\]
中选取不落在上述有限禁止集里的 \(\gamma\)，令
\[
z=\sigma+i\gamma.
\]
则 \(F_1\) 中存在离 \(z\) 最近的唯一点 \(\rho\)。令
\[
x=\sigma-\operatorname{Re}\rho_1>0,\qquad a=D-x>0.
\]
由 \(\varepsilon\le a/2\) 和 \(|\gamma-\operatorname{Im}\rho_1|<\varepsilon\)，有
\[
|z-\rho_1|^2
=x^2+(\gamma-\operatorname{Im}\rho_1)^2
<x^2+\frac{a^2}{4}
<x^2+a(2x+a)
=D^2.
\]
故最近距离 \(d=|z-\rho|\) 满足 \(d<D\)。

取半径 \(r\) 满足
\[
d<r\le D
\]
且小于 \(F_1\) 中其他点到 \(z\) 的距离。则
\[
B(z,r)\cap Z=\{\rho\}.
\]
又 \(\operatorname{Re}\rho<\sigma=\operatorname{Re}z\)，所以 \(\rho\ne z\)，从而 \(d>0\)。

这一支的 \(\rho\) 可以是非实极点，也可以是实极点；本节不假设它的虚部非零。上一节给出的 N/R 二分不是“非实/实”二分：N 分支只表示最近极点落在无极点圆盘的边界情形，R 分支才保证唯一实极点。下一节对一般简单极点写出主项，随后 N 分支只用模，R 分支才使用正留数。

## 16.8 简单极点的高阶主项

设 \(B(z,r)\) 中除一个简单极点 \(\rho\ne z\) 外 \(\Phi\) 全纯，并且在 \(\rho\) 附近
\[
\Phi(s)=\frac{c}{s-\rho}+h(s),
\]
其中 \(h\) 在 \(\rho\) 全纯，\(c\ne0\)。

定义
\[
G(s)=\Phi(s)-\frac{c}{s-\rho}\qquad(s\ne\rho),
\]
并在 \(\rho\) 处令 \(G(\rho)=h(\rho)\)。则 \(G\) 在 \(B(z,r)\) 上全纯。

对 \(0<r'<r\)，由 Cauchy 估计存在 \(M\)，使
\[
\left|
\frac{(-1)^k\Phi^{(k)}(z)}{k!}
-\frac{c}{(z-\rho)^{k+1}}
\right|
\le\frac{M}{r'^k}.
\]
这里使用了
\[
\partial_s^k\bigl(c(s-\rho)^{-1}\bigr)(z)
=c(-1)^k k!(z-\rho)^{-(k+1)}.
\]
于是
\[
\left|I_k(z)-\frac{c}{(z-\rho)^{k+1}}\right|
\le\frac{M}{r'^k}.
\]

## 16.9 指数比较引理

### 引理 16.13

设 \(c_*>0\)、\(0<d<e\le E\)，并设 \(M_*,C\) 为实数。若对每个 \(\eta>0\) 和每个 \(U_0\)，存在 \(U\ge U_0\) 和整数 \(k\ge U\)，使
\[
\frac{c_*}{d^k}
\le\frac{M_*}{e^k}+\frac{Ce^{\eta U}}{E^k},
\]
则产生矛盾。

证明：令
\[
L=\log\frac ed>0,\qquad \eta=\frac L2,\qquad
U_*=\frac{2(|M_*|+|C|)}{c_*L}.
\]
取 \(U_0\ge\max(U_*,0)\)，并设上述不等式对某个 \(U\ge U_0\) 和 \(k\ge U\) 成立。

因为 \(k\ge U\)，
\[
e^{LU}\le e^{kL},\qquad e^k=d^ke^{kL}.
\]
又 \(1+\eta U\le e^{\eta U}\)，且
\[
c_*e^{\eta U}\ge c_*(1+\eta U)>|M_*|+|C|.
\]
于是
\[
\frac{(|M_*|+|C|)e^{\eta U}}{e^k}
\le\frac{(|M_*|+|C|)e^{\eta U}}{d^ke^{LU}}
<\frac{c_*e^{2\eta U}}{d^ke^{LU}}
=\frac{c_*}{d^k},
\]
最后一步用了 \(2\eta=L\)。

另一方面，由 \(e\le E\)、\(e^{\eta U}\ge1\)，
\[
\frac{M_*}{e^k}+\frac{Ce^{\eta U}}{E^k}
\le\frac{|M_*|e^{\eta U}}{e^k}
+\frac{|C|e^{\eta U}}{e^k}
=\frac{(|M_*|+|C|)e^{\eta U}}{e^k}
<\frac{c_*}{d^k}.
\]
这与假设中的不等式矛盾。证毕。

引理中的 \(\eta,L,U_*\) 只属于反证。它们在 \(d,e,E,M_*,C,c_*\) 固定之后才选取；不是 `WindowHypU` 里已经给定的窗口参数。`WindowHypU` 对每个正 \(\eta\) 都提供窗口，所以可以先选这个 \(\eta\)。

## 16.10 N 分支：留数模估计

采用情形 (N)，取第 16.7 节的 \(z=\sigma+i\gamma\)、最近极点 \(\rho\)、距离 \(d\)、半径 \(r\) 和留数 \(c\ne0\)。

令
\[
e=\frac{d+r}{2},\qquad E=\sigma-\theta.
\]
由 \(d<r\le D\le\sigma-\theta\)，有
\[
d<e\le E.
\]

在 \(B(z,r)\setminus\{\rho\}\) 上 \(\Phi\) 全纯；在 \(B(\sigma,D)\) 上 \(\Phi\) 全纯，因为该圆盘不含 \(Z\)。取 \(r'=e\)，由第 16.8 节得到常数 \(M\)，使
\[
\left|
I_k(z)-\frac{c}{(z-\rho)^{k+1}}
\right|\le\frac{M}{e^k}.
\]
在实点 \(\sigma\)，用 \(B(\sigma,D)\) 上的全纯性和 Cauchy 估计，得到常数 \(M'\)，使
\[
|I_k(\sigma)|\le\frac{M'}{e^k}.
\]
这里 \(e<D\)，故圆盘 \(B(\sigma,e)\) 确实在全纯区域内。

主项的模为
\[
\left|\frac{c}{(z-\rho)^{k+1}}\right|
=\frac{|c|}{d}\cdot\frac1{d^k}.
\]
由三角不等式，
\[
|I_k(z)|
\ge\frac{|c|}{d}\cdot\frac1{d^k}-\frac{M}{e^k}.
\]

第 16.4 节的窗口上界对这个 \(\gamma\) 和实点 \(\sigma\) 同时给出
\[
|I_k(z)|+\operatorname{Re}I_k(\sigma)
\le\frac{Ce^{\eta U}}{E^k}.
\]
又
\[
\operatorname{Re}I_k(\sigma)\ge-|I_k(\sigma)|\ge-\frac{M'}{e^k},
\]
所以
\[
|I_k(z)|\le\frac{Ce^{\eta U}}{E^k}+\frac{M'}{e^k}.
\]
合并两段，
\[
\frac{|c|/d}{d^k}
\le\frac{M+M'}{e^k}+\frac{Ce^{\eta U}}{E^k}.
\]

令 \(c_*=|c|/d>0\)。上述不等式对任意远的 \(U\) 和相应的 \(k\ge U\) 成立。由引理 16.13 得到矛盾。

这一支只使用 \(c\ne0\)，即 \(|c|\ne0\)；没有使用 \(c\) 为正实数。实点上的导数只作为松弛项出现。

## 16.11 实极点分支

采用情形 (R)。此时 \(\beta\in Z\) 是实数，\(\rho=\beta\)，留数 \(c>0\) 且为实数。令
\[
d=\sigma-\beta>0,\qquad e=\frac{d+r}{2},\qquad E=\sigma-\theta.
\]
由 \(d<r\le\sigma-\theta\)，仍有 \(d<e\le E\)。

在实点 \(\sigma\) 应用简单极点主项。因为 \(\sigma-\beta=d\) 与 \(c\) 都是正实数，
\[
\operatorname{Re}\frac{c}{(\sigma-\beta)^{k+1}}
=\frac{c}{d^{k+1}}.
\]
同一圆盘 \(B(\sigma,r)\) 中只有 \(\beta\) 一个极点，去掉它后的余项由 Cauchy 估计控制：
\[
\operatorname{Re}I_k(\sigma)
\ge\frac{c}{d^{k+1}}-\frac{M}{e^k}
=\frac{c/d}{d^k}-\frac{M}{e^k}.
\]
另一方面，第 16.4 节在 \(\gamma=0\) 处的上界给出
\[
|I_k(\sigma)|+\operatorname{Re}I_k(\sigma)
\le\frac{Ce^{\eta U}}{E^k}.
\]
左边不小于 \(\operatorname{Re}I_k(\sigma)\)，故
\[
\frac{c/d}{d^k}
\le\frac{M}{e^k}+\frac{Ce^{\eta U}}{E^k}.
\]
令 \(c_*=c/d>0\)。该不等式对任意远的 \(U\) 和相应 \(k\ge U\) 成立。引理 16.13 再次给出矛盾。

这一支的关键是实留数为正：它把复主项的实部写成正的 \(c/d^{k+1}\)。N 分支没有这个符号；若最近极点非实，它只能用模 \(|c|\)。若 N 分支中的最近极点恰好是实点，模估计仍然适用，只是没有利用正性。

## 16.12 结论

情形 (N) 和 (R) 穷尽了第 16.6 节的全部可能，而两支都导致矛盾。因此假设
\[
\operatorname{Re}\rho_0>\theta
\]
不成立。于是
\[
\forall\rho\in Z,\qquad \operatorname{Re}\rho\le\theta.
\]

最后说明全纯性：若 \(s\) 满足 \(\operatorname{Re}s>\theta\) 且 \(s\notin Z\)，由 `PoleData` 的解析性，\(\Phi\) 在 \(s\) 全纯；若 \(s\in Z\)，则与刚证的结论矛盾。因此
\[
\{s:\operatorname{Re}s>\theta\}
\]
内没有 \(Z\) 的点，\(\Phi\) 在该开半平面全纯。边界 \(\operatorname{Re}s=\theta\) 不在结论范围内。

## 16.13 证明总结

整条论证可以压缩成一句话：

> 高阶导数把极点的主项放大为 \(d^{-k}\)，窗口上界把它压到 \(e^{-\eta U}E^{-k}\)。几何上总能选到一个最近极点，使 \(d<e\le E\)。取 \(k\ge U\) 并令 \(\eta=\frac12\log(e/d)\)，主项最终大于误差项，矛盾。

具体依赖如下：

1. 窗口内用 \(R\) 控制 \(|g|+g\)；
2. 窗口外只用 \(|g|\le C_0e^{2u}\)；
3. \(k=\lceil(1+\delta/2)\sigma U\rceil\) 保证尾部指数衰减并给出 \(k\ge U\)；
4. 几何二分保证最近极点要么可由 N 分支的模处理，要么是唯一实极点并由正留数处理；
5. 指数比较先固定几何量，再选择反证用的 \(\eta\) 和 \(U_*\)。

## 16.14 上游来源与假设边界

本章的 `PoleData` 和 `WindowHypU` 是输入，不是本章证明的结论。

- `PoleData` 的七字段在全局证明中来自第 14 章的 `poleData` 构造；其深层 L 函数/Mellin 依赖仍按 Phase 5 记录分级。
- `WindowHypU` 在全局证明中由 `WindowHyp` 经 \(u=\log y\) 换元得到；`WindowHyp` 又来自第 13 章的 `core_gm` 窗口上界。
- 第 13 章的 `core_gm` 依赖 `EAtH` 和 `CoreAtH`；它们不是外部假设：`EAtH` 由 `supplyOfAdm` 的 `hostOfField + boundedTw` 装配，`CoreAtH` 由 `ChainTied` 经 `tiedCore_of_chainTied` 重装，`ChainTied` 由 `shapeWin` 的 `topDesWin` 九项 / `FamilyClassConnected` 构造。
- `VWinAt`/`HostExW` 的定义已在第 8 章定位；theta/Howe–Siegel–Weil 文献接口仍属第 7 章的审计项。它们不在本章的 `PoleData`/`WindowHypU` 抽象定理内，也不能因本章成立而被视为已逐条核实。

因此本章的准确地位是：

\[
\text{PoleData}+\text{WindowHypU}
\Longrightarrow
\text{极点实部}\le\theta.
\]

它不是：

\[
\text{窗口账单无条件成立}
\Longrightarrow
\text{黎曼猜想}.
\]

主特征 \(s=1\) 的最终例外不靠本章的极点排除处理。本章只排除 \(Z\) 中实部大于 \(\theta\) 的极点；`lemmaL` 另行调用 \(\operatorname{Re}s\ge1\) 的非零结论，最终的 `EveryCharacter` 仍在第 19 章保留 \(\chi=1,s=1\) 的例外。

## 16.15 与 `lemmaL` 的接口

在全局证明中，取
\[
g(u)=\operatorname{gm}F(u)=Gm(F,e^u),
\]
\[
\Phi=\text{由 poleData F 给出的 Laplace 变换},\qquad
Z=\operatorname{zeroSet}F.
\]
第 14 章给出 `PoleData`，第 15 章给出 `WindowHypU`。应用定理 16.3，得到
\[
\forall\rho\in Z,\qquad \operatorname{Re}\rho\le\theta.
\]
随后 `lemmaL` 对 \(\operatorname{Re}s\ge1\) 的零点使用另一条非零引理，对
\[
\theta<\operatorname{Re}s<1
\]
的零点使用上面的极点排除，最终得到 `ZeroFree F θ`。

本章不重写第 17 章的 `lemmaL`，也不把 `ZeroFree F θ` 直接等同于 `EveryCharacter`。后者还需要 Euler 因子和全体特征的组装。

## 16.16 本章没有证明的内容

- 没有证明 `PoleData` 的七字段能由具体的 L 函数构造；这是第 14 章的接口，其上游解析依赖按 Phase 5 记录分级。
- 没有在本章逐字段重证 `WindowHypU` 的上游构造；它由 `core_gm` 的窗口上界转来，而 `core_gm` 的 `EAtH/CoreAtH` 前提由第 9–13 章的构造项填充。
- 没有证明 `VWinAt`/`HostExW` 或 theta 文献接口；它们的定义已定位，theta 文献仍属第 7 章的审计项。本章只使用 `PoleData` 与 `WindowHypU`，不把源码最终路径的 `VWin` 供给当作本章前提。
- 没有给出 Cauchy 常数 \(M\) 的显式数值；证明只需其存在性，因此不能从本章直接读出数值阈值 \(U_0\)。
- 没有证明增长指数可改为任意 \(\kappa\)；本章固定为 \(2\)，且 \(\theta\in(0,1)\)。
- 没有把结论加强为严格小于 \(\theta\)；边界线上的极点仍可能存在。
