# 第 11 章 窗口账单 II：`CoreAtH` 与尺寸预算

## 11.1 从误差形状到尺寸预算

第 10 章的 `EAtH` 只说明“存在两个误差上界”。它没有说明这些上界能否与窗口长度、保留点数和特征数同时兼容。`CoreAtH` 负责的正是这件事：把误差、尺寸、薄尺度和成本放在同一份可实现的数据包里。

**定义 11.1（`CoreAtH` 的数据）** `CoreAtH` 是一个存在性命题。它的见证包括：

- 一个 `Data`：窗口的几何/算术数据；
- 一个 `Consts`：常数、指数和误差预算；
- 一个线性形式 `ell`：把加法特征读到 \(L'/L(1)\)；
- `eDiv,eLoss,cHH` 的上界；
- `HostAddCharCompatible`：匹配原特征时，`ell` 等于该特征在 \(1\) 处的对数导数；
- 一张 `TT` 与 `T2` 的有限表；
- 高度、权重和长度参数。

它要求以下谓词同时成立：
\[
\text{SizeData}_2,\quad
\text{ErrWindows},\quad
\text{BNBoundsU},\quad
\text{SizesA},\quad
\text{ThinScales},\quad
\text{CostWindows},\quad
\text{RestSize}.
\tag{11.1}
\]

**[I]** 这些是字段级要求，不是外部假设。源码里 `CoreAtH` 的证明项由
`tiedCore_of_chainTied` 从 `ChainTied` 重装；`ChainTied` 又由
`FamilyClassConnected` / `shapeWin` 从 `HypsAlt` 的行、tie、selection、
count 数据构造。链上的每一层都是 `Prop` 的存在性见证，但见证本身有
具体构造项。

## 11.2 `RestSize` 的五条计数比较

`RestSize` 是 `CoreAtH` 中最接近“尺寸比较”的字段。它把若干计数与尺度写成不等式，例如：
\[
a_E\le 2xb,\qquad
x^{-\varepsilon/8}\frac n2\le n_T,\qquad
x^{-\varepsilon}\le \frac{n_{T2}}n,
\tag{11.2}
\]
\[
x^{1/2-\varepsilon}\le m,\qquad
k\le n^2x^{1/2-\varepsilon}.
\tag{11.3}
\]
这些式子的作用是保证：

- `TT` 不太稀：保留点数量与 \(n_T\) 相容；
- `T2` 与 `TT` 的比例受控；
- 主参数 \(m\) 至少达到 \(x^{1/2-\varepsilon}\)；
- 高度 \(k\) 不超过 \(n^2x^{1/2-\varepsilon}\)。

**[I]** 它们是 `ChainTied`/`CoreAtH` 的字段，不是从算术数据重新证明出来的
定理。它们规定“数据必须满足什么”；`shapeWin` 的构造项负责给出满足这些
字段的 `Data/Consts`，本稿不逐字段重写这段构造。

## 11.3 `ChainTied` 的四张对齐表

族级账单 `ChainTied` 把同一份数据打包得更紧。它的见证要满足四张表：

1. **`TiePts`**：每个 \(\varphi.A\) 的点通过 `pt` 对应族里的一个指标；模数 \(q,d\) 与高度 \(av,bv\) 对齐。
2. **`TieGlobal`**：窗口的 \(a,b,k,L\)、Euler 常数和 \(1\) 处对数导数与族的尺寸记录相等。
3. **`TieLocal`**：秩、对偶测度、局部高度和分歧与族的局部数据相等。
4. **`TieArith`**：集合 `TT,T2`、高度 \(a\)、权重 \(w\) 由族读出，并且 `ell` 在与原特征匹配时等于该特征在 \(1\) 处的对数导数。

数值约束写成
\[
Dd.x=x,\quad Dd.\varepsilon=\varepsilon,\quad
C.eDiv\le eD,\quad C.eLoss\le eL,\quad C.cHH\le cHH.
\tag{11.4}
\]

四张表中，`TieLocal` 是最深的一层：它涉及局部秩、对偶测度、局部高度和分歧。
**[I]** 本稿只保留它在字段层的角色，不逐项重证。`shapeWin` 的证明体
负责从 `HypsAlt` 的局部数据构造它；`linkCore` 是另一条显式路线。

## 11.4 `tiedCore_of_chainTied` 只做字段重排

从 `ChainTied` 到 `CoreAtH` 的声明叫 `tiedCore_of_chainTied`。它的数学内容是：

\[
\text{拆开 }ChainTied\text{ 的包}
\ \longrightarrow\
\text{用同一组字段重装为 }CoreAtH.
\tag{11.5}
\]

它没有：

- 新增一条数值比较；
- 证明 `RestSize`；
- 从局部秩/对偶测度推出误差界；
- 把 `ChainTied` 的存在性变成无条件存在。

因此，正确的依赖边是
\[
\text{ChainTied}\ \rightsquigarrow\ \text{CoreAtH}
\tag{11.6}
\]
其中箭头表示“字段重排/包装”，不是“数学证明”。

但这条边在最终路径上不是悬空的：`ChainTied` 由 `FamilyClassConnected`
给出，而 `FamilyClassConnected` 由 `TopG` 给出，`TopG` 由 `shapeWin` 给出。
所以 `CoreAtH` 不是外部假设，而是 `shapeWin`/`topDesWin` 证明体里的一个中间见证。

## 11.5 `core_gm` 的输入方向

`core_gm` 的假设是 `EAtH` 和 `CoreAtH`：
\[
\text{EAtH}+\text{CoreAtH}
\Longrightarrow
\Lambda.Gm(x)\le x^{1/2+(eD+eL+7)\varepsilon}.
\tag{11.7}
\]
这里 `CoreAtH` 是前提，不是结论。把 (11.7) 反过来读成“`core_gm` 证明了
`CoreAtH`”是方向错误。源码中 `CoreGm.lean:12-15` 的输入类型明确写着
`EAtH` 和 `CoreAtH`。

同理，`windowInequality_of_artinInputs` 也不是账单来源。它的假设就是
\[
\forall Fm,\quad Tied(Fm)\Rightarrow \exists i,\ CoreAtH(Fm.D(x,i)),
\tag{11.8}
\]
然后把这份输入送进 `core_gm`。它没有构造 `Tied` 或 `CoreAtH`；构造
`Tied` 的是 `shapeWin` / `FamilyClassConnected`，构造 `CoreAtH` 的是
`tiedCore_of_chainTied`。

## 11.6 常数与阈值

`CoreAtH` 中的数据会影响 `core_gm` 的阈值 \(x_1\)，但只有 \(eD,eL\) 进入最终指数，且以 \(eD+eL+7\) 的形式出现。`K,KBig,cHH,eK,CL` 只影响“从哪个 \(x\) 开始”的阈值，不改变指数。这一点在第 13 章会逐项说明。

**[P]** 指数与阈值的分离可以从 `core_gm` 的证明体中读出：`large_x_eventually` 生成 `LargeX`，`ch_top` 只在该阈值之后使用；最终第 74 行的幂次只含 \(eD,eL\) 和常数 7。

## 11.7 本章的状态

- **[P]** `CoreAtH` 字段的分类、`RestSize` 的五条计数形式、`ChainTied` 四张表的分工、`tiedCore_of_chainTied` 的字段重排性质。
- **[I]** `SizeData₂`、`ErrWindows`、`BNBoundsU`、`SizesA`、`ThinScales`、`CostWindows` 的精确公式；`shapeWin` 的 `topDesWin` 九项合成、九项各自的内部证明体。
- **[C]** `CoreAtH.lean:29` 的字段定义；`TieGlobal.lean:97` 的 `ChainTied` 定义；`LevelGmLeOnFamilyScales.lean:13,28` 的 `tiedCore_of_chainTied` 与 `level_gm_le_on_family_scales`；`DivinNOfHypV.lean:13` 的 `FamilyClassConnected`。
- **[F]** 未做 `lake build`/kernel replay。`CoreAtH` 在最终路径上有构造项，
  但“有构造项”仍不等于“已独立核验每个尺寸字段的算术”。
