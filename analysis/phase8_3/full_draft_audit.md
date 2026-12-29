# 全稿编排与一致性审计

日期：2026-11-25  
对象：`manuscript/riemann_proof_archaeology_full_draft.md`  
状态：**结构完整的 22 章源码路径重建稿；不是本机编译验证的 RH 证明，未做 kernel replay。**

## 1. 范围与产出

本次补齐并编排了：

- 第 0–13 章；
- 第 18–21 章；
- 附录 A–F；
- 22 章合订稿。

第 14–17 章沿用已修复并复核的 Part V 正文。合订稿按数学依赖排序，不按 Lean 目录排序。

## 2. 完整性检查

| 项目 | 结果 |
|---|---|
| 章标题数量 | 22（第 0–21 章） |
| 部分标题 | 7 |
| 附录 | 6（A–F） |
| 缺失章节 | 无 |
| TODO/TBD 占位符 | 0 |
| 明显错别字残留 | 已修正“美国第 7–8 章” |
| LaTeX 定界符 | 已修正第 15 章一处 `\)` |

合订稿字符数约 147,122；按 500–550 字符/页估算约 267–294 页。该数字不是实际 PDF/Word 排版页数。

## 3. 逻辑链检查

已写出的主线：

\[
\text{解析预备}
\to \text{自守/Galois/theta 输入}
\to \text{窗口账单}
\to core\_gm
\to \text{Landau 极点排除}
\to ZeroFree
\to ZeroFreeAll
\to EveryCharacter
\to \text{函数方程反射}
\to RH.
\]

局部链的准确状态：

- 第 4–5 章：窗口、Laplace、Landau 工具，已写成可引用引理；
- 第 10–13 章：`EAtH + CoreAtH ⇒ core_gm`，最终路径的账单层；构造项在 `shape_of`/`supplyChi` 内；
- 第 14–17 章：`PoleData + WindowHypU ⇒ ZeroFree`，条件形式，已修复并复核；
- 第 18–19 章：`ZeroFreeAll ⇒ EveryCharacter`，Euler 因子部分完整；
- 第 20–21 章：`EveryCharacter ⇒ RH`，函数方程反射和标题包装完整。

## 4. 本次审计发现并修正的问题

### 4.1 `zeroFreeOn_of_tiedWin_cyc` 不再是黑箱

初稿把该声明写成“证明体未定位”。本次复核在
`Formalism/SharpRestriction/RamificationFrobenius/TotientGaloisClasses/TopWin.lean:68-93`
定位到完整证明体，并据此重写第 9 章：

- `level_of_tiedWin`：由 `ChebyshevInequalityOnWindows`、`FormBAt` 和固定尺度窗口条件推出 `ZeroFreeLevel`；
- `zeroFreeOn_of_tiedWin`：逐特征取 level，归约到 `level_of_tiedWin`；
- `zeroFreeOn_of_tiedWin_cyc`：用 `Level.cyc ψ` 实例化。

这修正了“核心解析引擎未展开”的旧说法。该引擎的数学证明现在可读；它的输入 `ChainTied/CoreAtH` 由 `TopG`/`shape_of` 与 `tiedCore_of_chainTied` 构造，不是外部条件包。

### 4.2 第 15 章定界符

修正了一处 `x^{1/2+\varepsilon}\)` 的多余 `\)`，避免 Markdown/LaTeX 渲染断裂。

### 4.3 第 6 章笔误

修正“美国第 7–8 章”为“第 7–8 章”。

## 5. 仍然存在的实质问题

### 5.1 O1：最终路径上的账单层

第 10–13 章证明：

\[
EAtH+CoreAtH\Longrightarrow
\Lambda.Gm(x)\le x^{1/2+(eD+eL+7)\varepsilon}.
\]

`EAtH` 由 `supplyOfAdm` 的 `hostOfField + boundedTw` 装配；`CoreAtH` 由
`ChainTied` 经 `tiedCore_of_chainTied` 重装；`ChainTied` 由
`FamilyClassConnected` / `shape_of` 构造。因此 `EAtH/CoreAtH/core_gm`
**在最终路径上**，但它们是路径内部的构造项，不是 `Main.lean` 的外部假设。
上一版把它写成“Part IV 替代路线，源码不经过 `CoreAtH/core_gm`”，这是错误的：
`zeroFreeAll_of_topG` 的 `Tied` 就是 `ChainTied`，`level_gm_le_on_family_scales`
又调用 `core_gm`。

### 5.2 O2：`VWinAt/HostExW` 与 theta 文献接口

2026-11-25 后续核对纠正：`VWinAt`、`HostExW`、`HostConditions` 的完整定义已在完整上游树定位（`ExistsPageN.lean:44`、`ThinScalesIffHostBound.lean:120`、`Analytic.lean:163`）。O2 不是定义缺口；更重要的是，源码最终路径不需要用 `JointWin(401)`/`ThmBcFree`/`ThmBab(K,401)`/Counts 来替代 `vwin_of_row`：`Main.lean` 的 `everyCharacter` 由 `vwin_of_row` 从 `Row0b` 给出 `VWin`，再由 `supplyChi` 给出 `HostExW`。`hostOfField` 与 `admissibleClassesTwistedChar` 都是无参数定理。`VWinAt` 使用 CM 域上的 Sha 长度界，不是 theta 积分；theta/Howe–Siegel–Weil 属于第 7 章的 `EveryCharacter` 文献接口。详见 `analysis/phase8_4/source_final_path_audit.md`。

### 5.3 `PChar` 主特征端点

第 18–19 章保留 `EveryCharacter` 的 \((\chi\ne1\lor s\ne1)\) 例外，并指出 `ZeroFreeAll` 的主特征处理需按 `PChar` 定义核对。该端点尚未逐字段关闭；这是接口审计项，不是文字问题。

### 5.4 常数与深层字段

- `KBig`/`CErr` 的完整定义式未逐行展开；
- `TieLocal` 的局部秩/对偶测度/高度/分歧只有字段级说明；
- completed L 函数的 Gamma 因子奇偶分支未逐行展开；
- `changeLevel` 的有限指标集未逐项核对。

### 5.5 验证状态

本稿没有：

- 本机 Lean/Lake 编译；
- kernel replay；
- `#print axioms`；
- 实际 PDF/Word 排版。

因此“源码已证”只表示固定源码中存在声明与证明体，不表示本机重新验证。

## 6. 结论

**编排层面：完成。** 22 章、6 个附录、统一目录和交叉引用已形成；第 0–13、18–21 章不再是空白。

**源码层面：最终路径无参数。** `Main.lean` 的 `riemannHypothesis` 无参数；`everyCharacter` 由 `everyCharacter_of_row` 与 `galoisLocalGlobalStrong_recParameter` 给出；`VWin` 由 `vwin_of_row` 从 `Row0b` 给出；`HostExW` 由 `supplyChi` 给出；`TopG` 由 `shape_of` 给出；`ChainTied` 由 `FamilyClassConnected` 给出；`core_gm` 由 `EAtH + CoreAtH` 给出。源码中没有 `axiom`/`sorry`/`admit`/`opaque`/`unsafe`。详见 `analysis/phase8_4/source_final_path_audit.md`。

**本稿层面：主脊已重写到接口层。** 第 10–13 章不再是“替代路线”，而是最终路径上的账单层；`EAtH` 由 `hostOfField + boundedTw` 装配，`CoreAtH` 由 `ChainTied` 重装，`ChainTied` 由 `shape_of` 构造。仍未逐字段重写的是 `shapeWin` 的族级构造和 `core_gm` 的内部估计。

**最终可交付表述：**

\[
\boxed{
\text{22 章重建稿已成文；源码最终路径在声明层无参数；O1/O2 是证明体内部构造义务。}
}
\]

不能把本稿标成“已独立编译验证的完整 RH 证明”；也不能把“无参数”写成“没有中间义务”。若要升级，必须逐字段重写 `shapeWin`/`core_gm` 的内部构造，并尽可能做本机 kernel 复核。
