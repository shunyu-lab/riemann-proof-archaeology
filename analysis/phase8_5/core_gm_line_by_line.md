# `core_gm` 逐行审计

审计对象：`src/Development/AutomorphicArithmetic/PrimitiveCosets/CoreGm.lean`，固定提交 `7cbf7a0c32fca1badf05931879a37c3f8a2b03b4`。

结论：`core_gm` 的证明体已在源码层逐行展开。它不是把指数 7 当作公设，而是由四条可分别检查的输入拼出的：

1. `Deduction.ch_core` 给出 `x^{1/2+(C_in+3)ε}+SigA`；
2. `ch_top` 把 `CErr(C)` 收到 `C.eDiv+C.eLoss+3`；
3. `charsA`/`CoreAtH` 把 `C.eDiv≤eD`、`C.eLoss≤eL` 固定；
4. `sigA_le` 与 `x^ε≥1+4Λ.o` 吸收 `SigA`，补上最后一个 1。

因此“7”的账本是可复核的：`3 + 3 + 1`。

## 1. 签名与量词顺序

源码 `CoreGm.lean:12–15`：

```lean
theorem UpperTheory.Comparison₂.core_gm :
    ∀ (Λ : Level) (eD eL K cHH eK C eps : ℝ), 0 < eps → ∃ x1 : ℝ, ∀ x ≥ x1,
      ∀ (φ : Frame) (H : HostAx φ) (TT : Finset φ.A),
        EAtH Λ H.toHostRaw TT x eps C →
        CoreAtH H.toHostRaw TT eD eL K cHH eK eps x →
          Λ.Gm x ≤ x ^ ((1 : ℝ) / 2 + (eD + eL + 7) * eps)
```

量词顺序值得注意：`x1` 只依赖 `Λ,eD,eL,K,cHH,eK,C,eps`，不依赖后面的 `φ,H,TT`。所以阈值对整族 `Frame` 一致，而不是每个 `φ` 各自的阈值。`eD,eL,K,cHH,eK,C` 是外部给定的实数；`EAtH` 与 `CoreAtH` 以 `x` 为参数，二者的见证随 `x` 变。

`CoreGm.lean:16` 只引入这些参数，不假设 `eD,eL` 非负；非负性在 `:46` 从 `CoreAtH` 的数据里推出。

## 2. 三个阈值

源码 `:17–25`：

```lean
have ho : (0 : ℝ) ≤ Λ.o := Nat.cast_nonneg _
have hc : |(3 * (Λ.o : ℝ) + 1)⁻¹| ≤ 1 := ...
obtain ⟨x₁, hx₁⟩ := Deduction.ch_core (max (eD + eL) 0 + 3) eps C
  (koOf Λ) (3 * (Λ.o : ℝ) + 1)⁻¹ (4 * (Λ.o : ℝ)) ...
obtain ⟨x₂, hx₂⟩ := large_x_eventually eps K cHH eK heps
obtain ⟨x₃, hx₃⟩ := Filter.eventually_atTop.1
  ((tendsto_rpow_atTop heps).eventually_ge_atTop (1 + 4 * (Λ.o : ℝ)))
refine ⟨max x₁ (max x₂ x₃), ...⟩
```

三处阈值分别是：

- `x₁`：`ch_core` 的阈值，输入 `C_in = max(eD+eL,0)+3`、`CE = koOf Λ`、`Ko = (3Λ.o+1)⁻¹`、`c = (3Λ.o+1)⁻¹`、`M = 4Λ.o`；
- `x₂`：`large_x_eventually eps K cHH eK` 的阈值，保证 `log x≤x^ε` 且 `KBig K cHH eK≤x^ε`；
- `x₃`：`x^ε ≥ 1+4Λ.o` 的阈值。

最终 `x₁ := max x₁ (max x₂ x₃)`。三者只改起点，不改指数。

`hc` 的作用只是满足 `ch_core` 的 `|c|≤1`：因为 `Λ.o` 是自然数，`3Λ.o+1≥1`，所以其倒数在 `[0,1]`。

## 3. `C_in` 与 `CErr` 的两次收缩

`ch_core` 的签名在 `ChCore.lean:343`：

```lean
theorem ch_core (C ε CE Ko c M : ℝ) (hC : 0 ≤ C) (hε : 0 < ε) (hc : |c| ≤ 1) :
  ∃ x1, ∀ x ≥ x1, ...,
    GmA D ell Kp c x ≤ x ^ (1/2 + (C + 3) * ε) + SigA D ell A0 Kp x
```

所以传入 `C_in=max(eD+eL,0)+3` 后，`ch_core` 直接给出

\[
GmA \le x^{1/2+(C_{\rm in}+3)\varepsilon}+SigA.
\tag{1}
\]

`CoreGm.lean:31–46` 解 `CoreAtH`，得到 `Dd,Cc,...`；`:46` 用 `w5`（`Dd.a` 的下界）与 `Dd.a` 的非负性推出 `0≤eD+eL`，于是 `:47`

```lean
rw [max_eq_left hE0] at hx₁
```

把 `C_in` 化为 `eD+eL+3`。这一步不是新的估计，只是去掉 `max`。

`:51–54` 再把 `CErr` 收到 `eD+eL+3`：

```lean
have hExp : Dd.x ^ (CErr Cc * Dd.ε) ≤ Dd.x ^ ((eD + eL + 3) * Dd.ε) := by
  refine Real.rpow_le_rpow_of_exponent_le w1 (mul_le_mul_of_nonneg_right ?_ w2.le)
  unfold CErr
  linarith
```

`CErr` 的定义在 `ErrorFormsWeakWindowsFalse.lean:19`：

```lean
def CErr (C : Consts) := C.eDiv + C.eLoss + 3
```

`CoreAtH` 给出 `C.eDiv≤eD`、`C.eLoss≤eL`；因此

\[
CErr(C)\le eD+eL+3.
\tag{2}
\]

`w1` 是 `1<Dd.x`，`w2` 是 `0<Dd.ε`，所以 `rpow_le_rpow_of_exponent_le` 可用。于是 `ch_top` 的误差项被放大为

\[
x^{(eD+eL+3)\varepsilon}\cdot \text{errorBracket}.
\tag{3}
\]

这里的第一份 3 来自 `CErr` 的三个固定项（除法、损失、额外的 1），不是来自 `eD/eL`。

## 4. `hmain`：把 `ch_top` 送进 `ch_core`

`:55–60`：

```lean
have hmain := hx₁ _ g1 φ.A m (arith H.toHostRaw) _ ell N TT T2 a w
  Dd.b Dd.b' Dd.k Dd.a η X' θ φ.A0 (keptA Λ H.toHostRaw)
  (hostFactsS φ H) hb ha hk w7 w8 hSz hThin hCost hRest hT2
  (charsA Λ φ H TT _ _ C ell hx0 hE hell)
  (fun u hu => by
    obtain ⟨v, rfl⟩ := hcov u hu
    exact le_trans
      (Deduction.ch_top Dd tr Cc Xpp eK K _ ell N TT T2 a w eT eP hId hLed hWin hBN hLX' v)
      (mul_le_mul_of_nonneg_right hExp hBr))
```

逐项对应：

| `ch_core` 参数 | 实际项 | 来源 |
|---|---|---|
| `C` | `max(eD+eL,0)+3` | `CoreGm.lean:21` |
| `CE` | `koOf Λ` | `:21` |
| `Ko` | `(3Λ.o+1)⁻¹` | `:21` |
| `c` | `(3Λ.o+1)⁻¹` | `:21` |
| `M` | `4Λ.o` | `:21` |
| `C` 的 `0≤C` | `max(...)+3≥3` | `:22` |
| `|c|≤1` | `hc` | `:18–19` |
| `m≤x^{1/2+ε/2}` | `w7` | `CoreAtH` |
| `xm≤k` | `w8` | `CoreAtH` |
| `SizesA` | `hSz` | `CoreAtH` |
| `ThinScales` | `hThin` | `CoreAtH` |
| `CostWindows` | `hCost` | `CoreAtH` |
| `RestSize` | `hRest` | `CoreAtH` |
| `T2⊆A0` | `hT2` | `CoreAtH` |
| `CharsA` | `charsA Λ φ H TT ...` | `charsA.lean` |
| `gapA` 上界 | `ch_top + hExp` | `:59–60` |

`hcov` 把 `A0` 的每个 `u` 写成某个 `v` 的像；这一步只是把 `∀u∈A0` 的 `gapA` 条件化为 `∀v` 的 `ch_top` 条件。`hBr` 是 `errorBracketSizeWindows` 的非负性，`:48–50` 用 `positivity` 得到。

`:61` 用 `gmA_eq` 把 `GmA` 的左端改写为 `Λ.Gm`；`:62` 用 `sigA_le` 得到 `SigA` 的界。两者都是 `CoreAtH`/`EAtH` 与 `charsA` 的接口，不是新的假设。

## 5. 最后三步：`h1,h3,h4`

源码 `:63–74`：

```lean
have h1 : Dd.x ^ (1/2 + Dd.ε) ≤ Dd.x ^ (1/2 + (eD+eL+3+3)*Dd.ε) :=
  Real.rpow_le_rpow_of_exponent_le w1 (by nlinarith)
have h2 : Dd.x ^ (1/2 + (eD+eL+7)*Dd.ε)
    = Dd.x ^ Dd.ε * Dd.x ^ (1/2 + (eD+eL+3+3)*Dd.ε) := by
  rw [← Real.rpow_add hx0]; congr 1; ring
have h3 := mul_le_mul_of_nonneg_right (hx₃ _ g3)
  (Real.rpow_nonneg hx0.le (1/2 + (eD+eL+3+3)*Dd.ε))
have h4 := mul_le_mul_of_nonneg_left h1 (show 0 ≤ 4*Λ.o by positivity)
rw [h2]
linarith
```

对应数学：

- `h1`：`x^{1/2+ε} ≤ x^{1/2+(eD+eL+6)ε}`，因为 `eD+eL≥0`；
- `h3`：`4Λ.o ≤ x^ε`，再乘 `x^{1/2+(eD+eL+6)ε}`；
- `h4`：`4Λ.o x^{1/2+ε} ≤ 4Λ.o x^{1/2+(eD+eL+6)ε}`；
- `h2`：`x^{1/2+(eD+eL+7)ε}=x^ε x^{1/2+(eD+eL+6)ε}`。

`linarith` 合并 `hmain`（`Gm≤x^{1/2+(eD+eL+6)ε}+4Λ.o x^{1/2+ε}`）、`h3`、`h4`，得到

\[
\Lambda.Gm(x)\le x^{1/2+(eD+eL+7)\varepsilon}.
\tag{4}
\]

## 6. 指数 7 的账本

\[
\underbrace{3}_{CErr\text{ 的固定项}}
+\underbrace{3}_{ch\_core\text{ 的 }C+3}
+\underbrace{1}_{x^\varepsilon\text{ 吸收 }4\Lambda.o}
=7.
\tag{5}
\]

更细地：

| 项 | 出处 | 是否依赖 `x` | 是否依赖 `φ` |
|---|---|---|---|
| `eD+eL` | `CoreAtH` 的 `eDiv/eLoss` 上界 | 否 | 否 |
| 第一个 3 | `CErr = eDiv+eLoss+3` | 否 | 否 |
| 第二个 3 | `ch_core` 的 `C+3` | 否 | 否 |
| 最后一个 1 | `x^ε≥1+4Λ.o` | 只改阈值 `x₃` | 通过 `Λ.o` |

`K,cHH,eK,CL` 不在指数里；它们只通过 `large_x_eventually` 改变 `x₂`，通过 `CoreAtH` 的窗口字段改变 `x₁`。

## 7. 仍未展开的叶子

本章的重建到“`ch_core` / `ch_top` / `sigA_le` / `charsA` 的接口”为止。以下仍是源码中的独立证明项，不在 `core_gm` 的 74 行内部：

- `Deduction.ch_core`（`ChCore.lean:343`）：显式公式、误差窗口、`CharsA` 到 `GmA` 的主估计；
- `Deduction.ch_top`（`ChTop.lean`）：逐点的 `gapA` 到误差项的界；
- `sigA_le`（`SigALe.lean:38`）：`SigA≤4Λ.o x^{1/2+ε}`；
- `charsA`（`charsA.lean`）：`CharsA` 的构造；
- `large_x_eventually`（`Formalism.LFunctionChainParameters.LErr.large_x_eventually`，`SubThreeMulLogTwoLe.lean:319`）：`log x≤x^ε` 与 `KBig≤x^ε`。

其中 `large_x_eventually` 的具体来源已锁定：`CoreGm.lean` 的传递 import 闭包只包含 `SubThreeMulLogTwoLe`，不包含同名的 `OneLeThresholdMulPowers`。两者证明的是同一个 `LargeXEv`，但最终路径使用的是 `SubThreeMulLogTwoLe` 中的版本。

## 8. 审计状态

- **[C]** `CoreGm.lean:12–74` 的逐行结构、变量绑定、阈值顺序、`CErr` 收缩、`hmain` 参数对应、`h1–h4` 的指数合并。
- **[P]** 由上表直接可检验的算术：`3+3+1=7`，`max(eD+eL,0)=eD+eL` 在 `eD+eL≥0` 下成立。
- **[I]** `ch_core`、`ch_top`、`sigA_le`、`charsA`、`large_x_eventually` 的内部证明；本审计只到它们的签名和调用点。
- **[F]** 未做 kernel replay；未把 `ch_core` 的 300 余行、`ch_top` 的显式公式内部逐行重写。
