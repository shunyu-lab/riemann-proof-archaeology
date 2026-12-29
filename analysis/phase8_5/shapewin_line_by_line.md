# `shapeWin` / `shape_closed_link_n_of_green` 审计

审计对象：

- `src/Development/AutomorphicArithmetic/CharacterBoxes/ShapeWin.lean`
- `src/Development/AutomorphicArithmetic/ThetaCorrespondence/ThetaPairLifts/ThirdPlaceSeries/TopShape.lean`
- `src/Development/AutomorphicArithmetic/CharacterBoxes/DesWin.lean`
- `src/Formalism/SharpRestriction/GlobalTheoremInputs.lean`
- `src/Formalism/SharpRestriction/GlobalSchurBounds/TieGlobal.lean`

结论：`shapeWin` 与 `shape_closed_link_n_of_green` 都不是“把 `ChainTied` 当假设”。它们调用同一个 `topDesWin`，把九个闭包条件组装成 `GlobalTheoremInputs`，再由 `LinkGLOBAL` 产出 `ChainTied`。两条路线的数值常数也相同：`Cabs=2`、`C0=3`、`eD=2`、`eL=0`。差别只在 Lean 引理的 `_alt` 版本，不在数学输出。

## 1. 两条入口的签名

`ShapeWin.lean:27`：

```lean
theorem UpperTheory.Top.shapeWin :
    GlobalTheory.GLq.Green →
    GlobalTheory.Fc.TopShape True True
      (fun 𝒞 => Closed 𝒞 fun Fm _ => LinkN Fm)
      UpperTheory.Top.TopG
```

`TopShape.lean:33`：

```lean
theorem UpperTheory.Top.shape_closed_link_n_of_green :
    GlobalTheory.GLq.Green →
    _root_.GlobalTheory.Fc.TopShapeAlt True True
      (fun 𝒞 => Closed 𝒞 fun Fm _ => LinkN Fm)
      UpperTheory.Top.TopG
```

两者都以 `Green` 为输入，都以 `TopG` 为输出；`TopShape True True` 与 `TopShapeAlt True True` 的差别是形状接口的变体，不是结论强弱。`TopPlug.lean` 的直接入口是 `shape_closed_link_n_of_green`；`shapeWin` 是同一构造在另一组引理名下的实现。

## 2. 两条路线都落到同一个 `topDesWin`

`ShapeWin.lean:46–49`：

```lean
exact UpperTheory.Top.topDesWin
  (WithChN 𝒜)
  (WithChN fun Fm => 𝒜 Fm ∧ G.cls la Fm)
  (G.cls la)
  2 3 2 0
  hE
  (fun _ hc => ⟨hc.1.1, hc.2⟩)
  (fun _ hc => hc.1.2)
  hV
  nRest
  (GlobalTheory.Top.link_eta 𝒜 sel hduty)
  (GlobalTheory.Top.Irr.link_irr hGreen 𝒜 sel cIc hcI irrC)
  (GlobalTheory.Top.smallLevelRankEq_closed_of_levelProjection_surjective 𝒜 sel selS selP selDH selC selB hPA hLamP hDivG zL)
  hDIV
  hgl.1
  (GlobalTheory.Top.link_g 𝒜 sel hduty)
  (GlobalTheory.Top.link_alt 𝒜 sel selS hWu hRF hTF c30 hc30 sTy sNG sM sLp sO h30 hInstR)
  hgl.2
```

`TopShape.lean:52–55` 的调用形状完全相同，只是把 `link_eta`、`link_irr`、`smallLevelRankEq...`、`link_g`、`link_alt` 换成 `closed_linkEta_of_duty`、`closed_linkIRR_of_join_count`、`link_alt_alt_alt`、`closed_linkG_of_duty`、`link_alt_alt_bis`，并把 `linkDIVt_closedK` 换成 `closed_linkDIVt_of_closed_bridge_kernel`、把 `link_ex` 换成 `designExists_of_tuSize_aux4n_litThin`。

数值参数在两条路线里完全一致：

| 参数 | 值 | 含义 |
|---|---|---|
| `Cabs` | `2` | `LinkDIV` 的 `Cabs` 指数 |
| `C0` | `3` | `ChosenE` / `LinkS` 的 `C0` |
| `eD` | `2` | `C.eDiv` 的上界 |
| `eL` | `0` | `C.eLoss` 的上界 |

`eD=2,eL=0` 不是笔误。它是 `topDesWin` 的显式实参；因此最终路径上 `core_gm` 的指数是

\[
\frac12+(2+0+7)\varepsilon=\frac12+9\varepsilon,
\tag{1}
\]

而不是任意 `eD/eL` 形式。第 13 章的通用定理仍写成 `eD+eL+7`，但最终路径取 `(2,0)`，这一点应在正文中明确。

## 3. `topDesWin` 的九个输入

`DesWin.lean:11–22` 的签名把九个闭包条件排成一行：

```lean
theorem topDesWin (𝒞 𝒞' ℰ : FamClass) (Cabs C0 eD eL : ℝ)
    (hEx : DesignExists (WithTw (WithSm 𝒞')) C0)
    (h1 : ∀ Fm, 𝒞' Fm → 𝒞 Fm)
    (h2 : ∀ Fm, 𝒞' Fm → ℰ Fm)
    (hV : ∀ Fm, ℰ Fm → HypV Fm.toFamCore)
    (hN : Closed (Des 𝒞 C0) fun Fm _ => LinkN Fm)
    (hEta : Closed (Des 𝒞 C0) fun Fm _ => LinkEta Fm)
    (hIRR : Closed (Des 𝒞 C0) fun Fm _ => LinkIRR Fm)
    (hZ : Closed (Des 𝒞 C0) fun Fm _ => SmallLevelRankEq Fm)
    (hDIV : Closed (Des 𝒞 C0) fun Fm CH => TuSize Fm → DGamSize Fm → LinkDIVt Fm Cabs CH)
    (hRk : Closed (Des 𝒞 C0) fun Fm CH => ChosenE Fm C0 CH → NuFullF Fm ∧ J.MuRank Fm)
    (hG : Closed (Des 𝒞 C0) fun Fm _ => LinkG Fm)
    (hS : Closed (Des 𝒞 C0) fun Fm _ => TuSize Fm → LinkS Fm C0)
    (hGL : Closed (Des 𝒞 C0) fun Fm CH => TuSize Fm → DGamSize Fm → LinkGLOBAL Fm Cabs CH C0 eD eL) :
    FamilyClassConnected ℰ
```

九个入口与 `shapeWin` 的实际项对应如下。`hEx` 与 `h1,h2,hV` 是设计存在性与族包含，不进入 `GlobalTheoremInputs` 的五项，但负责选出 `Fm`。

| `topDesWin` 输入 | `shapeWin` 实际项 | 数学作用 |
|---|---|---|
| `hN` | `nRest` | `LinkN`：`ShaFinOdd → LinkN_at`，给 `DIVinN` 的分母/上界 |
| `hEta` | `link_eta` | `LinkEta`：局部覆盖 `LocsCoverTw` |
| `hIRR` | `link_irr` | `LinkIRR`：`DelpNonneg` 与 `delp ≤ exp(-(x^{ε/7}))` |
| `hZ` | `smallLevelRankEq...` | `SmallLevelRankEq`：`dZ0 j = D0` |
| `hDIV` | `linkDIVt_closedK` | `LinkDIVt`：`LinkEta → DIVinN → LinkDIV` |
| `hRk` | `hgl.1` | `NuFullF ∧ J.MuRank`：全性与秩 |
| `hG` | `link_g` | `LinkG`：几何/局部计数 |
| `hS` | `link_alt` | `LinkS`：谱/对角控制 |
| `hGL` | `hgl.2` | `LinkGLOBAL`：把前五项合成 `ChainTied` |

其中 `hgl := link_gl` 一次性产出 `(hRk, hGL)`；`hDIV` 由 `link_brest` → `linkDIVt_closedK` 得到；`link_g`、`link_alt`、`link_eta`、`link_irr` 分别独立。`nRest` 是 `TopShape` 的外部输入，类型就是 `LinkN` 的闭包。

## 4. `LinkGLOBAL` 才是 `ChainTied` 的直接生产者

`GlobalTheoremInputs.lean:158–164`：

```lean
def GlobalTheoremInputs (Fm : FamP eps) (Cabs CH C0 : ℝ) : Prop :=
  LinkG Fm ∧ LinkS Fm C0 ∧ LinkIRR Fm ∧ LinkDIV Fm Cabs CH ∧ LinkMu Fm

def LinkGLOBAL (Fm : FamP eps) (Cabs CH C0 eD eL : ℝ) : Prop :=
  ChosenE Fm C0 CH → GlobalTheoremInputs Fm Cabs CH C0 →
    ∃ K cHH eK CL x0 : ℝ, ∀ x ≥ x0, x ∈ Fm.Win → ChainTied Fm eD eL K cHH eK CL x
```

所以 `hGL` 已经是一个“从五项到 `ChainTied`”的函数。`topDesWin` 的末尾：

```lean
exact ⟨Fm, h2 Fm hc.1.1, aGL hT hDG hCh
  ⟨aG, aS hT, aI, hD,
    J.linkMu_of_linkDIV Fm hD (aR hCh).1 (aR hCh).2
      (muTu_of_tuSize Fm h0 hT) (J.muDGam_of_fact Fm hDG)⟩⟩
```

把五个字段逐一填上：

- `aG : LinkG Fm`；
- `aS hT : LinkS Fm C0`（需要 `TuSize`）；
- `aI : LinkIRR Fm`；
- `hD : LinkDIV Fm Cabs CH`；
- `LinkMu`：由 `aR` 的 `NuFullF/MuRank`、`muTu_of_tuSize`、`J.muDGam_of_fact` 合成。

于是 `LinkGLOBAL` 给出 `∃K cHH eK CL x0, ∀x≥x0, x∈Win → ChainTied`。这正是 `FamilyClassConnected` 的最后一层。`ChainTied` 的字段在 `TieGlobal.lean:97–114`，包括 `TiePts/TieGlobal/TieLocal/TieArith`、`C.eDiv≤eD`、`C.eLoss≤eL`、`Ident`、`SizeData₂`、`ErrWindows`、`BNBounds`、`GrowthInequalityRemainingHyps`、`CostWindows`、`RestSize`。

`hD` 的构造也完全可追：

```lean
have hD := aD hT hDG aE
  (divinN_of_hypV Fm h0 (hV Fm (h2 Fm hc.1.1)) aN aZ)
```

- `aD : LinkDIVt Fm Cabs CH`；
- `aE : LinkEta`；
- `aN : LinkN`；
- `aZ : SmallLevelRankEq`；
- `divinN_of_hypV : HypV → LinkN → SmallLevelRankEq → DIVinN`；
- `LinkDIVt : LinkEta → DIVinN → LinkDIV`。

所以 `LinkN`、`LinkEta`、`SmallLevelRankEq` 三者先合成 `DIVinN`，再由 `LinkDIVt` 合成 `LinkDIV`。这条链是 `topDesWin` 内部最实质的“小合成”，也是此前稿件最容易写成“`ChainTied` 直接假设”的地方。

## 5. 九项之外仍然独立的东西

`topDesWin` 不证明这九项本身；它只证明“九项 ⇒ `FamilyClassConnected`”。九项各自的证明体仍在：

- `link_g`（`LinkG.lean:14–25`）走 `gTiedF_of_C2Rec`、`admissible_tops_mertens`、`linkG_concrete5`；
- `link_eta`（`LinkEta.lean:8–17`）走 `tied_families_of_choice`、`linkEta_closed`；
- `link_irr`（`LinkIRROfJoinEx.lean:143–164`）走 `admissibleLabelWeights_of_greenCuspidalParametrisation`、`sizesRec_at`；
- `link_brest`（`LinkBrest.lean:7–25`）走 `RestAll.bRest_all`；
- `link_alt`（`LinkAlt.lean:16–48`）走 `theoremS_transport_link_zero`；
- `link_gl`（`LinkGl.lean:14–31`）走 `famGLmin_of_realPlaceSecondLayer`、`link8`；
- `link_ex`（`LinkEx.lean:15–37`）走 `designExists_of_choices`、`designChoices_upN`；
- `smallLevelRankEq_closed_of_levelProjection_surjective`；
- `linkDIVt_closedK`（`ShapeWin.lean:41`）走 `linkDIVt_closedK`。

这些是“九项内部”的下一层。目标 A 的文本应把它们列为**已定位的独立证明项**，而不是继续统称为“`shapeWin` 假设”。

## 6. 与 `core_gm` 的接口

`topDesWin` 输出的 `ChainTied Fm eD eL ...` 中 `eD=2,eL=0`。第 13 章的 `tiedCore_of_chainTied` 把它转成 `CoreAtH`，其中 `C.eDiv≤2`、`C.eLoss≤0`；再进 `core_gm` 得

\[
\Lambda.Gm(x)\le x^{1/2+(2+0+7)\varepsilon}=x^{1/2+9\varepsilon}.
\tag{2}
\]

若论文最终陈述要的是 `1/2+ε` 形式，源码路径必须在最后对 `ε` 做重参数化（例如把外部 `ε` 取成 `ε/9`），或另有一条更紧的 `eD/eL` 选择。当前 `shapeWin`/`shape_closed_link_n_of_green` 的显式常数是 `(2,0)`；这一点不能含糊。

## 7. 审计状态

- **[C]** `ShapeWin.lean:27–49`、`TopShape.lean:33–55`、`DesWin.lean:11–31`、`GlobalTheoremInputs.lean:158–164`、`TieGlobal.lean:97–114` 的逐段结构与实参。
- **[P]** 九项到 `GlobalTheoremInputs` 五项的合成：`LinkN+LinkEta+SmallLevelRankEq → DIVinN → LinkDIV`，`hRk → LinkMu`，`hG/hS/hIRR/hDIV →` 其余四项。
- **[I]** 九项各自的证明体，以及 `link_brest`/`link_alt`/`link_gl` 内部的下一层引理。
- **[F]** 未做 kernel replay；未逐行重写 `topDesWin` 的依赖 `J.linkMu_of_linkDIV`、`J.muDGam_of_fact`、`muTu_of_tuSize` 的内部证明。
