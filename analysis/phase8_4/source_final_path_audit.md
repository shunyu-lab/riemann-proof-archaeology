# 源码最终路径审计（第二版）

日期：2026-11-25；编译尝试：2026-11-26  
对象：`CocoSgt/riemann-hypothesis-lean`，提交 `7cbf7a0c32fca1badf05931879a37c3f8a2b03b4`。  
方法：按 git 对象树读取声明与证明体；2026-11-26 尝试 Lean/Lake 编译，但因工作树与依赖未建全而未完成，未做 kernel replay 或 `#print axioms`。

## 0. 本版修正

本文件第一版有一处实质性错误：它说最终路径“不经过 `ChainTied/CoreAtH/core_gm`”。**这句话是错的。**

`src/Development/AutomorphicArithmetic/CharacterBoxes/ZeroFreeAllOfTopG.lean:26` 的
`zeroFreeAll_of_topG` 明确把

```lean
zeroFreeOn_of_tiedWin_cyc (Fam := FamP) (core := fun Fm => Fm.toFamCore)
  (Tied := fun Fm => ChainTied Fm) ...
```

作为证明体；其中窗口不等式由
`Comparison₂.level_gm_le_on_family_scales` 提供，而它经由
`windowInequality_of_artinInputs` 调用 `core_gm`，`core_gm` 的前提正是
`EAtH` 与 `CoreAtH`。

所以正确的说法不是“最终路径没有 `ChainTied/CoreAtH/core_gm`”，而是：

> **这些结构在最终路径上，但它们不是外部假设；它们由 `shape_of` 与
> `supplyChi` 在路径内部构造出来。**

第一版把“不是假设”误写成了“不是必经节点”。O1/O2 不是最终定理的参数，
但它们作为内部证明义务仍然出现在证明体里；这正是本轮要逐行重建的对象。

## 1. 顶层链

`src/Main.lean:4`：

```lean
theorem riemannHypothesis : RiemannHypothesis := rhOfAll
```

`src/Supplements/Kernels/MainTheorems.lean:7,9`：

```lean
theorem allChi : UpperTheory.EveryCharacter := UpperTheory.FinalTheorems.everyCharacter
theorem rhOfAll : RiemannHypothesis := Formalism.VW.rh_of_every allChi
```

`src/Development/AutomorphicArithmetic/CharacterBoxes/MainConclusion.lean:7,10`：

```lean
theorem UpperTheory.FinalTheorems.everyCharacter_of_row
    (h : UpperTheory.GalStar.Row0b fun h rc => UpperTheory.Zero.LLC.IsRecT h rc) :
    UpperTheory.EveryCharacter :=
  UpperTheory.LiteratureTheorems.every_character_of_literature_of_vWin
    ⟨h, UpperTheory.Zero.LLC.recTExists, h⟩ (UpperTheory.One.vwin_of_row h)

theorem UpperTheory.FinalTheorems.everyCharacter : UpperTheory.EveryCharacter :=
  UpperTheory.FinalTheorems.everyCharacter_of_row
    UpperTheory.Gal.Int.galoisLocalGlobalStrong_recParameter
```

`src/Development/AutomorphicArithmetic/Foundations/GaloisRepresentations/IntegralStructures/RowSrc.lean:6`：

```lean
theorem galoisLocalGlobalStrong_recParameter : UpperTheory.GalStar.Row0b recT :=
  galoisRepresentations_of_thetaLift UpperTheory.TP.K.tLiftK
```

`src/Development/AutomorphicArithmetic/AutomorphicVarieties/ModularityArgument/ThresholdArguments/DenseThresholdCases/VwinOfRow.lean:4`：

```lean
theorem UpperTheory.One.vwin_of_row
    (h : UpperTheory.GalStar.Row0b fun h rc => UpperTheory.Zero.LLC.IsRecT h rc) :
    UpperTheory.Top.VWin :=
  UpperTheory.One.Join.automorphic_window_of_inputs
    (UpperTheory.LiteratureTheorems.OpenImageCondition.mk h)
    UpperTheory.BaseChangeIdentities.baseChangeN h
```

因此顶层是：

\[
\text{Row0b}
\Rightarrow
\text{VWin}
\Rightarrow
\text{ZeroFreeAll}
\Rightarrow
\text{EveryCharacter}
\Rightarrow
\text{RH}.
\]

## 2. `VWin` 如何被造出

`ExistsPageN.lean:44,49`：

```lean
def VWinAt (ψ : PChar) (Ct : ℝ) : Prop := ...
def VWin : Prop := ∀ ψ : PChar, VWinAt ψ 401
```

`vwin_of_row` 只是把 `Row0b` 送进
`automorphic_window_of_inputs`。后者的证明体在
`TopMainZj.lean`：

```lean
theorem UpperTheory.One.Join.automorphic_window_of_inputs
    (O : OpenImageCondition)
    (bc : BaseChangeIsobaricN) (gal : RowT) : VWin :=
  v_window_of_depth_zero_residual_bc_cm O bc gal
    (cm_abelian_inputs_from_literature O)
```

再往下是：

```lean
theorem v_window_of_literal_automorphy_n
    (hN : LiteratureRankNHypothesis) : VWin :=
  v_window_of_automorphy_csd_ss_mono_odd hN
```

`LiteratureRankNHypothesis` 的四个分量由 `local_inputs_from_literature`、
`automorphic_inputs_from_literature`、`galois_cohomology_from_literature` 与
`cm_abelian_inputs_from_literature` 装配，全部从同一个
`OpenImageCondition` 读出。`Row0b` 提供 `OpenImageCondition`，`baseChangeN`
提供 `BaseChangeIsobaricN`，`h` 自己提供 `RowT`。

这条链**不需要** `JointWin(401)`、`ThmBc(401)` 或 `Counts`。那些是
`vwinAt_of_joint` / `vwin_of_counts` 的第二条供给路线。

## 3. `supplyChi` 如何造 `HostExW`

`SupplyChi.lean:8`：

```lean
theorem UpperTheory.Top.supplyChi :
    ∀ ψ : PChar, VWinAt ψ 401 → HostExW (3 / 2) (GChi ψ).req := by
  intro ψ hψ
  exact supplyOfAdm ψ hψ (admissibleClassesTwistedChar ...)
```

`supplyOfAdm` 的证明体在 `ShortNorms/supplyOfAdmOf.lean`。它做三件事：

1. 用 `VWinAt ψ 401` 的 `winPairs` 选窗口与素数对；
2. 用 `hostOfField` 得到 `HostGood` 与 `Shares`；
3. 用 `admissibleClassesTwistedChar` 得到秩、frame、`KerChi` 与 `admitted` 桥。

`EAtH` 的六个字段在 `supplyOfAdmOf.lean` 末尾组装：

```lean
exact ⟨hφo, hkept, hps, hSh, hbd.1, hbd.2⟩
```

其中 `hSh` 来自 `hostOfField` 的 `Shares`，`hbd` 来自
`boundedTw ψ R.toFrame H.toHostRaw ...`。`boundedTw` 的输入是
`PairGood`、`TwistForm`、`ψ.N ∣ H.QS`，三者都由
`fieldChi` / `PairHyp` 给出。因此 `EAtH` 不是从 `CoreAtH` 来，也不是外部假设。

`hostOfField` 与 `admissibleClassesTwistedChar` 都是无参数定理：

```lean
theorem UpperTheory.Top.hostOfField : ∀ eps C0, ... :=
  UpperTheory.T3.hostOfFieldOf UpperTheory.T3.shortNorm UpperTheory.T3.smallOne

theorem UpperTheory.Top.admissibleClassesTwistedChar : ∀ eps, ... := ...
```

## 4. `ZeroFreeAll` 如何用 `ChainTied/CoreAtH/core_gm`

`ZeroFreeAllOfTopG.lean:26`：

```lean
theorem UpperTheory.Top.zeroFreeAll_of_topG
    {la : ℝ} (hla : 1 < la) (h : TopG)
    (hS : ∀ ψ : PChar, HostExW la (GChi ψ).req) : ZeroFreeAll := by
  have key : ZeroFreeOn fun _ => True :=
    zeroFreeOn_of_tiedWin_cyc
      (Fam := FamP) (core := fun Fm => Fm.toFamCore)
      (Tied := fun Fm => ChainTied Fm) hla
      (fun ψ _ => Comparison₂.level_gm_le_on_family_scales _)
      (fun ψ _ => Comparison₂.formB _)
      fun ψ _ => ... -- 从 h 的 FamilyClassConnected 取 Fm 与 ChainTied
  exact key
```

这里的三块内容必须分开看：

1. **`Tied := fun Fm => ChainTied Fm`**：这是 `zeroFreeOn_of_tiedWin_cyc` 的
   `Tied` 谓词，不是定理参数。
2. **`level_gm_le_on_family_scales`**：这是无参数定理，证明体是
   `windowInequality_of_artinInputs (fun Fm => tiedCore_of_chainTied Fm) Λ`。
   它把 `ChainTied` 变成 `FamCoreConstantBounds`（即存在 `i` 使
   `CoreAtH (Fm.D x i).host...`），再调用 `core_gm`。
3. **`h : TopG`**：`TopG` 的定义是

```lean
def TopG : Prop :=
  ∀ la G, 1 < la → HostExW la G.req →
    (∀ Fm, G.cls la Fm → HypV Fm.toFamCore) → FamilyClassConnected (G.cls la)
```

而 `FamilyClassConnected` 的定义是

```lean
def FamilyClassConnected (ℰ : FamClass) : Prop :=
  ∃ eD eL ε₁, 0 < ε₁ ∧ ∀ eps, ... →
    ∃ Fm : FamP eps, ℰ Fm ∧ ∃ K cHH eK CL x0,
      ∀ x ≥ x0, x ∈ Fm.Win → ChainTied Fm eD eL K cHH eK CL x
```

所以 `TopG` 的输出**就是** `ChainTied` 的存在性。`h` 不是“假设
`ChainTied` 已成立”，而是“假设存在一个构造 `ChainTied` 的接口”；这个接口
由 `shape_of` 填充。

`TopG` 的构造在 `TopPlug.lean`：

```lean
theorem zero_free_all_of_green_v_win ... :=
  h.elim fun h =>
    zeroFreeAll_of_topG (la := 3 / 2) (by norm_num)
      (GlobalTheory.Fc.forall_goal_of_shape_of_hyps _ _ _ _
        (UpperTheory.Top.shape_closed_link_n_of_green hG) trivial trivial h)
      (fun ψ => supplyChi ψ (hV ψ))
```

`shape_closed_link_n_of_green` 是 `TopShapeAlt ... TopG` 的定理；
`forall_goal_of_shape_of_hyps` 把它作用到 `HypsAlt` 上，得到 `TopG`。
`shapeWin` / `shape_closed_link_n_of_green` 的证明体负责从 `HypsAlt` 的行、
tie、selection、count 数据构造 `ChainTied`。`linkCore` 是其中一条更显式的
构造路线（`CountF/SlopesMF/.../LinkDIV → ChainTied`），但不是唯一路线。

因此最终路径上的 `ChainTied` 是**构造出来的**，不是外部条件；`CoreAtH`
是 `tiedCore_of_chainTied` 对同一组字段的重装；`core_gm` 是
`EAtH + CoreAtH ⇒ Gm` 上界。

## 5. O1/O2 的准确位置

- **O1（窗口账单来源）**：不是“缺失的假设”。`EAtH` 由
  `hostOfField + boundedTw` 在 `supplyOfAdm` 内构造；`CoreAtH` 由
  `ChainTied` 经 `tiedCore_of_chainTied` 构造；`ChainTied` 由
  `shape_of` / `FamilyClassConnected` 构造。O1 作为“从算术数据推出账单”的
  数学义务仍在，但它在源码证明体里有具体证明项，不是 `Main.lean` 的参数。
- **O2（窗口供给）**：`VWinAt` 由 `vwin_of_row` 从 `Row0b` 造出；
  `HostExW` 由 `supplyChi` 从 `VWinAt` 造出；`VWinAt/HostExW` 的定义已定位。
  `JointWin/ThmBc/Counts` 是 `VWinAt` 的第二条供给路线，不是 `Main.lean`
  的必经节点；“O2 定义缺失”是稀疏镜像造成的误判。

## 6. 无参数与未验证

固定提交检查：

- `axiom`：0 处；
- `sorry`：0 处；
- `admit`：0 处；
- `opaque`：0 处；
- `unsafe`：0 处；
- `Main.lean` 的 `riemannHypothesis` 没有参数；
- `MainTheorems.lean` 的 `allChi`、`rhOfAll` 没有参数；
- `MainConclusion.lean` 的 `everyCharacter`、`everyCharacter_of_row` 只在
  `Row0b` 上参数化，而该参数由无参数定理填充；
- `RowSrc.lean`、`hostOfField`、`admissibleClassesTwistedChar` 都没有外部参数。

所以按源码声明，最终定理是**无参数形式**。但这仍不是“本机已验证的数学定理”：

1. 2026-11-26 的 `lake build` 尝试未完成（见 6.1）；
2. 没有 kernel replay；
3. 没有 `#print axioms`；
4. 仓库 README 自述“no independent build or review”。

## 6.1 2026-11-26 编译尝试记录

在云主机安装 Lean 4.33.1，按固定提交克隆仓库并执行 `lake build Main`。结果：

- 仓库 git 树 175,192 个条目，其中 174,793 个 `.lean` 文件；完整 checkout 未完成（停止时工作树 17,262 个 `.lean`）。
- `lake update` 未完成，Mathlib 依赖没有预构建缓存。
- `lake build Main` 返回 `error: Main: some modules have bad imports` / `build failed`。
- 因此没有生成项目 olean，也没有条件运行 `#print axioms`。

这是构建环境不完整导致的失败，不是源码声明链的数学反例。结论仍停留在“声明级审计”。

## 7. 对论文的修正要求

第 1、2、8、9、10–13、21 章和摘要必须按本版重写：

- 删除“最终路径不经过 `ChainTied/CoreAtH/core_gm`”；
- 改为“最终路径经过这些结构，但它们由 `shape_of` / `supplyChi` 构造，
  不是 `Main.lean` 的外部假设”；
- 删除“O1 只是 Part IV 替代路线”；
- 改为“O1 是最终路径上的内部证明义务，已由 `hostOfField+boundedTw` 与
  `shape_of` 的 `ChainTied` 构造项填充”；
- 保留“未编译、未 kernel replay”的验证边界。

这条修正比第一版更接近源码；第一版把“不是假设”误读成“不在路径上”，
本版纠正这个方向。

## 8. 目标 A 补丁（2026-11-26）

本节覆盖并细化第 4 节末尾的 `topDesWin` 描述。

- `shapeWin` 与 `shape_closed_link_n_of_green` **都不走** `linkCore`。两者都调用
  `topDesWin`，实参为 `Cabs=2,C0=3,eD=2,eL=0`。
- `topDesWin` 的九个输入是 `LinkN/LinkEta/LinkIRR/SmallLevelRankEq/LinkDIVt/
  NuFullF+MuRank/LinkG/LinkS/LinkGLOBAL`。前六个先合成
  `LinkG + LinkS + LinkIRR + LinkDIV + LinkMu = GlobalTheoremInputs`，再由
  `LinkGLOBAL` 产出 `ChainTied`。
- `LinkN + LinkEta + SmallLevelRankEq → DIVinN`，`LinkDIVt : LinkEta → DIVinN →
  LinkDIV`；`NuFullF+MuRank` 经 `muTu_of_tuSize`、`J.muDGam_of_fact` 合成
  `LinkMu`。
- 最终路径的 `(eD,eL)=(2,0)`，故 `core_gm` 给 `1/2+9ε`，不是抽象的
  `eD+eL`。若最终陈述要 `1/2+ε`，必须重参数化 `ε`。
- `large_x_eventually` 锁定到
  `Formalism.LFunctionChainParameters.LErr.large_x_eventually`
  （`SubThreeMulLogTwoLe.lean:319`），不是同名的
  `OneLeThresholdMulPowers.lean:867`。

详细逐行记录见：

- `../phase8_5/core_gm_line_by_line.md`
- `../phase8_5/shapewin_line_by_line.md`
