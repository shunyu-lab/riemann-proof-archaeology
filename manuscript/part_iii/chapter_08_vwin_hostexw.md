# 第 8 章 窗口数据接口与最终供给路径

## 8.1 两个误判，一次纠正

上一版说 `VWinAt`、`HostExW` 的“完整定义未定位”。这个判断来自当时只有 96 个 Lean 文件的稀疏镜像，不是源码本身的性质。按固定提交取回完整上游树后，三个关键定义都在：

- `ExistsPageN.lean:44` 定义 `VWinAt`；
- `ThinScalesIffHostBound.lean:120` 定义 `HostExW`；
- `Analytic.lean:163` 定义 `HostConditions`。

但这还不是本轮修正的全部。上一版还有第二个错误：它说 `Main.lean` 的最终路径“不经过 `ChainTied/CoreAtH/core_gm`”。这也是错的。`zeroFreeAll_of_topG` 的证明体明确把 `Tied := fun Fm => ChainTied Fm` 传给 `zeroFreeOn_of_tiedWin_cyc`；而 `level_gm_le_on_family_scales` 又经由 `windowInequality_of_artinInputs` 调用 `core_gm`，`core_gm` 的前提就是 `EAtH + CoreAtH`。

正确的区分不是“在不在路径上”，而是：

> `ChainTied/CoreAtH/core_gm` 在最终路径上；它们不是 `Main.lean` 的外部假设，而是由 `shapeWin` 的 `topDesWin` 九项与 `supplyChi` 在路径内部构造出来的结构。

本章先把接口的数学形状写清楚，再把这条八步脊柱逐行展开。第 9 章接 `TopG` 与 `ZeroFreeAll`。

## 8.2 `VWinAt` 的精确展开

`VWinAt ψ Ct` 不是“窗口长度”或“一个 401 常数”，而是一个带三层量词的算术窗口命题。其底层对象如下。

**页面尺度。** `PageN ε x e` 要求
\[
x^{2+8\varepsilon}\le 2^{e(x)}\le 2x^{2+8\varepsilon}.
\tag{8.1}
\]
也就是说，\(e(x)\) 是 \(x^{2+8\varepsilon}\) 的二进制页面指数。

**窗口素数对。** `WinPair ε Y q d` 要求 \(q,d\) 为素数，分别满足
\[
q\equiv 3\pmod 8,\qquad d\equiv 7\pmod{16},
\]
并且
\[
\frac{Y^{\varepsilon/5}}2<\log q\le Y^{\varepsilon/5},
\]
\[
\frac{Y^{\varepsilon/5}\log^2Y}{2}<\log d\le Y^{\varepsilon/5}\log^2Y,
\]
以及 \(q\mid d+1\)。所以 `WinPair` 是在 \(Y\) 附近构造一对具有指定同余性质的素数，而不是一个解析窗口。

**特征域。** `IsChiField ψ e q d E` 要求存在一个足够大的分圆域 \(N\)，使
\[
2^{e+2}\mid N,\qquad \psi.N\mid N,\qquad q\mid N,\qquad d\mid N,
\]
并且 \(\psi\) 的惯性作用在 \(E\) 的嵌入上由一个模 \(2^{e+2}\) 的条件刻画。它把 \(\psi,q,d\) 编进一个 CM 域。

**Sha 长度界。** `VVle E t B` 是
\[
\forall \Omega,\ ld,\quad
\forall p,\ \forall e,\ 0<e<t,\ \operatorname{shaLen}(\ld p,e)\ne\top
\]
且
\[
\sum_{l\in S}\log l
\sum_{e<t}\operatorname{shaLen}(\ld l,e)
\le B.
\tag{8.2}
\]
这是 Galois 上同调的 Tate–Shafarevich 长度和，不是 theta 积分，也不是显式公式误差。

**逐点窗口。** `VAt ψ ε Ct q d e x` 要求：对所有 CM 域 \(E\)，只要 `IsChiField ψ (e x) q d E`，就有
\[
\operatorname{VVle}\bigl(E,\lfloor x^{Ct}\rfloor,\sqrt{\exp(x^\varepsilon)}\bigr).
\tag{8.3}
\]

**全称命题。** 最后，
\[
\operatorname{VWinAt}(\psi,Ct)
:=
\forall \varepsilon\in(0,1/52),\ 
\forall e:\mathbb R\to\mathbb N,\ 
\operatorname{PageN}(\varepsilon,\cdot,e)
\Rightarrow
\exists J\ge1,\ X_0,\ 
\forall X\ge X_0,\ 
\forall q,d,\ 
\operatorname{WinPair}(\varepsilon,X^{1/J},q,d)
\Rightarrow
\exists Y,\ 
X^{1/J}\le Y,\ Y^2\le X,
\]
并且对所有 \(x\in[Y,Y^2]\)，有
\[
\operatorname{VAt}(\psi,\varepsilon,Ct,q,d,e,x).
\tag{8.4}
\]
这就是 `VWinAt` 的完整数学形状：**对每个小 \(\varepsilon\)、每个页面函数、每个足够大的 \(X\) 和每个窗口素数对，找一个 \(Y\)-窗口，使该窗口内所有 CM 特征域的 Sha 长度和不超过 \(\sqrt{\exp(x^\varepsilon)}\)。**

参数 \(Ct=401\) 只出现在
\[
t(x)=\lfloor x^{401}\rfloor
\]
这一层，即 Sha 长度求和的截断指数。它不是窗口长度，也不是 \(3/2\) 的来源。

## 8.3 `HostExW` 的精确展开

`HostExW la P` 也不是一个未定义接口。它的定义是：

\[
\forall \varepsilon\in(0,1/52),\ 
\exists CT_2,C_8,C_5,c_6,C_b,x_0,\ 
1\le C_8,\ 0<C_5,\ 0<c_6,\ 0<C_b,
\]
并存在一个尺度集合 \(S:\operatorname{Scales}(la)\)，使得对每个尺度 \(s\)，只要
\[
s.\varepsilon=\varepsilon,\quad x_0\le s.x,\quad S.\operatorname{Mem}s,
\]
就存在秩数据 \(R\)、host \(H\)、素数 \(q_0\)，满足
\[
\operatorname{RankVal}(s,R),\quad H.CT_2=CT_2,\quad
\operatorname{HostGood}(s,C_8,C_5,c_6,C_b,H,q_0),
\]
以及 \(P(C_5,s,R,H,q_0)\)。

`HostGood` 本身是一组相当具体的算术条件：

- `HostVal`：存在 `PairWin/PairRow` 的素数对；`TT` 与 `T2` 的基数落在指定上下界；`pde,pde'` 被 `(QS*q*d)^{C8}` 控制；`g_i` 落在 \((k b)^8\) 的常数倍内；`Lw`、`ccK`、`splitBound` 与常数对齐；
- `HostArith`：每个 `g_i` 有 CM 域中的平方根；`g_i ≡ 1` 于 `QS*q*d`；`pde,pde'` 的素理想个数等于域次数；`levelPrimes` 全部分裂；
- `secondSet_card_lower_bound` 与 `4 Lw T2.card ≤ n0`；
- `QDq`、`BoxW`、`|dlogH|≤x^ε`、`ThinOK`、`BadOK`；
- `BB` 的两项不相交；
- `π` 的 CM 条件与 `pde,pde'` 的模条件；
- `q0` 的素性与同余条件；`levelPrimes={g0,g1,pde,pde',q0}`。

因此 `HostExW` 是“存在一列尺度，使每个尺度上都能造出一个满足 `HostGood` 的算术 host”，而不是“窗口账单已证”。参数 \(la\) 是尺度集合 `Scales la` 的指数参数；`la=3/2` 满足 \(1<la\)，与 `VWinAt` 的 `Ct=401` 没有换算关系。

## 8.4 `GChi` 与 `supplyChi`

`GChi ψ` 的定义是
\[
(GChi\ \psi)(s,\varphi,H,TT,t)
=
\operatorname{EAtH}(\operatorname{Level.cyc}\psi,H_{\rm raw},TT,s.x,s.\varepsilon,4)
\land
\operatorname{VVle}(H.E,t,\sqrt{s.b}).
\tag{8.5}
\]
所以 `HostExW (3/2) (GChi ψ).req` 要求：在每个足够大的尺度上，除了 `HostGood` 的算术数据外，还要给出 `EAtH` 和 `VVle` 这两个分析/上同调字段。

`supplyChi` 的方向是
\[
\forall \psi,\quad
\operatorname{VWinAt}(\psi,401)
\Rightarrow
\operatorname{HostExW}(3/2,(GChi\ \psi).req).
\tag{8.6}
\]
它的中间定理是 `supplyOfAdm`。`supplyOfAdm` 需要三束输入：

1. `VWinAt ψ 401`：给出 `winPairs` 和 `GChi` 所需的 `VVle` 窗口；
2. `hostOfField`：给出 `HostGood` 与 `Shares`；
3. `admissibleClassesTwistedChar`：对每个 \(\varepsilon\)，给出 \(x_0\)、尺度 \(s\)、frame \(\varphi\)、host `H0`，并满足秩、`KerChi` 和 `admitted` 条件。

在具体构造中，`fieldChi` 选出一个满足 `φ.o=(Level.cyc ψ).o` 的 frame；`hostOfField` 给出 `HostGood` 与 `Shares`；`boundedTw` 把 `PairGood`、`TwistForm` 和 `ψ.N∣H.QS` 转成 `EAtH` 的 `bdG` 与 `bdL` 两个字段。

因此 `supplyChi` 的准确形式是：
\[
\operatorname{VWin}
+\operatorname{hostOfField}
+\operatorname{admissibleClassesTwistedChar}
\Rightarrow
\operatorname{HostExW}(3/2,GChi).
\tag{8.7}
\]
这里没有“把 \(401\) 转成 \(3/2\)”的定理。两者是不同层的参数：前者控制 `VVle` 的截断高度，后者控制 `Scales la` 的尺度指数。

## 8.5 最终路径的八步脊柱

下面按源码调用顺序展开。每一步都给出声明形状；九项各自的内部证明体和
上游算术估计不在本章逐行重写，只保留接口和依赖方向。

### 第一步：顶层取定理

```lean
-- src/Main.lean:4
theorem riemannHypothesis : RiemannHypothesis := rhOfAll
```

```lean
-- src/Supplements/Kernels/MainTheorems.lean:7,9
theorem allChi : UpperTheory.EveryCharacter := UpperTheory.FinalTheorems.everyCharacter
theorem rhOfAll : RiemannHypothesis := Formalism.VW.rh_of_every allChi
```

`rh_of_every` 只做“全体特征右半平面非零 ⇒ zeta 的 RH”这一步；真正的算术内容在 `allChi`。

### 第二步：`EveryCharacter` 从 `Row0b` 来

```lean
-- MainConclusion.lean:7,10
theorem UpperTheory.FinalTheorems.everyCharacter_of_row
    (h : UpperTheory.GalStar.Row0b fun h rc => UpperTheory.Zero.LLC.IsRecT h rc) :
    UpperTheory.EveryCharacter :=
  UpperTheory.LiteratureTheorems.every_character_of_literature_of_vWin
    ⟨h, UpperTheory.Zero.LLC.recTExists, h⟩ (UpperTheory.One.vwin_of_row h)

theorem UpperTheory.FinalTheorems.everyCharacter : UpperTheory.EveryCharacter :=
  UpperTheory.FinalTheorems.everyCharacter_of_row
    UpperTheory.Gal.Int.galoisLocalGlobalStrong_recParameter
```

```lean
-- RowSrc.lean:6
theorem galoisLocalGlobalStrong_recParameter : UpperTheory.GalStar.Row0b recT :=
  galoisRepresentations_of_thetaLift UpperTheory.TP.K.tLiftK
```

`every_character_of_literature_of_vWin` 的第一个参数是
`OpenLiteratureStatements`，这里由 `⟨h, recTExists, h⟩` 填入；第二个参数是
`VWin`，由 `vwin_of_row h` 填入。`recTExists` 本身是
`UpperTheory.Zero.LLC.RecTExists` 的无参数定理。因此这一步没有把文献假设暴露成
`Main.lean` 的参数。

### 第三步：`vwin_of_row` 造 `VWin`

```lean
-- VwinOfRow.lean:4
theorem UpperTheory.One.vwin_of_row
    (h : UpperTheory.GalStar.Row0b fun h rc => UpperTheory.Zero.LLC.IsRecT h rc) :
    UpperTheory.Top.VWin :=
  UpperTheory.One.Join.automorphic_window_of_inputs
    (UpperTheory.LiteratureTheorems.OpenImageCondition.mk h)
    UpperTheory.BaseChangeIdentities.baseChangeN h
```

`VWin` 的定义是 `∀ ψ, VWinAt ψ 401`；`vwin_of_row` 一次给出全体特征。
`automorphic_window_of_inputs` 的证明体是

```lean
theorem UpperTheory.One.Join.automorphic_window_of_inputs
    (O : OpenImageCondition) (bc : BaseChangeIsobaricN) (gal : RowT) : VWin :=
  UpperTheory.One.Join.v_window_of_depth_zero_residual_bc_cm O bc gal
    (UpperTheory.One.Join.cm_abelian_inputs_from_literature O)
```

再往下

```lean
theorem UpperTheory.One.Join.v_window_of_depth_zero_residual_bc_cm
    (O : OpenImageCondition) (bc : BaseChangeIsobaricN) (gal : RowT) : VWin :=
  UpperTheory.V.v_window_of_literal_automorphy_n
    ⟨local_inputs_from_literature O,
     automorphic_inputs_from_literature O bc gal,
     galois_cohomology_from_literature O,
     cm_abelian_inputs_from_literature O⟩
```

`v_window_of_literal_automorphy_n` 的输入是 `LiteratureRankNHypothesis`；这个
四元组正好由上面四项装配。它再经 `vwin_of_hypotheses_H_E_alt` 把
`HypothesesH'` 转成 `VWin`。

这条路线**不需要** `JointWin(401)`、`ThmBc(401)` 或 `Counts`。那些是
`vwinAt_of_joint` / `vwin_of_counts` 的第二条供给路线。

### 第四步：`supplyChi` 造 `HostExW`

```lean
-- SupplyChi.lean:8
theorem UpperTheory.Top.supplyChi :
    ∀ ψ : PChar, VWinAt ψ 401 → HostExW (3 / 2) (GChi ψ).req := by
  intro ψ hψ
  refine supplyOfAdm ψ hψ ?_
  intro eps he0 he1
  obtain ⟨x0, hx0⟩ := admissibleClassesTwistedChar eps he0 he1
  refine ⟨x0, fun s φ H0 hs hx hlo hhi _ _ => ?_⟩
  subst hs
  exact hx0 s φ H0 rfl hx hlo hhi
```

`supplyOfAdm` 的证明体在 `ShortNorms/supplyOfAdmOf.lean`。它先用
`winPairs` 从 `VWinAt` 取窗口，再用 `fieldChi` 取 frame，再用 `hostOfField`
取 `HostGood` 与 `Shares`，最后用 `boundedTw` 取 `bdG/bdL`。

### 第五步：`EAtH` 在 `supplyOfAdm` 内组装

`EAtH` 的六个字段是：

```lean
structure EAtH (Λ : Level) {φ : Frame} (H : HostRaw φ) (TT : Finset φ.A)
    (x eps C : ℝ) : Prop where
  o_eq : φ.o = Λ.o
  kept : H.KeptInXp Λ.KEPT
  ps : H.ExceptionalCharacterKept Λ.KEPT Λ.psK
  shares : φ.Shares TT (x ^ (-1 + eps))
  bdG : H.BoundedCharsPointwise Λ.KEPT x eps
  bdL : ∀ θ ∈ H.Bounded Λ.KEPT, ∀ (N : ℕ) [NeZero N] (χ : DirichletCharacter ℂ N),
    H.IsPrimOf θ χ → ‖An.logDerivativeAtOne χ‖ ≤ C * Real.log x
```

`supplyOfAdmOf` 末尾的组装是

```lean
exact ⟨hφo, hkept, hps, hSh, hbd.1, hbd.2⟩
```

其中 `hφo` 来自 `fieldChi`，`hkept/hps` 来自 `fieldChi` 的 `HostRaw` 字段，
`hSh` 来自 `hostOfField` 的 `Shares`，`hbd.1/hbd.2` 来自
`boundedTw ψ R.toFrame H.toHostRaw ...`。`boundedTw` 的输入
`PairGood`、`TwistForm`、`ψ.N ∣ H.QS` 由 `PairHyp` 与 `fieldChi` 提供。

所以 `EAtH` 不是 `CoreAtH` 的结论，也不是外部假设；它是 `supplyChi` 内部的
一个装配结果。

### 第六步：`TopG` 由 `shapeWin` 构造

```lean
-- ZeroFreeAllOfTopG.lean:12
def TopG : Prop :=
  ∀ (la : ℝ) (G : FReq), 1 < la → HostExW la G.req →
    (∀ {eps : ℝ} (Fm : FamP eps), G.cls la Fm → HypV Fm.toFamCore) →
      FamilyClassConnected (G.cls la)
```

`TopG` 的输入是 `HostExW`，输出是 `FamilyClassConnected`。`FamilyClassConnected`
的定义在 `DivinNOfHypV.lean:13`：

```lean
def FamilyClassConnected (ℰ : FamClass) : Prop :=
  ∃ eD eL ε₁ : ℝ, 0 < ε₁ ∧ ∀ eps, 0 < eps → eps < ε₁ →
    ∃ Fm : FamP eps, ℰ Fm ∧ ∃ K cHH eK CL x0 : ℝ,
      ∀ x ≥ x0, x ∈ Fm.Win → ChainTied Fm eD eL K cHH eK CL x
```

注意最后一行：`FamilyClassConnected` 的输出就是 `ChainTied`。所以
`TopG` 不是“假设 `ChainTied`”，而是“构造 `ChainTied` 的接口”。

`TopG` 的填充在 `TopPlug.lean`：

```lean
theorem UpperTheory.Top.zero_free_all_of_green_v_win
    (hG : GlobalTheory.GLq.Green) (hV : VWin)
    (h : Nonempty (HypsAlt ...)) : ZeroFreeAll :=
  h.elim fun h =>
    zeroFreeAll_of_topG (la := 3 / 2) (by norm_num)
      (GlobalTheory.Fc.forall_goal_of_shape_of_hyps _ _ _ _
        (UpperTheory.Top.shape_closed_link_n_of_green hG) trivial trivial h)
      (fun ψ => supplyChi ψ (hV ψ))
```

`shape_closed_link_n_of_green` 是 `TopShapeAlt ... TopG` 的定理；
`forall_goal_of_shape_of_hyps` 把它作用到 `HypsAlt` 上，得到 `TopG`。
`shapeWin` 是同一构造的另一套引理名实现；`TopPlug` 的直接入口是
`shape_closed_link_n_of_green`。

两条入口的证明体都落到 `topDesWin`。`ShapeWin.lean:46–49` 与
`TopShape.lean:52–55` 的实参相同：

```lean
topDesWin (WithChN 𝒜) (WithChN fun Fm => 𝒜 Fm ∧ G.cls la Fm) (G.cls la)
  2 3 2 0 hE ...
```

四个数值实参是 `Cabs=2`、`C0=3`、`eD=2`、`eL=0`。这不是形式参数；
最终路径上的 `ChainTied` 就是用 `eD=2,eL=0` 产出的。因此第 13 章的通用
`eD+eL+7` 在最终路径上取

\[
\frac12+(2+0+7)\varepsilon=\frac12+9\varepsilon.
\tag{8.1}
\]

`topDesWin`（`DesWin.lean:11–22`）把九个闭包条件装成
`FamilyClassConnected`：

1. `LinkN`；
2. `LinkEta`；
3. `LinkIRR`；
4. `SmallLevelRankEq`；
5. `LinkDIVt`（`Cabs`）；
6. `NuFullF ∧ J.MuRank`；
7. `LinkG`；
8. `LinkS`（`C0`）；
9. `LinkGLOBAL`（`Cabs,C0,eD,eL`）。

在 `shapeWin` 里，这九项分别是 `nRest`、`link_eta`、`link_irr`、
`smallLevelRankEq_closed_of_levelProjection_surjective`、
`linkDIVt_closedK`、`hgl.1`、`link_g`、`link_alt`、`hgl.2`。
`link_gl` 一次给出 `(hRk,hGL)`；`link_brest` 先给 `RemainingDivisionBounds`，
再由 `linkDIVt_closedK` 收成 `LinkDIVt`。

九项中最实质的合成是 `DIVinN`：

```lean
have hD := aD hT hDG aE
  (divinN_of_hypV Fm h0 (hV Fm (h2 Fm hc.1.1)) aN aZ)
```

即 `LinkN + SmallLevelRankEq + HypV → DIVinN`，再由
`LinkDIVt : LinkEta → DIVinN → LinkDIV` 得到 `LinkDIV`。另外
`hRk` 给 `NuFullF/MuRank`，与 `muTu_of_tuSize`、`J.muDGam_of_fact`
合成 `LinkMu`。于是 `GlobalTheoremInputs` 的五项

\[
\text{LinkG}\land\text{LinkS}\land\text{LinkIRR}\land
\text{LinkDIV}\land\text{LinkMu}
\tag{8.2}
\]

被填满。`LinkGLOBAL` 的定义正是“`ChosenE` + `GlobalTheoremInputs` →
`∃K cHH eK CL x0, ∀x≥x0, x∈Win → ChainTied`”
（`GlobalTheoremInputs.lean:162–164`）。所以 `topDesWin` 的最后一步
`aGL hT hDG hCh ⟨aG, aS hT, aI, hD, LinkMu⟩` 直接产出 `ChainTied`，
而不是把 `ChainTied` 作为参数收进来。

这条链可以用一句话压缩：

\[
\underbrace{\text{LinkN}+\text{LinkEta}+\text{SmallLevelRankEq}}
_{\text{DIVinN}}
\xrightarrow{\text{LinkDIVt}}
\text{LinkDIV},
\tag{8.3}
\]
\[
\text{LinkG}+\text{LinkS}+\text{LinkIRR}+\text{LinkDIV}+\text{LinkMu}
\xrightarrow{\text{LinkGLOBAL}}
\text{ChainTied}.
\tag{8.4}
\]

九项各自的内部证明仍是独立节点（`link_g`、`link_eta`、`link_irr`、
`link_brest`、`link_alt`、`link_gl`、`link_ex` 等）；本章只到
“九项 ⇒ `ChainTied`”这一层，下一章再拆 `ChainTied → CoreAtH`。

### 第七步：`ChainTied → CoreAtH → core_gm`

`zeroFreeAll_of_topG` 的证明体是

```lean
theorem UpperTheory.Top.zeroFreeAll_of_topG
    {la : ℝ} (hla : 1 < la) (h : TopG)
    (hS : ∀ ψ : PChar, HostExW la (GChi ψ).req) : ZeroFreeAll := by
  have key : ZeroFreeOn fun _ => True :=
    zeroFreeOn_of_tiedWin_cyc
      (Fam := FamP) (core := fun Fm => Fm.toFamCore)
      (Tied := fun Fm => ChainTied Fm) hla
      (fun ψ _ => UpperTheory.Comparison₂.level_gm_le_on_family_scales _)
      (fun ψ _ => UpperTheory.Comparison₂.formB _)
      fun ψ _ => by
        obtain ⟨eD, eL, ε₁, h1, h2⟩ := h la (GChi ψ) hla (hS ψ) (hypV_of_cls ψ la)
        refine ⟨eD, eL, ε₁, h1, fun eps a b => ?_⟩
        obtain ⟨Fm, c, d⟩ := h2 eps a b
        exact ⟨Fm, eFamC_of_cls ψ la Fm c, c.1, d⟩
  exact key
```

这里 `Tied := ChainTied`，`level_gm_le_on_family_scales` 的证明体是

```lean
theorem UpperTheory.Comparison₂.level_gm_le_on_family_scales (Λ : Level) :
    ChebyshevInequalityOnWindows (Fam := FamP) (fun Fm => Fm.toFamCore)
      (fun Fm => ChainTied Fm) Λ :=
  windowInequality_of_artinInputs (fun Fm => tiedCore_of_chainTied Fm) Λ
```

`tiedCore_of_chainTied` 把 `ChainTied` 拆成 `FamCoreConstantBounds`，即存在
`i` 使 `CoreAtH (Fm.D x i).host...`。`windowInequality_of_artinInputs` 再把这个
`CoreAtH` 送到 `core_gm`：

```lean
theorem UpperTheory.Comparison₂.core_gm :
    ∀ (Λ : Level) (eD eL K cHH eK C eps : ℝ), 0 < eps → ∃ x1, ∀ x ≥ x1,
      ∀ (φ : Frame) (H : HostAx φ) (TT : Finset φ.A),
        EAtH Λ H.toHostRaw TT x eps C →
        CoreAtH H.toHostRaw TT eD eL K cHH eK eps x →
          Λ.Gm x ≤ x ^ ((1 : ℝ) / 2 + (eD + eL + 7) * eps)
```

所以最终路径上的账单链是

\[
\text{ChainTied}
\Rightarrow
\text{CoreAtH}
\Rightarrow
\Lambda.Gm(x)\le x^{1/2+(eD+eL+7)\varepsilon}.
\tag{8.8}
\]

这不是“Part IV 的另一条路线”，而是 `zeroFreeAll_of_topG` 的实际证明体。

### 第八步：回到 `EveryCharacter` 与 `RH`

`zeroFreeAll_of_topG` 给出 `ZeroFreeAll`；`every_character_of_green_v_win` 用
`imprimitive` 把它变成 `EveryCharacter`；`every_character_of_literature_of_vWin`
再把 `EveryCharacter` 交给 `MainConclusion`。最后 `rh_of_every` 取
`N=1,χ=1` 的 zeta 特例，得到 `RiemannHypothesis`。

整条主脊可以写成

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
\tag{8.9}
\]

其中 `HostExW` 由 `supplyChi` 给出；`TopG` 由 `shapeWin` /
`shape_closed_link_n_of_green` 经 `forall_goal_of_shape_of_hyps` 给出；
`ChainTied` 由 `FamilyClassConnected` 给出；`CoreAtH` 由
`tiedCore_of_chainTied` 重装；`core_gm` 由 `EAtH + CoreAtH` 给出。

## 8.6 两条供给路线要分清

源码里确实有两套更细的充分条件。它们不是最终路径的假设，但容易被误读成“缺口”。

**`VWinAt` 的第二条路线。** `vwinAt_of_joint` 证明
\[
\operatorname{JointWin}(Ct)+\operatorname{ThmBc}(Ct)
\Rightarrow
\operatorname{VWinAt}(\psi,Ct),
\tag{8.10}
\]
`vwin_of_joint` 再把它提升到 `VWin`。`vwin_of_counts` 给出更具体的
`ThmBab + ThmBcFree + CountI/II/III/V/Z + ... ⇒ VWin`。这条路线适合审计
Sha 长度界，但不是 `vwin_of_row` 的替代品；`Main.lean` 用的是后者。

**`ChainTied` 的第二条路线。** `linkCore` 从
`CountF/SlopesMF/SlopesNF/LatF/NodesF/FrameF/LossFS/CharF/WinF/ChosenTT/ChosenQD/ChosenThin/LinkIRR/LinkDIV`
造 `ChainTied`。这是一条独立的显式构造路线，`shapeWin` 本身**不走**它；
`shapeWin` 走的是 `topDesWin` 的九项合成。两条路线都产出 `ChainTied`，
但不应把 `linkCore` 写成 `shapeWin` 的内部步骤。`ChainTied` 始终是被构造的，
不是 `Main.lean` 的参数。

**`HostExW` 的路线。** `supplyChi` 只要求 `VWinAt ψ 401`；它内部的
`hostOfField`、`admissibleClassesTwistedChar` 都是无参数定理。
`JointWin/ThmBc/Counts` 不在这一层。

## 8.7 O1/O2 的边界

O1 是窗口账单的算术/几何来源。它的准确分层是：

- **O1a**：`EAtH` 的分析字段。最终路径由 `hostOfField + boundedTw` 在
  `supplyOfAdm` 内装配；`HostConditions` 是另一条充分条件。
- **O1b**：`CoreAtH` 的数据包。它由 `ChainTied` 经
  `tiedCore_of_chainTied` 重装。
- **O1c**：`ChainTied` 的四张对齐表与同一套尺寸字段。它由
  `FamilyClassConnected` / `shapeWin` 的 `topDesWin` 九项合成构造；
  `linkCore` 是另一条独立路线。
- **O1d**：`ChainTied` 的族级条件。`shapeWin` 通过 `topDesWin` 的九项
  （`LinkN/LinkEta/LinkIRR/SmallLevelRankEq/LinkDIVt/NuFullF+MuRank/LinkG/LinkS/LinkGLOBAL`）
  构造它们；这部分是最终路径的内部证明义务，不是 `Main.lean` 的参数。

O2 是窗口供给的算术/上同调输入。它的准确分层是：

- **O2a**：`VWinAt 401` 的 `JointWin/ThmBc` 路线；这是第二条供给路线，
  不是最终路径。
- **O2b**：`HostExW` 的 `HostGood` 与 `hostOfField`；最终路径用
  `hostOfField` 的无参数版本。
- **O2c**：`supplyChi` 的 `admissibleClassesTwistedChar` 桥；最终路径用
  无参数版本。
- **O2d**：theta/Howe–Siegel–Weil 文献接口。它属于第 7 章的
  `EveryCharacter` 路线，不是 `VWinAt` 的定义层。

因此，源码最终路径既不是“没有 O1”，也不是“把 O1 当假设”。它是：

\[
\text{O1 的内部构造项}
+\text{O2 的内部构造项}
\Rightarrow
\text{RH},
\]

而这些构造项已经写在 `shapeWin`/`topDesWin`、`supplyChi`、
`tiedCore_of_chainTied` 的证明体里。把这段写成“`O1 ∧ O2 ⇒ RH` 是最终结论”
会丢掉构造项；
把这段写成“最终路径不经过 O1/O2”会丢掉路径。两种写法都不准确。

## 8.8 本章的状态

- **[P]** `VWinAt` 的 `PageN/WinPair/IsChiField/VAt/VVle` 展开；
  `HostExW` 的 `Scales/HostGood` 展开；`GChi` 的两个字段；
  `supplyChi` 的中间链；`vwin_of_row` 的 `automorphic_window_of_inputs`
  路线；`zeroFreeAll_of_topG` 的 `ChainTied/core_gm` 路线。
- **[C]** `ExistsPageN.lean:44`、`ThinScalesIffHostBound.lean:120`、
  `Analytic.lean:163`、`SupplyChi.lean:8`、`ZeroFreeAllOfTopG.lean:26`、
  `DivinNOfHypV.lean:13`、`DesWin.lean:11`、`GlobalTheoremInputs.lean:162`、
  `LevelGmLeOnFamilyScales.lean:28`、`CoreGm.lean:12`、`TopPlug.lean:15`、
  `TopMainZj.lean:71`、`VwinOfRow.lean:4`、`SupplyChi.lean:8-16`、
  `BoundedTw.lean`、`HostOfField.lean:8-23`。
- **[I]** `HostGood` 的完整字段依赖、`hostOfField` 的
  `shortNorm/smallOne` 内部证明、`topDesWin` 九项各自的证明体
  （`link_g/link_eta/link_irr/link_brest/link_alt/link_gl/link_ex`）。
- **[F]** 未做 `lake build`/kernel replay/`#print axioms`。本章只重建主脊，
  不声称已经独立验证全部 175,187 个模块。
