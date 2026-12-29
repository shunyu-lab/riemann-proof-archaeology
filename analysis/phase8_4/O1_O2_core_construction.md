# Phase 8.4 · O1/O2 Core Construction

> **2026-11-25 后续修正。** 本文展开的是 `JointWin/ThmBc/Counts` 与 `linkCore` 这条**第二条供给/构造路线**，不是 `Main.lean` 的最终路径。随后对源码最终路径的审计发现：`Main.lean` 的 `riemannHypothesis` 无参数，`everyCharacter` 走 `vwin_of_row → supplyChi → TopG → ChainTied → CoreAtH → core_gm`；`VWin` 由 `Row0b` 直接给出，`EAtH` 由 `hostOfField + boundedTw` 装配，`ChainTied` 由 `shape_of` 构造。因此 O1/O2 是最终路径上的**内部构造义务**，不是外部假设；本文的 `JointWin/ThmBc/Counts` 与 `linkCore` 只是第二条路线。详见 `source_final_path_audit.md`。

日期：2026-11-25  
对象：固定提交 `7cbf7a0c32fca1badf05931879a37c3f8a2b03b4` 的完整上游树。  
方法：取回完整 `src` 树，按声明逐层展开；不做 Lean 编译、kernel replay 或 `#print axioms`。

## 1. 先纠正两个旧判断

### 1.1 `VWinAt/HostExW` 不是“定义缺失”

旧镜像只有 96 个 Lean 文件，因此只看到调用。完整树里有定义：

- `src/Development/AutomorphicArithmetic/CharacterBoxes/ExistsPageN.lean:44`：`def VWinAt`；
- `src/Development/AbelianVarietyTheory/Definitions/GlobalTwisting/ThinScalesIffHostBound.lean:120`：`def HostExW`；
- `src/Formalism/SharpRestriction/RamificationFrobenius/TotientGaloisClasses/Analytic.lean:163`：`structure HostConditions`。

所以 O2 的性质变了：它不再是“没有定义可写”，而是“定义背后的存在性定理没有逐条证成”。

### 1.2 O2 不是 theta 接口缺口

`VWinAt` 的定义使用：

- `PageN`：页面指数；
- `WinPair`：一对同余素数；
- `IsChiField`：把特征和素数对嵌入 CM 分圆域；
- `VVle`：Tate–Shafarevich 长度和；
- `VAt`：逐 CM 域的 Sha 长度界。

这条链是 Galois 上同调/高度算术，不是 theta 积分。theta/Howe–Siegel–Weil 接口属于第 7 章的 `EveryCharacter` 文献路线，和 `VWinAt` 不是同一层。把 O2 说成“theta 文献未核实”会把两个独立缺口混在一起。

## 2. O2 的精确构造阶梯

### 2.1 目标命题

\[
\operatorname{VWin}
:=
\forall \psi,\ \operatorname{VWinAt}(\psi,401).
\]

`VWinAt` 的精确内容是：对每个 \(0<\varepsilon<1/52\)、每个页面函数 \(e\)、每个足够大的 \(X\)、每个 `WinPair` 素数对 \(q,d\)，存在一个 \(Y\)-窗口，使窗口内每个 CM 域的 Sha 长度满足

\[
\operatorname{VVle}\bigl(E,\lfloor x^{401}\rfloor,\sqrt{\exp(x^\varepsilon)}\bigr).
\]

参数 \(401\) 只是截断高度 \(t(x)=\lfloor x^{401}\rfloor\)，不是窗口长度。

### 2.2 第一层：`JointWin + ThmBc ⇒ VWinAt`

源码给出

\[
\operatorname{JointWin}(Ct)+\operatorname{ThmBc}(Ct)
\Rightarrow
\operatorname{VWinAt}(\psi,Ct),
\]

即 `vwinAt_of_joint`（`AdmissibleOfPageN.lean:41`）。其中：

- `JointWin Ct` 要求对每个 \(\psi,\varepsilon,e,t\)，存在 \(J,C,P,X_0\)，使每个满足 `PrimePair` 和 `log(qd)≤X^{ε/(4J)}` 的 \(q,d\)，都有一个 \(Y\)-窗口，窗口内同时成立 `BaAt` 与 `HVAt`；
- `ThmBc Ct` 要求存在常数 \(C\)，使每个 CM 域满足 `VVminusLe` 的 `minusBound` 界。

`vwin_of_joint` 再把逐特征版本提升为 `VWin`。

### 2.3 第二层：`ThmBab + ThmBcFree + Counts ⇒ VWin`

`vwin_of_counts`（`JointWinOfCounts.lean:32`）给出更具体的充分条件：

\[
\operatorname{ThmBab}(K,401)
+\operatorname{ThmBcFree}
+\operatorname{CountI}
+\operatorname{CountII}
+\operatorname{CountIII}
+\operatorname{CountV}
+\operatorname{CountZ}
+\text{Poitou–Tate 对偶}
+\text{局部有限性/局部 Tate 对偶}
+\operatorname{LemmaK}
\Rightarrow
\operatorname{VWin}.
\]

分解：

- `ThmBab K 401` 由 `thmBab_of_lemmaK` 从 `LemmaK` 推出；该定理还需要 Poitou–Tate 对偶、`LocalFinitenessK`、`LocalTateDualityK` 与 `FerreroWashington`；
- `ThmHV` 由 `PointHV` 与计数输入推出；
- `JointWin 401` 由 `jointWin_of` 从 `ThmBab` 与 `ThmHV` 推出；
- `ThmBc 401` 由 `ThmBcFree` 与 `thmBc_iff` 推出；
- `ThmBcFree` 可由 `PsiBound` 经 `thmBcFree_of` 推出（`ThmBcOfPsiBound.lean:295`）。

### 2.4 第三层：`HostExW` 与 `supplyChi`

`HostExW la P` 要求：对每个小 \(\varepsilon\)，存在常数 \(CT_2,C_8,C_5,c_6,C_b,x_0\) 和一个尺度集合 \(S:\operatorname{Scales}(la)\)，使每个 \(s\in S\) 都有秩数据 \(R\)、host \(H\)、素数 \(q_0\)，满足 `RankVal`、`HostGood` 和 \(P\)。

`HostGood` 的核心字段：

- `HostVal`：`PairWin/PairRow` 的素数对；`TT/T2` 基数界；`pde,pde'` 的幂界；`g_i` 的 \((kb)^8\) 界；`Lw/ccK/splitBound` 对齐；
- `HostArith`：`g_i` 的 CM 平方根；`g_i≡1` 于 `QS*q*d`；`pde,pde'` 的素理想个数等于域次数；`levelPrimes` 全分裂；
- `secondSet_card_lower_bound`、`4 Lw T2.card ≤ n0`；
- `QDq`、`BoxW`、`|dlogH|≤x^ε`、`ThinOK`、`BadOK`；
- `BB` 不相交；`π` 的 CM/模条件；`q0` 的素性与同余。

`supplyChi` 的目标是

\[
\forall \psi,\quad
\operatorname{VWinAt}(\psi,401)
\Rightarrow
\operatorname{HostExW}(3/2,(GChi\ \psi).req),
\]

其中
\[
(GChi\ \psi)(s,\varphi,H,TT,t)
=
\operatorname{EAtH}(\operatorname{Level.cyc}\psi,H_{\rm raw},TT,s.x,s.\varepsilon,4)
\land
\operatorname{VVle}(H.E,t,\sqrt{s.b}).
\]

中间定理 `supplyOfAdm` 需要：

1. `VWinAt ψ 401`：给出 `winPairs` 与 `VVle` 窗口；
2. `hostOfField`：给出 `HostGood` 与 `Shares`；
3. `admissibleClassesTwistedChar`：给出每个 \(\varepsilon\) 的 \(x_0,s,\varphi,H_0\)，满足秩、`KerChi`、`admitted`；
4. `boundedTw`：从 `HostGood + PairGood + TwistForm + ψ.N∣H.QS` 给出 `bdG`/`bdL`。

因此 `supplyChi` 的准确形式是：

\[
\operatorname{VWinAt}
+\operatorname{hostOfField}
+\operatorname{admissibleClassesTwistedChar}
\Rightarrow
\operatorname{HostExW}(3/2,GChi).
\]

这里没有“\(401\) 转成 \(3/2\)”的换算。`401` 是 Sha 截断指数，`3/2` 是 `Scales la` 的尺度指数；两者独立。

## 3. O1 的精确构造阶梯

### 3.1 目标命题

O1 的目标不是“证明某个单一账单”，而是把下列链条逐层接上：

\[
\text{host 分析数据}
\Rightarrow
\operatorname{EAtH}
\Rightarrow
\operatorname{CoreAtH}
\Rightarrow
\operatorname{core\_gm}.
\]

### 3.2 `EAtH` 的两条构造路线

**路线 A：`HostConditions`。**

`EAtH.explicit_formula_error_of_host_conditions` 证明：

\[
\operatorname{HostConditions}(T,\kappa,X,x,H)
+\operatorname{Shares}(TT,x^{-1+\varepsilon})
+0\le\kappa.C
+\operatorname{InRange}(X,x,\varphi.e)
\Rightarrow
\operatorname{EAtH}(T.\operatorname{level}\varphi.o,H,TT,x,T.\varepsilon,\kappa.C T.J).
\]

`HostConditions` 的五个字段是：

- `kept`：`KeptInXp`；
- `a`：`ChebyshevCharacterBound`；
- `b`：`LogDerivativeBound`；
- `c1`：`BoundedCharsPointwise`；
- `e`：`ExceptionalCharacterKept`。

**路线 B：`boundedTw`。**

在 `supplyOfAdm` 中，`EAtH` 的 `bdG`/`bdL` 不是从 `HostConditions` 来，而是从

\[
\operatorname{HostGood}
+\operatorname{PairGood}
+\operatorname{TwistForm}
+\psi.N\mid H.QS
+\bigl(\forall l\text{ prime},\ l\mid H.QS\Rightarrow l\mid 2\psi.N\bigr)
\]

经 `boundedTw` 得到。`kept/ps/o_eq/shares` 由 `hostOfField` 与 `admissibleClassesTwistedChar` 供给。路线 B 是 `supplyChi` 的实际路线。

### 3.3 `CoreAtH`

`CoreAtH` 是存在性数据包，见证包括：

- `U0,tr,W,Top,m,f,Dd,C,Xpp,ell,N,T2,a,w,eT,eP,η,X',θ`；
- `HostAddCharCompatible`；
- `Dd.x=x`、`Dd.ε=eps`、`C.eDiv≤eD`、`C.eLoss≤eL`、`C.cHH≤cHH`；
- `IdentU`、`SizeData₂`、`ErrWindows`、`BNBoundsU`、`SizesA`、`ThinScales`、`CostWindows`、`RestSize`；
- `T2⊂A0`。

它的证明不是一条不等式，而是“造出这组数据并逐字段验证”。

### 3.4 `ChainTied` 与 `linkCore`

`ChainTied` 把同一套数据打包成四张表：

- `TiePts`：点与族指标；
- `TieGlobal`：窗口参数；
- `TieLocal`：局部秩/对偶测度/局部高度/分歧；
- `TieArith`：算术集合与 `ell`。

`tiedCore_of_chainTied` 只做字段重排，不新增不等式。

`ChainTied` 的实际构造在 `linkCore`：它从

\[
\operatorname{CountF},\operatorname{SlopesMF},\operatorname{SlopesNF},
\operatorname{LatF},\operatorname{NodesF},\operatorname{FrameF},
\operatorname{LossFS},\operatorname{CharF},\operatorname{WinF},
\operatorname{ChosenTT},\operatorname{ChosenQD},\operatorname{ChosenThin},
\operatorname{LinkIRR},\operatorname{LinkDIV}
\]

造出 `ChainTied`。`LinkGLOBAL7` 再把

\[
\operatorname{WeightVectorSmallSharesSeven}
+\operatorname{GlobalTheoremInputs}
\]

接到 `ChainTied`。所以 O1 不是“一个可除性比较”，而是一束族级几何/算术条件。

### 3.5 `core_gm`

`core_gm` 只消费 `EAtH + CoreAtH`，输出

\[
\Lambda.Gm(x)\le x^{1/2+(eD+eL+7)\varepsilon}.
\]

它的证明是本节唯一已经完全展开的部分：`ch_core + ch_top + large_x_eventually + charsA + gmA_eq + sigA_le` 的实数指数账。

## 4. 两条线的依赖交叉

| 层 | 目标 | 主要输入 | 现有声明 | 缺口 |
|---|---|---|---|---|
| O1a | `EAtH` | `HostGood/PairGood/TwistForm/Shares` 或 `HostConditions` | `boundedTw`、`EAtH.explicit_formula_error_of_host_conditions` | 输入包的算术来源 |
| O1b | `CoreAtH` | `ChainTied` | `tiedCore_of_chainTied` | 只重排字段 |
| O1c | `ChainTied` | `linkCore` 的 14 族条件 | `linkCore`、`LinkGLOBAL7` | 族级几何/算术条件 |
| O1d | `core_gm` | `EAtH+CoreAtH` | `core_gm` | 已完成 |
| O2a | `VWinAt` | `JointWin+ThmBc` | `vwinAt_of_joint` | `ThmBcFree/JointWin` |
| O2b | `HostExW` | `hostOfField` | `hostOfField`、`HostGood` | `shortNorm/smallOne` |
| O2c | `supplyChi` | `VWinAt+hostOfField+admissible` | `supplyChi`/`supplyOfAdm` | `admissibleClassesTwistedChar` |
| O2d | `ZeroFreeAll` | `TopG+HostExW` | `zeroFreeAll_of_topG` | 依赖 O1/O2 |

关键交叉点：`HostExW` 的 `GChi` 需要 `EAtH`，而 `EAtH` 又由 `hostOfField + boundedTw` 供给。所以 O1 和 O2 不是两条平行线；它们在 `HostGood → EAtH → HostExW` 处汇合。`VWinAt` 只负责 `VVle` 那一半，不负责 `EAtH` 那一半。

## 5. 真正困难的地方

1. **`ThmBcFree`**：这是 CM 域的 `VVminusLe` 高度/上同调界，不是 theta 积分。它是 O2 最硬的一块。
2. **`JointWin`/`ThmHV`**：需要 `PointHV`、`CountI/II/III/V/Z`、`LemmaK`、Poitou–Tate 与局部对偶。单独证明其中一个计数不等于证明 `JointWin`。
3. **`hostOfField` 的 `shortNorm/smallOne`**：要把 `HostGood` 的 `PairRow` 素数对、`TT/T2` 基数、`pde/g` 幂界、类群分裂同时造出来。它比 `HostExW` 的定义本身难得多。
4. **`admissibleClassesTwistedChar`**：要为每个 \(\varepsilon\) 选 frame、rank、`KerChi`，并与 `φ.o=(Level.cyc ψ).o` 对齐。这个桥不在 `VWinAt` 里。
5. **`linkCore` 的 14 族条件**：`CountF/SlopesMF/.../LinkDIV` 是族级几何/算术输入，不是一条“窗口账单”。把它们合成 `ChainTied` 是 O1 的主要工作量。
6. **`TieLocal`**：局部秩、对偶测度、局部高度、分歧四项只以字段表出现；它们影响常数，不改变 \(7=3+2+1+1\) 的指数拆分，但仍是 O1c 的深水区。
7. **未做 kernel**：以上全是文本/源码级重建；没有 Lean 编译、`#print axioms` 或 kernel replay。

## 6. 建议的推进顺序

1. **先做 `O2a` 的最小闭环**：锁定一个 `BConst K`，证明 `ThmBab(K,401)`，再把 `ThmBcFree` 作为唯一外部输入，得到 `VWin`。
2. **再做 `O2b` 的 `hostOfField`**：先只验证 `HostGood` 的字段能否由 `HostVal + HostArith + BoxW + ThinOK + BadOK` 同时满足，不碰 `admissible`。
3. **然后做 `O2c` 的 `admissible` 桥**：把 `fieldChi`、`KerChi`、`RankVal`、`φ.o` 对齐写成一张字段表。
4. **O1 不要从 `CoreAtH` 正面拆**：先从 `linkCore` 的 14 个输入做依赖表，找出哪几个是“已证”、哪几个只是“字段”。
5. **最后做 `TieLocal`**：只追它进入 `RestSize/ErrWindows/BNBoundsU` 的常数路径，不扩展到完整局部 Langlands。

## 7. 可写成 Lean 的目标签名

```lean
-- O2a: VWinAt from JointWin and ThmBc
theorem o2a_vwinAt
    (hJ : JointWin 401) (hc : ThmBc 401) (ψ : PChar) :
    VWinAt ψ 401 :=
  vwinAt_of_joint (by norm_num) hJ hc ψ

-- O2b: HostExW from VWinAt, hostOfField, admissible bridge
theorem o2b_hostExW
    (ψ : PChar) (hV : VWinAt ψ 401)
    (hHost : HostOfField) (hAdm : AdmissibleClassesTwistedChar ψ) :
    HostExW (3 / 2) (GChi ψ).req :=
  supplyChi ψ hV
```

`HostOfField` 与 `AdmissibleClassesTwistedChar` 不是源码中的现成常量名，而是对 `hostOfField` 与 `admissibleClassesTwistedChar` 输入包的缩写；写入 Lean 时必须按真实声明重写，不能把缩写当成已定义类型。

## 8. 结论

- O2 的定义缺口已关闭：`VWinAt`、`HostExW`、`HostConditions` 都有精确定义。
- O2 的剩余缺口是四束定理输入：`JointWin/ThmBc`、`hostOfField`、`admissibleClassesTwistedChar`、以及第 7 章的 theta 文献接口。
- O1 的剩余缺口不是“一个比较”，而是 `linkCore` 的族级条件加 `TieLocal` 的局部字段。
- 两者在 `HostGood → EAtH → HostExW` 处汇合；这正是第 8 章修正后的主链。
- 在这些输入逐条证成前，最终结论仍只能是 `O1 ∧ O2 ⇒ RH`，不能写成无条件 RH。
