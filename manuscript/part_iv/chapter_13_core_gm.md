# 第 13 章 `core_gm` 与窗口上界

## 13.1 最终路径上的上界引理

**定理 13.1（`core_gm`）** 设 \(0<\varepsilon\)，\(\Lambda\) 为一个 `Level`。若：

- `EAtH` 给出第 10 章的误差接口；
- `CoreAtH` 给出第 11 章的尺寸/预算数据，且 `C.eDiv≤eD`、`C.eLoss≤eL`；
- \(eD+eL\ge0\) 由 `CoreAtH` 的 `Dd.a` 下界与 `w5` 推出，不是额外假设；

则存在 \(x_1>0\)，使对所有 \(x\ge x_1\)，
\[
\Lambda.Gm(x)
\le x^{1/2+(eD+eL+7)\varepsilon}.
\tag{13.1}
\]

**[I]** 这两个前提不是本章从算术数据重新证明的；它们由最终路径上的
`supplyOfAdm` 与 `shapeWin` 构造。`EAtH` 的六个字段由
`hostOfField + boundedTw` 装配；`CoreAtH` 由 `ChainTied` 经
`tiedCore_of_chainTied` 重装；`ChainTied` 由 `FamilyClassConnected` /
`shapeWin` 构造。**[P]** 在前提给定后，从 (13.1) 的指数拆分和阈值选择是可写出的。

## 13.2 三个阈值

证明先取三个“最终成立”的界：

1. `ch_core` 的阈值 \(x_1^{\mathrm{core}}\)；
2. `large_x_eventually` 的阈值 \(x_2\)；
3. \(x^\varepsilon\ge1+4\Lambda.o\) 的阈值 \(x_3\)。

然后令
\[
x_1=\max\left(x_1^{\mathrm{core}},\max(x_2,x_3)\right).
\tag{13.2}
\]
三个阈值只影响“从多大 \(x\) 开始”，不影响最终指数。这一点是本章最重要的结构信息。

## 13.3 `CErr` 的第一份 3

`ch_core` 的输入指数取
\[
C_{\mathrm{in}}=\max(eD+eL,0)+3.
\tag{13.3}
\]
在 `CoreAtH` 的见证下可推出 \(eD+eL\ge0\)，所以
\[
C_{\mathrm{in}}=eD+eL+3.
\tag{13.4}
\]
`CErr` 的展开给出
\[
CErr(C)=C.eDiv+C.eLoss+1+1+1.
\tag{13.5}
\]
再由 \(C.eDiv\le eD\)、\(C.eLoss\le eL\)，
\[
CErr(C)\le eD+eL+3.
\tag{13.6}
\]
于是
\[
x^{CErr(C)\varepsilon}
\le x^{(eD+eL+3)\varepsilon}.
\tag{13.7}
\]
这就是第一份 3。

## 13.4 `ch_core` 的输出

`ch_core` 的结论是
\[
GmA\le x^{1/2+(C_{\mathrm{in}}+3)\varepsilon}+SigA.
\tag{13.8}
\]
代入 (13.4)：
\[
GmA\le x^{1/2+(eD+eL+6)\varepsilon}+SigA.
\tag{13.9}
\]
第二个 3 来自第 12 章的 `proposition_size_bound`；它把 \(C+21/8\) 通过 \(x^{3\varepsilon/8}\) 收成 \(C+3\)。因此 (13.9) 的指数已经是 \(eD+eL+6\)。

## 13.5 `SigA` 的界

第 12 章之外的 `sigA_le` 给出
\[
SigA\le4\Lambda.o\,x^{1/2+\varepsilon}.
\tag{13.10}
\]
这个 \(4\Lambda.o\) 来自加法特征群的基数：
\[
|\mathrm{PsiA}(\varphi.A_0)|=4\varphi.o,
\tag{13.11}
\]
而 `Frame` 的指数 \(\varphi.o\) 与 \(\Lambda.o\) 对齐（`EAtH.o_eq`）。

## 13.6 吸收系数，得到 7

由 (13.2)，对 \(x\ge x_3\)，
\[
x^\varepsilon\ge1+4\Lambda.o.
\tag{13.12}
\]
把 (13.10) 放大到与 (13.9) 同一指数：
\[
4\Lambda.o\,x^{1/2+\varepsilon}
\le4\Lambda.o\,x^{1/2+(eD+eL+6)\varepsilon}.
\tag{13.13}
\]
两项相加：
\[
GmA\le(1+4\Lambda.o)\,
x^{1/2+(eD+eL+6)\varepsilon}.
\tag{13.14}
\]
再用 (13.12)：
\[
GmA\le x^{\varepsilon}\,
x^{1/2+(eD+eL+6)\varepsilon}
=x^{1/2+(eD+eL+7)\varepsilon}.
\tag{13.15}
\]
这就是 (13.1)。最后一份 1 的作用不是新的数学估计，而是把 \(1+4\Lambda.o\) 这个与 \(x\) 无关的系数吸进一个完整的 \(x^\varepsilon\)。

## 13.7 指数 7 的账本

最终指数可以写成
\[
\frac12+\bigl((eD+eL+3)+3+1\bigr)\varepsilon.
\tag{13.16}
\]
对应关系是：

| 组成 | 来源 | 作用 |
|---|---|---|
| \(eD+eL\) | `CoreAtH` 的除法/损失预算 | 记录误差窗口的宽度 |
| 第一个 3 | `CErr=C.eDiv+C.eLoss+3` | 显式公式误差的三项 |
| 第二个 3 | `proposition_size_bound` 的 \(13/8+1+3/8\) | 尺寸估计收成幂次 |
| 最后的 1 | \(x^\varepsilon\ge1+4\Lambda.o\) | 吸收 `SigA` 的系数 |

`K,KBig,cHH,eK,CL` 不进入这张表。它们只改变 \(x_1\) 或 `LargeX` 的阈值。

## 13.8 为什么不能把 `core_gm` 当成 RH 证明

`core_gm` 的输出是一个加权 Chebyshev 上界：
\[
\Lambda.Gm(x)\le x^{1/2+(eD+eL+7)\varepsilon}.
\tag{13.17}
\]
它还没有：

- 变成幂窗口 `WindowHyp`；
- 变成对数窗口 `WindowHypU`；
- 构造成 `PoleData`；
- 通过 Landau 极点排除得到 `ZeroFree`。

这些在第 14–17 章完成。把 (13.17) 直接写成“零点实部小于 \(1/2\)”会跳过四章。

## 13.9 `core_gm` 在最终路径上的位置

本定理的证明体是
\[
\text{EAtH}+\text{CoreAtH}
\Longrightarrow
\Lambda.Gm(x)\le x^{1/2+(eD+eL+7)\varepsilon}.
\tag{13.18}
\]

`EAtH` 与 `CoreAtH` 都是最终路径上的内部结构，不是 `Main.lean` 的参数：

- `EAtH` 由 `supplyOfAdm` 的末尾装配，具体是
  `hostOfField` 给 `Shares`、`boundedTw` 给 `bdG/bdL`；
- `CoreAtH` 由 `ChainTied` 经 `tiedCore_of_chainTied` 重装；
- `ChainTied` 由 `FamilyClassConnected` 给出，而 `FamilyClassConnected`
  由 `TopG` 给出，`TopG` 由 `shapeWin` 从 `HypsAlt` 构造。

所以 (13.18) 的左侧在源码里有具体证明项。上一版把它写成“Part IV 替代路线，
源码最终路径不经过 `core_gm`”，这是错误的；`zeroFreeAll_of_topG` 的
`level_gm_le_on_family_scales` 明确调用 `windowInequality_of_artinInputs`
和 `core_gm`。

仍要保留的边界是：本稿没有 `lake build`，没有 kernel replay；`shapeWin` 的
`topDesWin` 九项合成已逐项重写（第 8 章），但九项各自的内部证明体（
`link_g`、`link_eta`、`link_irr`、`link_brest`、`link_alt`、`link_gl`、
`link_ex`）仍只到签名与调用点。因此可以说“最终路径经过 `core_gm`”，
也可以说“`ChainTied` 的来源已定位到九项”，但不能说“九项内部的每个估计
都已被本机独立核验”。

## 13.10 最终路径上的具体常数

`shapeWin` 与 `shape_closed_link_n_of_green` 都调用

```lean
topDesWin ... 2 3 2 0 ...
```

其中 `Cabs=2`、`C0=3`、`eD=2`、`eL=0`。因此最终路径不是抽象的
`eD+eL`，而是

\[
\Lambda.Gm(x)\le x^{1/2+9\varepsilon}.
\tag{13.19}
\]

若论文的最终陈述要写成 `1/2+ε`，必须在最后一步把外部 `ε` 重参数化为
`ε/9`，或另选一组更紧的 `eD,eL`。源码的 `shapeWin` 本身给的是 `(2,0)`；
这一点不能从“通用 `core_gm` 允许任意 `eD,eL`”反推回去。

`large_x_eventually` 的来源也已锁定：`CoreGm.lean` 的传递 import 闭包中
只有 `Formalism.LFunctionChainParameters.LErr.large_x_eventually`
（`SubThreeMulLogTwoLe.lean:319`），不包含同名的
`OneLeThresholdMulPowers.lean:867`。两者证明同一个 `LargeXEv`，但最终路径
用的是前者。

## 13.11 本章的状态

- **[P]** 从 `ch_core`/`sigA_le` 到 (13.1) 的指数推导；阈值 \(x_1,x_2,x_3\) 的组织；7 的逐项分解。
- **[I]** `EAtH`、`CoreAtH`、`large_x_eventually`、`ch_core`、`sigA_le` 的前提。
- **[C]** `CoreGm.lean:12-74` 的证明体；本稿按行重建，不做本机 kernel 回放。
- **[F]** 未做 `lake build`/kernel replay。`core_gm` 在最终路径上；`shapeWin`
  的九项合成已重写，但 `EAtH` 与 `CoreAtH` 的内部构造项、九项各自的证明体
  仍未逐行重写，因此仍不能声称完成全链 kernel 核验。
