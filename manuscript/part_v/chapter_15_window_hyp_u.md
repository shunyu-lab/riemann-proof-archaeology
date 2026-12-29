# 第 15 章　`WindowHypU` 换元与窗口供给接口

## 15.1 范围与输出

第 16 章的第二个输入是 `WindowHypU(gm F,θ,δ)`。本章证明：

1. 若在任意远的幂窗口上有 \(Gm(F,y)\le Cy^\theta\)，则 `WindowHyp F θ δ` 成立；
2. 若 `WindowHyp F θ δ` 成立，则令 \(y=e^u\)，得到 `WindowHypU(gm F) θ δ`。

换元本身不依赖 O1/O2，也不依赖零点排除。全局证明中的幂次上界来自第 13 章 `core_gm`，而 `core_gm` 依赖 `EAtH/CoreAtH`；因此“无条件得到 `WindowHyp`”仍受 O1 阻断。本章不证明 `lemmaL`、`ZeroFree` 或 `EveryCharacter`，也不把 `TieLocal` 重新分配到本章。

## 15.2 两个窗口谓词

### 定义 15.1（`WindowHyp`）

`WindowHyp F θ δ` 表示：对每个 \(\eta>0\) 和每个 \(Y_0\)，存在 \(Y\ge Y_0\) 和 \(R:\mathbb R\to\mathbb R\)，使

\[
\operatorname{IntegrableOn}(R(y)y^{-\theta-1},[Y,Y^{1+\delta}])
\]

且在该区间上 \(0\le R(y)\)、\(Gm(F,y)\le R(y)\)，并有

\[
\int_Y^{Y^{1+\delta}}R(y)y^{-\theta-1}\,dy\le Y^\eta.
\]

### 定义 15.2（`WindowHypU`）

`WindowHypU g θ δ` 表示：对每个 \(\eta>0\) 和每个 \(U_0\)，存在 \(U\ge U_0\) 和 \(R:\mathbb R\to\mathbb R\)，使

\[
\operatorname{IntegrableOn}(R(u)e^{-\theta u},[U,(1+\delta)U])
\]

且在该区间上 \(0\le R(u)\)、\(g(u)\le R(u)\)，并有

\[
\int_U^{(1+\delta)U}R(u)e^{-\theta u}\,du\le e^{\eta U}.
\]

两者量词顺序相同：先 \(\eta\)，再起点，最后选窗口。`WindowHypU` 只控制窗口内；窗口外由第 16 章的 `PoleData.growth` 处理。

### 引理 15.3（同一个 `gm`）

`WindowHypU(gm F,θ,δ)` 中的函数就是 \(u\mapsto\operatorname{gm}(F,u)=\operatorname{Gm}(F,e^u)\)。故 `poleData` 的 \(g\) 与窗口控制的 \(g\) 是同一个函数，没有第二个 Chebyshev 函数。

证明：这是 `gm` 的定义；`WindowHyp` 的 \(Gm(F,y)\) 在 \(y=e^u\) 处正是它。证毕。

## 15.3 从幂次上界到 `WindowHyp`

### 引理 15.4（`windowHyp_of_rpow`）

设 \(F\) 是 `CharFamily`，\(0<\delta\)，\(C\in\mathbb R\)。若对每个 \(Y_0\)，存在 \(Y\ge Y_0\)，使在 \([Y,Y^{1+\delta}]\) 上 \(Gm(F,y)\le Cy^\theta\)，则 `WindowHyp F θ δ` 成立。

证明：取 \(R(y)=|C|y^\theta\)。则 \(R\ge0\)，且 \(Cy^\theta\le R(y)\)。对 \(Y\ge1\)，

\[
\int_Y^{Y^{1+\delta}}R(y)y^{-\theta-1}\,dy
=|C|\delta\log Y.
\]

由 \(\log Y=o(Y^{\eta/2})\)，可取 \(Y_1\ge1\)，使 \(Y\ge Y_1\) 时 \(|C|\delta\log Y\le Y^\eta\)（\(C=0\) 时平凡）。把窗口起点取为 \(\max(Y_0,Y_1)\)，得到 \(Y\ge1\) 且积分不超过 \(Y^\eta\)。\(R\) 连续，故可积。证毕。

这里把起点抬到 \(1\) 以上是必要的：否则 \(Y^{1+\delta}<Y\)，区间方向反转。应用中窗口本来取任意远，故不损失一般性。

## 15.4 从 `WindowHyp` 到 `WindowHypU`

### 引理 15.5（`windowHypU_of_windowHyp`）

设 \(F\) 是 `CharFamily`，\(0<\delta\)。若 `WindowHyp F θ δ` 成立，则 `WindowHypU(gm F,θ,δ)` 成立。

证明：固定 \(\eta>0\) 和 \(U_0\)，对 `WindowHyp` 取起点 \(Y_0=\max(e^{U_0},1)\)。得到 \(Y\ge Y_0\)、\(R_Y\) 和

\[
\int_Y^{Y^{1+\delta}}R_Y(y)y^{-\theta-1}\,dy\le Y^\eta.
\]

令 \(U=\log Y\)、\(R_U(u)=R_Y(e^u)\)。因 \(Y\ge1\)，\(U\ge0\)；因 \(Y\ge e^{U_0}\)，\(U\ge U_0\)。并且

\[
e^U=Y,\qquad e^{(1+\delta)U}=Y^{1+\delta}.
\]

指数映射把 \([U,(1+\delta)U]\) 双射到 \([Y,Y^{1+\delta}]\)。换元 \(y=e^u\) 给出

\[
\int_U^{(1+\delta)U}R_U(u)e^{-\theta u}\,du
=\int_Y^{Y^{1+\delta}}R_Y(y)y^{-\theta-1}\,dy,
\]

因为 \(dy=e^u\,du\)，且 \(e^u(e^u)^{-\theta-1}=e^{-\theta u}\)。于是积分可积且不超过 \(Y^\eta=e^{\eta U}\)。窗口内 \(u\) 对应 \(y=e^u\)，故

\[
0\le R_U(u),\qquad
\operatorname{gm}(F,u)=\operatorname{Gm}(F,e^u)\le R_U(u).
\]

由 \(\eta,U_0\) 任意，得到 `WindowHypU`。证毕。

换元保持 \(\theta,\delta\) 不变，只把乘法端点 \([Y,Y^{1+\delta}]\) 改成加法端点 \([U,(1+\delta)U]\)，把上界 \(Y^\eta\) 改成 \(e^{\eta U}\)。

## 15.5 与 `core_gm` 的接口

### 定理 15.6（`core_gm`，作为输入）

设 \(\Lambda\) 是 `Level`，\(eD,eL,K,cHH,eK,C,\varepsilon\in\mathbb R\)，\(0<\varepsilon\)。存在 \(x_1\)，使对所有 \(x\ge x_1\)、`Frame` \(\varphi\)、`HostAx` \(H\)、有限集 \(TT\)，若 `EAtH(Λ,H,TT,x,ε,C)` 与 `CoreAtH(H,TT,eD,eL,K,cHH,eK,ε,x)` 成立，则

\[
\Lambda.Gm(x)\le x^{1/2+(eD+eL+7)\varepsilon}.
\]

这是第 13 章的结果，本章不重证。它的条件是 `EAtH` 与 `CoreAtH`，不是 `WindowHyp` 本身。

### 引理 15.7（从 `core_gm` 到幂窗口；条件形式）

固定 `Level` \(\Lambda\)、参数 \(eD,eL,K,cHH,eK,C,\varepsilon\)，其中 \(0<\varepsilon\)。令 \(x_1\) 为定理 15.6 对这些参数给出的阈值，并固定 `Frame` \(\varphi\)、`HostAx` \(H\) 和有限集 \(TT\)。假设对所有 \(y\ge x_1\)，都有

\[
\operatorname{EAtH}(\Lambda,H,TT,y,\varepsilon,C),
\qquad
\operatorname{CoreAtH}(H,TT,eD,eL,K,cHH,eK,\varepsilon,y).
\]

若 \(0<\theta<1\) 且

\[
\frac12+(eD+eL+7)\varepsilon<\theta,
\]

则对每个 \(Y_0\)，取 \(Y=\max(Y_0,x_1,1)\)，就有：对任意固定 \(0<\delta\)，所有 \(y\in[Y,Y^{1+\delta}]\) 满足 \(\Lambda.Gm(y)\le y^\theta\)。

证明：若 \(y\in[Y,Y^{1+\delta}]\)，则 \(y\ge Y\ge x_1\)，故本引理明确列出的 `EAtH` 与 `CoreAtH` 前提可用。定理 15.6 因而给出 \(\Lambda.Gm(y)\le y^{\alpha}\)，其中 \(\alpha=1/2+(eD+eL+7)\varepsilon\)。又因 \(y\ge Y\ge1\)、\(\alpha<\theta\)，实数幂单调性给出 \(y^\alpha\le y^\theta\)。证毕。

这里的关键不是把 `core_gm` 改成无条件定理，而是把逐尺度的 `EAtH/CoreAtH` 假设完整地保留下来。若这些假设只在某些尺度成立，则结论只覆盖相应尺度；若它们没有被证明，O1 仍然开放。

### 引理 15.8（`level_family`）

对每个 `Level` \(\Lambda\)，存在 `CharFamily F`，使

\[
\operatorname{Gm}(F,y)=\Lambda.Gm(y),\qquad
\operatorname{ZeroFree}(F,\theta)\iff\Lambda.\operatorname{ZeroFreeAbove}(\theta).
\]

证明：`level_family` 以 \(\Lambda.KEPT\) 为索引集；主特征权重 \(1\)，非主特征权重 \(\Lambda.wt(\psi)\)。`level_family_sum` 给出有限和的分拆，故 `Gm` 相等。`ZeroFree` 的等价只是展开逐索引全称量词。证毕。

### 定理 15.9（`formB` 窗口链）

设 \(1<la\)，\(0<\theta<1\)，\(\delta=la-1\)，并假设对每个 \(Y_0\)，存在 \(Y\ge Y_0\)，使在 \([Y,Y^{la}]\) 上 \(\Lambda.Gm(y)\le y^\theta\)。则存在 `CharFamily F`，使

\[
\operatorname{WindowHyp}(F,\theta,\delta),
\qquad
\operatorname{WindowHypU}(\operatorname{gm}F,\theta,\delta).
\]

证明：由引理 15.8 取 \(F\)，把 \(\Lambda.Gm\) 换成 \(Gm(F,\cdot)\)。由引理 15.4（\(C=1\)）得 `WindowHyp`，再由引理 15.5 得 `WindowHypU`。证毕。

这条链只到 `WindowHypU`。接上 `lemmaL` 得到 `ZeroFree` 是第 16–17 章的接口，不是本章结论。

### 指数 7 与参数依赖

\[
7=3+3+1.
\]

| 部分 | 来源 | 作用 |
|---|---|---|
| 第一个 \(3\) | `CErr=eDiv+eLoss+3` | 进入 \(x^{(eD+eL+3)\varepsilon}\) |
| 第二个 \(3\) | `proposition_size_bound` 的 \(13/8+1+3/8\) | 先用 \(x^{3\varepsilon/8}\) 吸收常数 \(26\) |
| 最后的 \(1\) | `SigA≤4Λ.o x^{1/2+\varepsilon}` | 用 \(x^\varepsilon\) 吸收系数 \(4Λ.o\) |

\(K,KBig,cHH,eK\) 只通过 `large_x_eventually` 决定阈值 \(x_1\)；它们不进入最终指数。`eK` 是 `KBig` 的参数；把阈值参数写成指数项会改变定理。参数顺序必须是：先 \(\varepsilon\)，再 \(x_1\)，再 \(\theta\)，再窗口起点 \(Y\)。不能先固定 \(\theta\) 再让 \(\varepsilon\) 任意变大。

## 15.6 与第 16 章的接口

第 16 章使用

\[
\operatorname{PoleData}(\operatorname{gm}F,\Phi,\operatorname{zeroSet}F),
\qquad
\operatorname{WindowHypU}(\operatorname{gm}F,\theta,\delta).
\]

本章输出第二项。核对如下：

- **函数**：两边都是 \(\operatorname{gm}(F,u)=\operatorname{Gm}(F,e^u)\)。
- **特征族**：`level_family`、`poleData` 与 `WindowHyp` 使用同一个 \(F\)，不是另一个 `Fam` 对象。
- **参数**：\(\theta,\delta\) 原样传入；第 16 章要求 \(0<\theta<1\)、\(\delta>0\)，本章保留。
- **量词**：窗口 \([U,(1+\delta)U]\)、积分 \(e^{-\theta u}\)、上界 \(e^{\eta U}\) 与第 16 章定义逐字一致。
- **窗口外**：本章不提供窗外上界；第 16 章的尾界来自 `PoleData.growth`。

因此没有额外要求“全局 \(g\le R\)”或“窗口外 \(g\le R\)”。

## 15.7 `TieLocal`、`ChainTied` 与 `CoreAtH` 的定位

`ChainTied` 是 `TieGlobal.lean:97-114` 的存在性命题，不是解析函数。它打包 `TiePts`、`TieGlobal`、`TieLocal`、`TieArith` 及 `SizeData₂`、`ErrWindows`、`BNBounds`、`CostWindows`、`RestSize` 等字段。

`TieLocal`（`TieGlobal.lean:63-83`）是逐点等式表：对每个 \(u_0\) 和字 \(u\)，把 `Dd.d` 与局部秩、`Dd.T` 与 `mem.A.T`、`Dd.muN/muMaxN` 与对偶测度、`Dd.muM/muMaxM` 与局部高度、`Dd.EeJ` 与分叉数据逐项对齐。它约束局部常数，不是零点位置或解析恒等式。

`CoreAtH`（`CoreAtH.lean:29-41`）是 `core_gm` 的直接假设，包含 `HostAddCharCompatible`、`SizeData₂`、`ErrWindows`、`BNBoundsU`、`SizesA`、`ThinScales`、`CostWindows`、`RestSize`。`tiedCore_of_chainTied` 只把 `ChainTied` 的字段重排成 core 记录，不新增数值不等式；`ChainTied.core_of` 还需 `HostFacts`。故：

- `ChainTied` 不是 `CoreAtH` 的证明；
- `TieLocal` 不是 `WindowHypU` 的函数；
- `CoreAtH` 是条件数据，不是已证窗口估计；
- `TieLocal` 的秩/对偶测度/分歧未逐项展开，列为 Type F 缺口。

`Frame/Host` 决定误差常数与阈值，不改变 \(7=3+3+1\)。`TieLocal` 若改变常数，只改变 \(x_1\) 或常数吸收，不改变指数；这是条件性判断，不是对未展开字段的证明。

## 15.8 本章没有证明的内容

- `WindowHyp` 的无条件来源；它经 `core_gm` 依赖 O1。
- `ChainTied`/`TieLocal` 的数值内容；它们属于第 8/11 章，TieLocal 秩/测度/分歧仍是 Type F。
- `VWinAt`/`HostExW` 的定义已定位；theta 文献接口仍属第 7 章的审计项。它们不是本章 `WindowHypU` 的直接输入；本章的 `core_gm` 分支依赖 Part IV 的 O1 条件。
- `lemmaL`、`ZeroFree F θ`；本章只输出 `WindowHypU`。
- 本地 kernel 验证；所有源码位置均属固定提交的阅读级追踪。

