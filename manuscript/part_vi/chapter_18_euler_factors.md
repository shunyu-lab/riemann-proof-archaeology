# 第 18 章 Euler 因子与全体特征

## 18.1 本章的任务

第 17 章给出的是单个有限特征族的零自由窗口：
\[
\operatorname{ZeroFree}(F,\theta).
\]
要把它升级为全体 Dirichlet 特征的右半平面非零，必须处理两件事：

1. 非原特征 \(L(\chi,s)\) 与原特征 \(L(\chi^*,s)\) 之间差一个有限 Euler 乘积；
2. 这个有限乘积在 \(\operatorname{Re}s>1/2\) 时没有零点。

本章只做这两件事。它不重新证明原特征的零自由，也不把 `ZeroFreeAll` 当作已经无条件的定理。全章使用如下来源标签：

- **[P]** 本章可写出的数学推导；
- **[I]** 来自源码接口或条件包的输入；
- **[C]** 经典外部结论。

## 18.2 原特征与非原特征

设 \(N\ge1\)，\(\chi\) 是模 \(N\) 的 Dirichlet 特征，\(\chi^*=\chi_{\mathrm{prim}}\) 是它的原特征，导子为 \(N^*\mid N\)。经典 change-of-level 公式写成
\[
L(\chi,s)=L(\chi^*,s)\prod_{p\in\mathcal P(\chi)}\left(1-\chi^*(p)p^{-s}\right),
\tag{18.1}
\]
其中 \(\mathcal P(\chi)\) 是 \(N/N^*\) 的素因子集合，乘积有限。**[C]** 这是原特征分解的标准公式；在源码中对应 `DirichletCharacter.LFunction_changeLevel`。本章只使用它的有限乘积形式，不重证函数方程。

若 \(\chi=\chi^*\)，乘积为空，公式退化为恒等式。

## 18.3 单个 Euler 因子非零

**引理 18.1（因子非零）** 设 \(p\) 为素数，\(\psi\) 为模 \(N^*\) 的原特征，且 \(\operatorname{Re}s>1/2\)。则
\[
1-\psi(p)p^{-s}\ne0.
\tag{18.2}
\]

**证明 [P].** 若不然，\(\psi(p)p^{-s}=1\)。取模，
\[
|\psi(p)p^{-s}|=|\psi(p)|\,p^{-\operatorname{Re}s}.
\]
Dirichlet 特征满足 \(|\psi(p)|\le1\)；又 \(p\ge2\)、\(\operatorname{Re}s>1/2>0\)，故
\[
|\psi(p)p^{-s}|\le p^{-\operatorname{Re}s}<1.
\]
这与模等于 \(1\) 矛盾。证毕。

这里只使用 \(\operatorname{Re}s>0\)，所以 \(1/2\) 的条件是充分的，不是必要的。因子非零不要求 \(\psi(p)\ne0\)：即使 \(\psi(p)=0\)，左边也是 \(1\)。

## 18.4 有限乘积非零

**引理 18.2（有限 Euler 乘积非零）** 在引理 18.1 的条件下，式 (18.1) 中的有限乘积
\[
\mathcal E_\chi(s):=\prod_{p\in\mathcal P(\chi)}\left(1-\chi^*(p)p^{-s}\right)
\]
非零。

**证明 [P].** 有限个非零复数的乘积非零。逐因子应用引理 18.1。证毕。

## 18.5 从原特征到非原特征

**定理 18.3（`ZeroFreeAll → EveryCharacter` 的 Euler 因子步骤）** 假设对每个原特征 \(\psi\) 和每个 \(s\) 满足
\[
\operatorname{Re}s>\frac12,
\qquad L(\psi,s)\ne0,
\tag{18.3}
\]
则对每个正整数模 \(N\)、每个模 \(N\) 的特征 \(\chi\) 和每个 \(s\)，只要
\[
\operatorname{Re}s>\frac12,
\qquad \chi\ne\mathbf 1\ \text{或}\ s\ne1,
\tag{18.4}
\]
就有
\[
L(\chi,s)\ne0.
\tag{18.5}
\]

**证明 [P].** 固定 \(\chi\)。令 \(\chi^*\) 为其原特征。由 (18.1)，
\[
L(\chi,s)=L(\chi^*,s)\mathcal E_\chi(s).
\]
由 (18.3)，\(L(\chi^*,s)\ne0\)——这里 \(\chi^*\) 是原特征，且 \(\operatorname{Re}s>1/2\)。由引理 18.2，\(\mathcal E_\chi(s)\ne0\)。两个非零复数之积非零，得到 (18.5)。证毕。

注意定理 18.3 的假设 (18.3) 比结论 (18.5) 少了主特征在 \(s=1\) 的例外。这不是遗漏：原特征层面的零自由陈述 `ZeroFreeAll` 在源码中是一个独立命题，`EveryCharacter` 的主特征例外由下游包装处理。定理 18.3 只是把原特征的非零性传输到非原特征；它不替 `ZeroFreeAll` 补主特征在 \(s=1\) 的处理。

## 18.6 主特征 \(s=1\) 的位置

若 \(\chi=\mathbf 1\) 且 \(s=1\)，则 \(L(\chi,s)\) 有极点，不能断言非零。式 (18.4) 的析取条件正是为此保留的。处理方式是：

- 在 `EveryCharacter` 的定义中直接保留 \((\chi\ne1\lor s\ne1)\)；
- 在 zeta 主链中把 \(s=1\) 作为形式化定义的例外；
- 若要把 \(L(\mathbf 1,\cdot)\) 写成 \((s-1)\zeta(s)\) 的有限倍数，则在 \(s=1\) 填值 \(1\)，不让极点进入零点集合。

**[I]** 源码中的 `PChar`、`PChar.of` 和 `changeLevel` 负责原特征化与量词包装；本稿没有把 `PChar` 的全部字段重写成教科书定义，只使用其已确认的接口含义。

## 18.7 与第 17 章的接口

第 17 章给出 `WindowHyp ⇒ ZeroFree`；第 18 章给出
\[
\operatorname{ZeroFreeAll}\Longrightarrow \operatorname{EveryCharacter}
\]
的 Euler 因子部分。这里的 `ZeroFreeAll` 仍是第 19 章要组装的全局输入，不能把第 18 章误读为“已经证明了所有特征的零自由”。

链上的准确关系是：
\[
\boxed{
\text{第 17 章：单个 }F\text{ 的 }ZeroFree
\;\longrightarrow\;
\text{第 19 章：原特征 }ZeroFreeAll
\;\longrightarrow\;
\text{本章：非原特征 }EveryCharacter.
}
\]

## 18.8 本章的边界

- **[P]** 式 (18.1) 的有限乘积形式、引理 18.1–18.2、定理 18.3 的乘法传输。
- **[C]** change-of-level 公式与 Dirichlet 特征模长界。
- **[I]** `ZeroFreeAll` 本身；它的来源仍是第 9 章的条件组装，不是本章证明的。
- **[F]** 若 `ZeroFreeAll` 中主特征在 \(s=1\) 的处理与 `PChar` 的具体定义不一致，需要回到源码逐字段核对；本章不把该细节伪装成已解决。
