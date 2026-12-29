# 第 19 章 右半平面与 EveryCharacter

## 19.1 两个不同的命题

第 18 章已经证明：原特征的零自由加上有限 Euler 乘积，可推出所有非原特征的零自由。现在要把“原特征”与“非原特征”合并成一条全局命题。涉及两个不同层次的陈述。

**原特征层（`ZeroFreeAll`）**：
\[
\operatorname{ZeroFreeAll}
:=\forall \psi\in\mathrm{PChar},\quad
\forall s\in\mathbb C,\quad
\frac12<\operatorname{Re}s
\Longrightarrow L(\psi,s)\ne0.
\tag{19.1}
\]

**全体特征层（`EveryCharacter`）**：
\[
\operatorname{EveryCharacter}
:=\forall N\in\mathbb N,\ N>0,\quad
\forall \chi\ \text{模 }N,\quad
\forall s\in\mathbb C,\quad
\frac12<\operatorname{Re}s
\ \land\ (\chi\ne\mathbf1\lor s\ne1)
\Longrightarrow L(\chi,s)\ne0.
\tag{19.2}
\]

两者的差别不只是量词范围。`ZeroFreeAll` 不写主特征在 \(s=1\) 的例外；`EveryCharacter` 把它写进前提。这个差别来自 \(L(\mathbf1,s)\) 在 \(s=1\) 的极点，不是可以合并掉的技术细节。

**[I]** 在源码中，`ZeroFreeAll` 定义为 `ZeroFreeOn (fun _ => True)`，而 `PChar.ZeroFreeAbove` 是 `∀ s, θ < s.re → LFunction ψ.χ s ≠ 0`。因此 (19.1) 是源码定义的直译。`EveryCharacter` 的定义见 `CharacterBoxes/EveryCharacter.lean:13-14`。

## 19.2 原特征命题的组装位置

第 9 章的条件链给出：
\[
\text{Green}+\text{VWin}+\text{非空假设包}
\Longrightarrow \operatorname{ZeroFreeAll}.
\tag{19.3}
\]

这里 `Green` 是全局 Green 型输入，`VWin` 是每个原特征的窗口供给，非空假设包来自 theta/局部匹配/体积接口。**[I]** 第 9 章只重建了接口和组装顺序，没有把 `VWinAt/HostExW` 的完整定义与文献证明写成无条件定理。因此 (19.3) 在当前稿中是条件性组装，不是已证结论。

第 19 章不重新证明 (19.3)。它只把 (19.3) 的输出接到第 18 章的 Euler 因子传输。

## 19.3 从 `ZeroFreeAll` 到 `EveryCharacter`

**定理 19.1（全体特征包装）** 若 `ZeroFreeAll` 成立，则 `EveryCharacter` 成立。**[P]**

**证明.** 任取 \(N,\chi,s\)，满足 (19.2) 的前提。令 \(\chi^*\) 为 \(\chi\) 的原特征。由第 18 章定理 18.3，
\[
L(\chi,s)=L(\chi^*,s)\prod_{p\in\mathcal P(\chi)}
\left(1-\chi^*(p)p^{-s}\right).
\]
由 `ZeroFreeAll` 和 \(\operatorname{Re}s>1/2\)，\(L(\chi^*,s)\ne0\)。由引理 18.2，有限乘积非零。故 \(L(\chi,s)\ne0\)。证毕。

这个证明没有使用 (19.2) 中的 \((\chi\ne1\lor s\ne1)\)，因为原特征层的 `ZeroFreeAll` 已经排除了相应的主特征点。若 `ZeroFreeAll` 的定义与 `PChar` 的主特征约定不一致，则必须在第 18 章末尾的接口核对中处理；不能在这里用“显然”跳过。

## 19.4 与 `rh_of_every` 的接口

`EveryCharacter` 的直接下游是 zeta 的右半平面非零。取 \(N=1\)、\(\chi=\mathbf1\)，得到
\[
\forall s,\quad \frac12<\operatorname{Re}s\ \land\ s\ne1
\Longrightarrow \zeta(s)\ne0.
\tag{19.4}
\]
这里 \(\zeta\) 与 \(L(\mathbf1,\cdot)\) 的关系按 Mathlib 的形式化约定处理；在 \(s=1\) 的极点由 \(s\ne1\) 排除。**[P]** 这一步只是特例化，不引入新的解析估计。

式 (19.4) 正是第 20 章 `rh_of_right` 的右半平面前提。于是链为
\[
\boxed{
\operatorname{ZeroFreeAll}
\Longrightarrow \operatorname{EveryCharacter}
\Longrightarrow \zeta\text{ 在 }\operatorname{Re}s>\frac12,\ s\ne1\text{ 非零}
\Longrightarrow RH.
}
\tag{19.5}
\]

## 19.5 `plugWin` 与 `plugAll` 的分工

源码把组装拆成两层：

- `plugWin`：从 `Green`、`VWin` 和非空假设包得到 `ZeroFreeAll`；
- `plugAll`：从 `ZeroFreeAll` 调用 `imprimitive` 得到 `EveryCharacter`。

**[P]** 第二层是第 18 章的 Euler 因子论证；**[I]** 第一层是第 9 章的条件接口。把两层写成一个定理会掩盖真实的证明边界：
\[
\text{Green}+\text{VWin}+\text{Hyps}
\Longrightarrow \text{ZeroFreeAll}
\Longrightarrow \text{EveryCharacter}.
\tag{19.6}
\]
当前稿只能把 (19.6) 作为条件链，不能把左侧三项省略成“已证”。

## 19.6 右半平面命题的准确范围

`EveryCharacter` 覆盖整个开右半平面 \(\operatorname{Re}s>1/2\)，不只是临界带 \(1/2<\operatorname{Re}s<1\)。这一点在第 20 章的函数方程反射中很重要：反射点 \(1-s\) 在左半平面时，\(1-s\) 落在右半平面，必须落在 (19.4) 的适用范围，而不是只在临界带内。

同时，`EveryCharacter` 不包含 \(s=1\) 的主特征极点；第 20 章的 zeta 反射也只处理 \(\zeta\) 的非平凡零点。把这两个例外分开，是最终定理能正确陈述的前提。

## 19.7 本章的状态

- **[P]** 定理 19.1 的包装、`EveryCharacter` 到 zeta 右半平面的特例化。
- **[I]** `ZeroFreeAll` 的来源；`plugWin` 所需的 `Green`、`VWin`、`Hyps` 仍按第 9 章的条件接口处理。
- **[C]** `ZeroFreeAll` 与 `EveryCharacter` 的定义按固定源码；经典原特征分解按第 18 章。
- **[F]** `PChar` 主特征约定、`ZeroFreeAll` 在 \(s=1\) 的实际处理、`changeLevel` 的精确有限指标集，仍需逐声明核对；本章不把它们宣布为已关闭。
