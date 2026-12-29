# 第 10 章 窗口账单 I：`EAtH` 的最终装配

## 10.1 这一章的对象

第 13 章要证明加权 Chebyshev 型函数的上界：
\[
\Lambda.Gm(x)\le x^{1/2+(eD+eL+7)\varepsilon}.
\tag{10.1}
\]
这个界不是从“零点不存在”推出来的，也不是单纯由显式公式自动给出的。它需要一组窗口误差数据。源码把其中一层数据打包为 `EAtH`。

**定义 10.1（`EAtH` 的六个字段）** 固定一个 `Level` \(\Lambda\)、一个 `HostRaw` \(H\)、一个素数/高度集合 `TT`，以及实数 \(x,\varepsilon,C\)。`EAtH` 由以下字段组成：

1. `o_eq`：\(\Lambda.o\) 与 `Frame` 的指数一致；
2. `kept`：保留特征集合与 \(\Lambda.KEPT\) 对齐；
3. `ps`：主特征的选择与 `Level.psK` 对齐；
4. `shares`：`TT` 上的局部计数与 \(\varphi.\lam\) 的分配关系；
5. `bdG`：Chebyshev 主项的误差上界；
6. `bdL`：对数导数项的误差上界。

源码形式是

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

`shares` 的完整定义在 `ExplicitFormulaErrorOfHostConditions.lean:139`：

```lean
def Shares (TT : Finset φ.A) (δ : ℝ) : Prop :=
  ∀ γ : φ.A, |((TT.filter fun t => t - γ ∈ φ.A0).card : ℝ) - φ.lam γ * (TT.card : ℝ)|
    ≤ δ * (TT.card : ℝ)
```

这是**局部计数表**：对每个 \(\gamma\)，比较 `TT` 中落在 \(\gamma+A_0\) 的数目与 \(\varphi.\lam(\gamma)\,|TT|\)。它不是全局格尺寸不等式。

## 10.2 显式公式误差的形状

设
\[
G_z(x)=\sum_{n\le x}\frac{\Lambda(n)}{n}
\quad\text{或相应的 Chebyshev 型实函数},
\tag{10.2}
\]
具体归一化按第 3 章固定。对特征族，定义实值加权和
\[
Gm(F,x)=G_z(x)+
\sum_{\psi\in F,\, \psi\ne\mathbf1}
a_\psi\operatorname{Re}G_\chi(\psi,x).
\tag{10.3}
\]
这里 \(a_\psi>0\) 是族权重；第 14 章会说明它对留数正性的作用。

显式公式把 \(Gm\) 写成主项、零点贡献和误差项之和。`EAtH` 只负责把误差项拆成两份：
\[
\bigl|\text{Chebyshev 误差}\bigr|
\le B_G(x;\mathrm{TT},C),
\qquad
\bigl|\text{对数导数误差}\bigr|
\le B_L(x;\mathrm{TT},C).
\tag{10.4}
\]
`bdG`、`bdL` 就是这两个界。它们依赖 `TT` 的局部数据、\(\varepsilon\) 和常数 \(C\)，但不依赖某个具体零点位置。

## 10.3 旧 No-Go 的修正

上一版把 (10.4) 写成“来源没有在已定位源码中写成一条从算术/几何数据推出的定理”，并据此把 `EAtH` 列为 O1 缺口。这个判断漏掉了 `supplyOfAdmOf` 的最终装配。

`supplyOfAdmOf` 的末尾是

```lean
refine ⟨R, H, q0, hRV, hCT, hGood, ?_, ?_⟩
· have hprime : ∀ l : ℕ, Nat.Prime l → l ∣ H.QS → l ∣ 2 * ψ.N := ...
  have hbd := UpperTheory.Top.boundedTw ψ R.toFrame H.toHostRaw eps Y s.x heps hx1.le
    hW.up htw hker.1 hprime (by rw [hHq, hHd]; exact hW.good)
  rw [hs] at hSh ⊢
  exact ⟨hφo, hkept, hps, hSh, hbd.1, hbd.2⟩
```

六个字段的供应者是：

- `hφo`：`fieldChi` 给出 `φ.o = (Level.cyc ψ).o`；
- `hkept`、`hps`：`fieldChi` 给出的 `HostRaw` 字段；
- `hSh`：`hostOfField` 给出的 `Shares`；
- `hbd.1`、`hbd.2`：`boundedTw` 给出的 `bdG` 与 `bdL`。

`boundedTw` 的输入是 `PairGood`、`TwistForm`、`ψ.N ∣ H.QS`，由
`PairHyp` 与 `fieldChi` 提供：

```lean
theorem UpperTheory.Top.boundedTw :
    ∀ (ψ : PChar) (φ : Frame) (H : HostRaw φ) (eps Y x : ℝ), 0 < eps → 1 ≤ x → Y ≤ x →
      TwistForm ψ H → ψ.N ∣ H.QS →
      (∀ l : ℕ, l.Prime → l ∣ H.QS → l ∣ 2 * ψ.N) → PairGood ψ.N eps Y x H.q H.d →
      H.BoundedCharsPointwise (Level.cyc ψ).KEPT x eps ∧
        ∀ θ ∈ H.Bounded (Level.cyc ψ).KEPT, ∀ (N : ℕ) [NeZero N] (χ : DirichletCharacter ℂ N),
          H.IsPrimOf θ χ → ‖An.logDerivativeAtOne χ‖ ≤ 4 * Real.log x
```

因此 `EAtH` 的六个字段不是“缺失的算术证明”，而是在 `supplyChi` 内部的
装配结果。`HostConditions` 路线

```lean
theorem EAtH.explicit_formula_error_of_host_conditions
    (h : HostConditions T κ X x H) (hs : φ.Shares TT (x ^ (-1 + T.eps))) :
    EAtH (T.level φ.o) H TT x T.eps (κ.C * T.J)
```

是另一条充分条件，不是最终路径的唯一入口。把 `HostConditions` 当成
“`EAtH` 必须经过的假设”会误读 `supplyOfAdm`。

## 10.4 `shares` 的数学含义

`shares` 不是“全局格尺寸不等式”，而是局部计数表：对 `TT` 中的每个高度/素数点，比较局部因子出现的次数与 `Frame` 的 `lam` 分配。它可以写成
\[
\mathrm{shares}(t)=
\bigl(\text{局部计数 }n_t,\ \text{分配 }\lam_t\bigr),
\qquad t\in\mathrm{TT},
\tag{10.5}
\]
并要求二者在允许的误差范围内一致。

为什么需要它？因为 `Gm` 的显式公式误差不是只由全局长度决定，还由每个局部因子的重数和特征分配决定。若 `shares` 不一致，`bdG`/`bdL` 就不能把误差写成统一的幂次。

**[I]** 本稿不把 (10.5) 写成具体公式，因为 `Shares` 的计数定义已经在
`ExplicitFormulaErrorOfHostConditions.lean:139` 定位，但 `hostOfField` 如何
逐点验证它仍需逐声明核对。这里只保留它在账本中的位置：它是 `EAtH` 的局部
输入，不是 `core_gm` 的结论。

## 10.5 与 `CoreAtH` 的分工

`EAtH` 只提供“误差项的上界接口”。它不提供：

- 尺寸预算 `SizeData₂`；
- 误差窗口 `ErrWindows`；
- 边界/范数界 `BNBoundsU`；
- 薄尺度 `ThinScales`；
- 成本窗口 `CostWindows`；
- `RestSize` 的计数比较。

这些在第 11 章的 `CoreAtH` 中。把 `EAtH` 与 `CoreAtH` 合并成一个“窗口账单”会掩盖两层不同的数学内容：`EAtH` 是误差项的形状，`CoreAtH` 是尺寸和预算的可实现性。

## 10.6 本章的状态

- **[P]** `Gm` 的定义、`EAtH` 六字段的数学翻译、误差拆成 `bdG/bdL` 的组织、
  `supplyOfAdmOf` 末尾的六字段装配。
- **[I]** `Shares` 的逐点验证、`bdG/bdL` 的具体公式、`hostOfField` 的
  `shortNorm/smallOne` 内部证明。
- **[C]** `ExplicitFormulaErrorOfHostConditions.lean:144` 的结构定义；
  `ShortNorms/supplyOfAdmOf.lean` 的装配体；`BoundedTw.lean:45` 的
  `boundedTw` 声明。
- **[F]** 未做 `lake build`/kernel replay。`EAtH` 在最终路径上有构造项，
  但“有构造项”仍不等于“已独立核验每个内部估计”。
