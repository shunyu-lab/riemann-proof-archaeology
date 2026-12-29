# 第 21 章 最终定理

## 21.1 五个标题陈述

固定源码在 `Main.lean` 中给出五个标题定理。它们的数学内容是：

1. **Riemann Hypothesis（Mathlib 形式）**：
\[
\forall s\in\mathbb C,\quad
\zeta(s)=0,\quad
s\notin\{-2,-4,-6,\ldots\},\quad
s\ne1
\Longrightarrow \operatorname{Re}s=\frac12.
\tag{21.1}
\]

2. **显式零点陈述**：与 (21.1) 等价，写成 `RiemannZetaZerosOnLine`。

3. **全体 Dirichlet 特征右半平面非零**：
\[
\forall N>0,\ \forall \chi\ \text{模 }N,\ \forall s,\quad
\frac12<\operatorname{Re}s,\quad
(\chi\ne1\lor s\ne1)
\Longrightarrow L(\chi,s)\ne0.
\tag{21.2}
\]

4. **全体 Dirichlet 特征临界带零点**：
\[
\forall N>0,\ \forall \chi\ \text{模 }N,\ \forall s,\quad
0<\operatorname{Re}s<1,\quad L(\chi,s)=0
\Longrightarrow \operatorname{Re}s=\frac12.
\tag{21.3}
\]

5. **原特征临界带零点**：把 (21.3) 量词限制到原特征 \(\chi\)。

源码对应：
```lean
theorem riemannHypothesis : RiemannHypothesis := rhOfAll
theorem riemannZeta_eq_zero_re : RiemannZetaZerosOnLine := rhOfAll
theorem LFunction_ne_zero_of_half_lt_re : DirichletLNonvanishingRightOfHalf := allChi
theorem LFunction_eq_zero_re : DirichletLZerosOnLine := claimAll.2.1
theorem LFunction_eq_zero_re_of_isPrimitive : PrimitiveDirichletLZerosOnLine := critAll
```
**[C]** 这些定义与 Mathlib/项目 `Statements.lean` 的写法一致；本稿只翻译，不改写形式化陈述。

## 21.2 组装链

最终证明的组织可以写成一条链：
\[
\boxed{
\begin{aligned}
&\text{Green}+\text{VWin}+\text{Hyps}
\Longrightarrow \operatorname{ZeroFreeAll}\\
&\Longrightarrow \operatorname{EveryCharacter}\\
&\Longrightarrow \zeta\text{ 右半平面非零}\\
&\Longrightarrow \text{函数方程反射}\\
&\Longrightarrow \text{Riemann Hypothesis}.
\end{aligned}}
\tag{21.4}
\]
其中第一行是第 9 章的条件组装，第二行是第 18–19 章的 Euler 因子/量词包装，第三行是第 19 章的特例化，第四行是第 20 章的反射。

`EveryCharacter` 同时给出 (21.2) 和 (21.3) 的右半平面部分。`Claim.strip` 再用原特征化与逆特征反射补出临界带左半部分。`Claim.zeta` 是 `Claim.strip` 在模 \(1\) 的 zeta 特例。最后 `claimAll` 把它们打包成
\[
\operatorname{Claim.HalfPlane}
\land \operatorname{Claim.Strip}
\land \operatorname{Claim.Zeta}.
\tag{21.5}
\]

## 21.3 为什么 (21.3) 需要额外的反射

(21.2) 只覆盖 \(\operatorname{Re}s>1/2\)。临界带内还可能有 \(\operatorname{Re}s<1/2\) 的零点。第 20 章用 completed L 函数方程把这样的零点反射到 \(\operatorname{Re}(1-s)>1/2\) 的右半平面，再用 (21.2) 排除。非原特征用第 18 章的有限 Euler 因子化到原特征。

这条路径与 zeta 的 `rh_of_right` 是同一模板，但常数因子不同：zeta 用 \(2(2\pi)^{-(1-s)}\Gamma(1-s)\cos(\pi(1-s)/2)\)，Dirichlet 用 \(\Gamma_\psi\) 与对偶特征。不能把 zeta 的余弦因子直接搬到 L 函数上。

## 21.4 源码层与本稿重建层的准确结论

源码 `Main.lean` 的最终定理是无参数的：

```lean
theorem riemannHypothesis : RiemannHypothesis := rhOfAll
```

`rhOfAll` 由 `MainTheorems.lean` 的 `rh_of_every allChi` 给出，`allChi` 由
`MainConclusion.lean` 的 `everyCharacter` 给出；`everyCharacter` 再由
`everyCharacter_of_row` 与 `galoisLocalGlobalStrong_recParameter` 装配。
完整路径不是四步，而是
\[
\boxed{
\begin{aligned}
&\text{Row0b}
\Rightarrow \text{VWin}
\Rightarrow \text{HostExW}(3/2,GChi)\\
&\quad \Rightarrow \text{TopG}
\Rightarrow \text{FamilyClassConnected}
\Rightarrow \text{ChainTied}\\
&\quad \Rightarrow \text{CoreAtH}
\Rightarrow \text{core\_gm}
\Rightarrow \text{ZeroFreeAll}\\
&\quad \Rightarrow \text{EveryCharacter}
\Rightarrow \text{RH}.
\end{aligned}}
\tag{21.6}
\]

这里没有 `O1`/`O2` **参数**：`VWin` 由 `vwin_of_row` 从 `Row0b` 造出；
`HostExW` 由 `supplyChi` 从 `VWinAt` 造出；`EAtH` 的 `bdG/bdL` 由
`hostOfField` 与 `boundedTw` 供给；`ChainTied` 由 `FamilyClassConnected`
给出，而 `FamilyClassConnected` 由 `TopG` 给出，`TopG` 由 `shapeWin`
构造。

但上一版说“本稿第 10–13 章是替代路线，源码最终路径不经过
`EAtH/CoreAtH/ChainTied/core_gm`”，这是错的。`zeroFreeAll_of_topG` 的
`Tied` 就是 `ChainTied`，`level_gm_le_on_family_scales` 又经
`windowInequality_of_artinInputs` 调用 `core_gm`。正确的结论是：

\[
\boxed{
\begin{aligned}
&\text{源码声明层：RH 是无参数定理；}\\
&\text{证明体内部：O1/O2 作为构造项被填充。}
\end{aligned}}
\tag{21.7}
\]

不是

\[
\operatorname{O1}\land\operatorname{O2}\Longrightarrow\operatorname{RH},
\tag{21.8}
\]

后者把构造项写成了外部假设。源码中没有 `axiom`、`sorry`、`admit`、
`opaque` 或 `unsafe`；但也没有本机 `lake build`、kernel replay 或
`#print axioms`，因此“源码声明层无参数”不等于“已独立验证的数学定理”。

## 21.5 与五个标题定理的对应

- (21.1) / `riemannHypothesis`：由 `rhOfAll` 调用 `rh_of_every allChi`；
- 显式零点版：同一 `rhOfAll`，定义等价；
- (21.2) / `LFunction_ne_zero_of_half_lt_re`：`allChi` 即 `EveryCharacter`；
- (21.3) / `LFunction_eq_zero_re`：`claimAll.2.1`，走 `Claim.strip`；
- 原特征版：`critAll`，走 `Formalism.VW.critLine`。

**[P]** 这些包装关系是直接函数应用，不引入新的解析估计。**[C]** `Main.lean`、`MainTheorems.lean` 与 `MainConclusion.lean` 的调用链。**[I]** 本稿已把 `vwin_of_row → supplyChi → TopG → ChainTied → core_gm` 的主脊重写；`core_gm` 的 74 行与 `shapeWin` 的 `topDesWin` 九项合成已逐行重建，九项各自的证明体与 `EAtH/CoreAtH` 的内部字段仍未逐行重写。

## 21.6 最终审计清单

一份可交付的完整稿必须在同一页上回答以下问题：

1. `ZeroFreeAll` 的 `PChar` 量词是否包含主特征？若包含，\(s=1\) 如何处理？
2. `EveryCharacter` 的 \((\chi\ne1\lor s\ne1)\) 是否在所有下游包装中保留？
3. `rh_of_every` 是否只使用 zeta 的 \(N=1,\chi=1\) 特例？有没有把 L 函数的右半平面非零误当成 zeta 的？
4. `rh_of_right` 的左半平面分支是否显式排除了 \(s=0\) 和负偶数？
5. `Claim.strip` 的逆特征反射是否要求原特征？非原特征是否已经由 change-of-level 处理？
6. `core_gm` 的指数 7 是否与第 10–13 章的 `eD,eL,CErr,SigA` 一致？最终路径取 `eD=2,eL=0`，所以是 `1/2+9ε`；若要 `1/2+ε`，最后一步必须重参数化 `ε`。
7. 摘要、第 1、2、8、9、10–13、21 章是否都把“源码最终路径”与“证明体内部构造义务”分开？

前 5 项已能在正文写出；第 6 项是最终路径上的账单层，已按 `EAtH + CoreAtH → core_gm` 重建，并锁定 `(eD,eL)=(2,0)`；第 7 项在本轮已改写第 0–2、8–13、21 章与摘要。仍未完成的是 `topDesWin` 九项各自的证明体、`EAtH/CoreAtH` 的内部字段，以及 Lean 编译/kernel replay。

## 21.7 本章的状态

- **[P]** 五个标题陈述的翻译、包装关系和“右半平面 + 反射”的最终组织。
- **[C]** `Statements.lean`、`Main.lean`、`MainTheorems.lean`、`MainConclusion.lean` 与 `RowSrc.lean` 的调用链；`ZeroFreeAllOfTopG.lean` 的 `ChainTied/core_gm` 路径。
- **[I]** 本稿已把 `vwin_of_row → supplyChi → TopG → ChainTied → CoreAtH → core_gm` 的主脊重写；`core_gm` 74 行与 `shapeWin` 的 `topDesWin` 九项合成已逐行重建；九项各自的证明体与 `EAtH/CoreAtH` 的内部字段仍未逐行重写。
- **[F]** 未做 `lake build`、kernel replay、`#print axioms`。O1/O2 不是 `Main.lean` 的外部参数，但它们是最终路径上的内部构造义务；不能因为“无参数”就宣称全链已独立核验。
