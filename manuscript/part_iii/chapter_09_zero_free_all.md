# 第 9 章 从窗口到 `ZeroFreeAll`

## 9.1 目标与修正

第 6–8 章给出了三类输入：

- 自守—Galois/文献/theta 数据；
- `VWin`/`HostExW` 的窗口供给；
- `ChainTied`/`CoreAtH` 的窗口账单。

本章把它们接到
\[
\operatorname{ZeroFreeAll}
:=\forall \psi\in\mathrm{PChar},\quad
\forall s,\quad \frac12<\operatorname{Re}s
\Longrightarrow L(\psi,s)\ne0.
\tag{9.1}
\]

先纠正上一版的一个方向性错误。上一版说 `zeroFreeAll_of_topG` 的最终路径
“不需要 `ChainTied/CoreAtH/core_gm`”。源码不是这样：`zeroFreeAll_of_topG`
的证明体把 `Tied := fun Fm => ChainTied Fm` 传给
`zeroFreeOn_of_tiedWin_cyc`，而 `level_gm_le_on_family_scales` 又通过
`windowInequality_of_artinInputs` 调用 `core_gm`，`core_gm` 的前提是
`EAtH + CoreAtH`。

正确的区分是：

- 这些结构**在最终路径上**；
- 它们**不是 `Main.lean` 的外部假设**，而是由 `shapeWin` 与 `supplyChi`
  在路径内部构造出来的。

因此本章不把 `ChainTied` 写成“替代路线”，而是写成“最终路径上的内部构造”。

## 9.2 三个窗口谓词

源码 `TopWin.lean` 把窗口条件分成三层：

**定义 9.1（`ChebyshevInequalityOnWindows`）** 对每个 \(eD,eL,\varepsilon>0\)
和每个 `Fam eps`，若
\[
EFamC(\Lambda,\operatorname{core}(Fm))
\tag{9.2}
\]
且 `Fm` 在窗口上有 `Tied` 参数 \(eD,eL\)，则存在 \(x_1\)，使对所有
\(x\ge x_1\) 和窗口点 \(x\in\operatorname{Win}(Fm)\)，
\[
\Lambda.Gm(x)\le x^{1/2+(eD+eL+7)\varepsilon}.
\tag{9.3}
\]

**定义 9.2（`ChebyshevInequalityAtWindowScale`）** 存在
\(eD,eL,\varepsilon_1>0\)，使对每个 \(0<\varepsilon<\varepsilon_1\)，存在一个
`Fam eps`，满足 (9.2)、窗口条件 `Windows la` 和
`ChebyshevInequalityOnFamilyWindows`。

**定义 9.3（`TiedAll`）** 存在 \(eD,eL,\varepsilon_1>0\)，使对每个
\(0<\varepsilon<\varepsilon_1\)，存在一个 `Fam eps`，满足 (9.2)、`WinAll`
和 `ChebyshevInequalityOnFamilyWindows`。

**[I]** 这些定义把“任意远窗口上都有 `core_gm` 上界”写成三个不同强度的接口。
`ChebyshevInequalityOnWindows` 是全局版本，`...AtWindowScale` 是固定尺度版本，
`TiedAll` 是任意远窗口版本。

## 9.3 `level_of_tiedWin` 的证明

**定理 9.1（`level_of_tiedWin`）** 设 \(\Lambda\) 是一个 `Level`，\(la>1\)。
若

1. \(\Lambda\) 满足 `ChebyshevInequalityOnWindows`；
2. \(\Lambda\) 满足 `FormBAt la`；
3. \(\Lambda\) 满足 `ChebyshevInequalityAtWindowScale la`；

则
\[
\Lambda.\operatorname{ZeroFreeLevel}.
\tag{9.4}
\]

**证明 [P].** 取 \(\psi\in\Lambda.KEPT\)，\(s\) 满足
\(\operatorname{Re}s>1/2\)，并假设 \(L(\psi,s)=0\)。令
\[
m=\min\left(\operatorname{Re}s-\frac12,\frac12\right)>0,
\qquad
\theta=\frac12+\frac m2.
\tag{9.5}
\]
由 `ChebyshevInequalityAtWindowScale`，存在 \(eD,eL,\varepsilon_1>0\)。由
`exists_small_eps` 取 \(\varepsilon>0\)，使
\[
\varepsilon<\varepsilon_1,\qquad
(eD+eL+7)\varepsilon\le\frac m2.
\tag{9.6}
\]
窗口尺度条件给出一个 `Fam eps`，满足 (9.2)、窗口和 `Tied`。全局窗口不等式
(9.3) 给出 \(x_1\)，使对所有 \(x\ge x_1\)、窗口点 \(x\)，
\[
\Lambda.Gm(x)\le x^{1/2+(eD+eL+7)\varepsilon}
\le x^{1/2+m/2}=x^\theta.
\tag{9.7}
\]
而 `FormBAt la` 把任意远窗口上的 \(\Lambda.Gm(x)\le x^\theta\) 转成
\(\Lambda.\operatorname{ZeroFreeAbove}(\theta)\)。于是 \(L(\psi,s)\ne0\)，
与假设矛盾。证毕。

这个证明的数学内容就是第 4.7 节的“用假定零点压指数”：假定零点给出一个
略高于 \(1/2\) 的 \(\theta\)，窗口上界在足够小的 \(\varepsilon\) 下压到
\(\theta\)，再由 Landau/`FormB` 排除。`level_of_tiedWin` 没有新增解析估计；
它把 (9.3) 和 `FormBAt` 接起来。

## 9.4 从单个 level 到 `ZeroFreeOn`

**定理 9.2（`zeroFreeOn_of_tiedWin`）** 设 \(Q\) 是 `PChar` 上的谓词。若对每个
满足 \(Q(\psi)\) 的 \(\psi\)，存在一个 level \(\Lambda\)、尺度 \(la>1\)，使
\[
\psi\in\Lambda.KEPT,\quad
\Lambda\text{ 满足 (9.2) 的窗口不等式},\quad
\Lambda\text{ 满足 }FormB,\quad
\Lambda\text{ 满足固定尺度窗口条件},
\tag{9.8}
\]
则
\[
\operatorname{ZeroFreeOn}(Q)
:=\forall\psi,\ Q(\psi)\Rightarrow
\forall s,\ \frac12<\operatorname{Re}s\Rightarrow L(\psi,s)\ne0.
\tag{9.9}
\]

**证明 [P].** 对每个 \(\psi\)，取 (9.8) 的 level \(\Lambda\)，应用定理 9.1
得到 \(\Lambda.\operatorname{ZeroFreeLevel}\)。由 \(\psi\in\Lambda.KEPT\)，
得到 \(L(\psi,s)\ne0\)。证毕。

**推论 9.3（`zeroFreeOn_of_tiedWin_cyc`）** 若对每个 \(\psi\) 取
\[
\Lambda=\operatorname{Level.cyc}(\psi),
\tag{9.10}
\]
并满足定理 9.2 的三个窗口条件，则 `ZeroFreeOn(Q)` 成立。

**证明 [P].** `Level.mem_cyc ψ` 给出 \(\psi\in\Lambda.KEPT\)。其余条件按
(9.8) 逐项代入定理 9.2。证毕。

这就把第 9.1 节的目标接到单族 `ZeroFree`：
`zeroFreeOn_of_tiedWin_cyc` 不是黑箱，而是一个由
`level_of_tiedWin` 和 `zeroFreeOn_of_levels` 组成的短证明。

## 9.5 `zeroFreeAll_of_topG` 的精确证明体

源码在 `ZeroFreeAllOfTopG.lean:26` 给出：

```lean
theorem UpperTheory.Top.zeroFreeAll_of_topG
    {la : ℝ} (hla : 1 < la) (h : TopG)
    (hS : ∀ ψ : PChar, HostExW la (GChi ψ).req) : ZeroFreeAll := by
  have key : ZeroFreeOn fun _ => True :=
    zeroFreeOn_of_tiedWin_cyc (Fam := FamP) (core := fun Fm => Fm.toFamCore)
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

它的证明体可以拆成四个动作：

1. **取 `TopG` 的见证。** `h la (GChi ψ) hla (hS ψ) (hypV_of_cls ψ la)` 给出
   `FamilyClassConnected (GChi ψ).cls la`。由定义，这给出 \(eD,eL,\varepsilon_1\)
   与每个 \(\varepsilon\) 下的 `Fm`，并且 `Fm` 满足 `ChainTied`。
2. **取 `HostExW`。** `hS ψ` 是 `supplyChi ψ (hV ψ)`，把 `VWinAt ψ 401`
   变成 `HostExW (3/2) (GChi ψ).req`。
3. **取窗口不等式。** `level_gm_le_on_family_scales` 是
   `ChebyshevInequalityOnWindows ... ChainTied`，它的证明体是
   `windowInequality_of_artinInputs (fun Fm => tiedCore_of_chainTied Fm)`，
   再调用 `core_gm`。
4. **取 `FormB`。** `Comparison₂.formB` 把 `Level.cyc ψ` 的窗口上界转成
   `FormBAt 3/2`，于是定理 9.1 可用。

因此 `zeroFreeAll_of_topG` 的输入不是“已经证明的 `ChainTied`”，而是
`TopG` 这个**构造 `ChainTied` 的接口**。`TopG` 本身由 `shapeWin` 填充：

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

`forall_goal_of_shape_of_hyps` 把 `TopShapeAlt ... TopG` 作用到 `HypsAlt` 上，
得到 `TopG`。`shapeWin`/`shape_closed_link_n_of_green` 的证明体都落到
`topDesWin`，用九项闭包条件合成 `ChainTied`（第 8.5 节）。所以第 9.5 节的
第一项不是外部假设，而是路径内部的构造结果。

## 9.6 最终组装链

把第 8 章的 `VWin` 与 `supplyChi`、第 9.5 节的 `TopG`、第 13 章的
`core_gm` 放在一起，最终链是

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
\Rightarrow \text{ZeroFreeAll}.
\end{aligned}}
\tag{9.11}
\]

其中：

- `VWin` 由 `vwin_of_row` 从 `Row0b` 给出；
- `HostExW` 由 `supplyChi` 从 `VWinAt` 给出；
- `TopG` 由 `shapeWin` / `shape_closed_link_n_of_green` 给出；
- `FamilyClassConnected` 是 `TopG` 的输出，它直接给出 `ChainTied`；
- `CoreAtH` 由 `tiedCore_of_chainTied` 重装；
- `core_gm` 由 `EAtH + CoreAtH` 给出 `ChebyshevInequalityOnWindows`；
- `zeroFreeOn_of_tiedWin_cyc` 把窗口不等式接到 `ZeroFreeAll`。

这条链的每一步都是源码里的具体声明，不是“把多个条件堆在一起”的摘要。
但要注意：`ChainTied` 的内部字段（`TiePts/TieGlobal/TieLocal/TieArith`）
由 `topDesWin` 的九项合成；本章只重建到“九项 ⇒ `ChainTied`”这一层，
九项各自的内部证明体（`link_g/link_eta/link_irr/link_brest/link_alt/link_gl/link_ex`）
仍未逐行重写。

## 9.7 第二条路线：`JointWin/ThmBc/Counts` 与 `linkCore`

源码保留了另一套更细的供给条件，需要与最终路径分开。

**`VWinAt` 的第二条路线。** `vwinAt_of_joint` 证明
\[
\operatorname{JointWin}(Ct)+\operatorname{ThmBc}(Ct)
\Rightarrow
\operatorname{VWinAt}(\psi,Ct),
\tag{9.12}
\]
`vwin_of_joint` 再把它提升到 `VWin`。`vwin_of_counts` 给出更具体的
`ThmBab(K,401) + ThmBcFree + CountI/II/III/V/Z + Poitou–Tate + ... ⇒ VWin`。
这条路线适合审计 Sha 长度界，但不是 `Main.lean` 的 `vwin_of_row`。

**`ChainTied` 的第二条路线。** `linkCore` 从
`CountF/SlopesMF/SlopesNF/LatF/NodesF/FrameF/LossFS/CharF/WinF/ChosenTT/ChosenQD/ChosenThin/LinkIRR/LinkDIV`
造 `ChainTied`。这是一条独立于 `shapeWin` 的显式构造路线；`shapeWin` 走的是
`topDesWin` 的九项合成。两条路线都以 `ChainTied` 为输出，不是以它为输入。

**`EAtH` 的第二条路线。** `EAtH.explicit_formula_error_of_host_conditions`
从 `HostConditions + Shares + 常数界` 装配 `EAtH`；最终路径的
`supplyOfAdm` 用的是 `hostOfField + boundedTw`。两条都是构造子，不是假设。

这些“第二条路线”是本稿审计 Sha 账本和族级对齐时的辅助材料。它们可以独立
成立，也可以被最终路径绕过；不能把它们的存在反过来说成“最终路径需要它们”。

## 9.8 为什么不能把 `ZeroFreeAll` 当成已证

`ZeroFreeAll` 的源码最终路径需要：

1. 每个原特征都有一个可用的 `VWin`；由 `vwin_of_row` 从 `Row0b` 给出；
2. 每个 `VWinAt` 都通过 `supplyChi` 给出 `HostExW (3/2) (GChi ψ).req`；
3. `TopG` 的 `FamilyClassConnected` 前提成立；由 `shapeWin` 的 `topDesWin`
   九项从 `HypsAlt` 构造；
4. `zeroFreeAll_of_topG` 把 `TopG` 与 `HostExW` 变成 `ZeroFreeAll`。

这条路径包含 `ChainTied/CoreAtH/core_gm`，但它们由第 3 步构造，不是第 1–2 步
的假设。真正的外部输入是 `Row0b` 与 `HypsAlt` 的文献数据；`Row0b` 由
`galoisLocalGlobalStrong_recParameter` 填充，文献数据由
`OpenLiteratureStatements` 填充。

因此当前稿的 (9.11) 不再写成“源码无条件 + Part IV 条件替代”。正确的写法是：

\[
\text{源码声明层：RH 无参数；}
\qquad
\text{证明体内部：O1/O2 作为构造义务被填充。}
\tag{9.13}
\]

## 9.9 本章的状态

- **[P]** `level_of_tiedWin` 的 \(\varepsilon/\theta\) 选择、
  `zeroFreeOn_of_tiedWin` 的逐特征归约、
  `zeroFreeOn_of_tiedWin_cyc` 的 `Level.cyc` 实例化、
  `zeroFreeAll_of_topG` 的 `TopG/HostExW/ChainTied` 三参数拆解。
- **[I]** `TopG` 的 `FamilyClassConnected` 构造、`shapeWin` 的 `topDesWin`
  九项合成、九项各自的内部证明体、`level_gm_le_on_family_scales`
  的 `CoreAtH` 重装。
- **[C]** `TopWin.lean:68-93`、`ZeroFreeAllOfTopG.lean:26-34`、
  `DivinNOfHypV.lean:13`、`LevelGmLeOnFamilyScales.lean:28-31`、
  `TopPlug.lean:15`、`EveryCharacter.lean` 的 `plugWin` 源码声明。
- **[F]** 未做 `lake build`/kernel replay。O1/O2 是最终路径上的内部构造义务，
  不是 `Main.lean` 的参数；但“源码声明层无参数”仍不等于“本机已验证”。
