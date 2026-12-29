# 第 0 章 前置说明

## 0.1 这份稿子是什么

这不是一篇“已经在本机编译验证的 RH 论文”。它是一个形式化证明项目的**人类可读重建**，目标是把固定 Lean 源码中的证明组织翻译成可逐章阅读的数学文本，并诚实标出：

- 哪些步骤是源码中可直接读出的数学推导；
- 哪些步骤是经典外部定理；
- 哪些步骤是项目输入包或接口；
- 哪些步骤尚未闭合。

源码 `Main.lean` 的 `riemannHypothesis` 在声明层是无参数定理。本稿不把本机 Lean 编译作为交付条件，但也没有完成编译或 kernel replay，因此不能把它写成“已独立编译验证的数学定理”。

本轮还需要纠正上一版的一个方向性错误：上一版说源码最终路径“不经过 `ChainTied/CoreAtH/core_gm`”。这是错的。最终路径经过这些结构；它们不是 `Main.lean` 的外部假设，而是由 `shapeWin` 与 `supplyChi` 在证明体内部构造出来的。第 8、9、13 章按这个区分重写。

## 0.2 来源标签

正文使用四类标签：

- **[P]**：本文给出数学推导，且推导可在正文中检查；
- **[C]**：经典外部结论，正文给出准确版本或引用位置；
- **[I]**：项目形式化中的输入包/接口，数学内容已尽量翻译，但未独立证明；
- **[F]**：尚未完全理解或未闭合的缺口，带稳定编号。

**[F]** 不是“暂时省略”，而是审计结论。任何一个 `[F]` 都会影响对应路线或接口的可信度；它不自动推翻源码最终路径，因为源码可能在证明体内部用构造项填了同一个接口。

## 0.3 源码最终路径的完整脊柱

只写到 `VWin → HostExW → ZeroFreeAll` 会漏掉中间三层。完整的源码路径是：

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
\tag{0.0}
\]

对应源码：

- `VWin` 由 `vwin_of_row` 从 `Row0b` 给出；
- `HostExW` 由 `supplyChi` 从 `VWinAt` 给出；
- `TopG` 由 `shapeWin` / `shape_closed_link_n_of_green` 给出；
- `FamilyClassConnected` 是 `TopG` 的输出，它直接给出 `ChainTied`；
- `CoreAtH` 由 `tiedCore_of_chainTied` 重装；
- `core_gm` 由 `EAtH + CoreAtH` 给出 `ChebyshevInequalityOnWindows`；
- `zeroFreeAll_of_topG` 把窗口不等式接到 `ZeroFreeAll`。

## 0.4 O1/O2 的准确位置

上一版把 O1/O2 写成“Part IV 替代路线的条件”。这个说法也不准确。

正确的说法是：

- **O1 是最终路径上的内部证明义务**：`EAtH` 由 `hostOfField + boundedTw` 在 `supplyOfAdm` 内装配；`CoreAtH` 由 `ChainTied` 经 `tiedCore_of_chainTied` 重装；`ChainTied` 由 `FamilyClassConnected` / `shapeWin` 构造。
- **O2 是最终路径上的窗口供给**：`VWinAt` 由 `vwin_of_row` 从 `Row0b` 给出；`HostExW` 由 `supplyChi` 从 `VWinAt` 给出。
- `JointWin/ThmBc/Counts` 是 `VWinAt` 的第二条供给路线；`linkCore` 是 `ChainTied` 的第二条构造路线。它们可以独立成立，也可以被最终路径绕过；不能把它们的存在反过来说成“最终路径需要它们”。

因此，源码不是

\[
\operatorname{O1}\land\operatorname{O2}\Longrightarrow\operatorname{RH},
\]

而是：

\[
\text{源码内部构造项（O1/O2）}\Longrightarrow\operatorname{RH}.
\]

前者把构造项写成了假设，后者才是 `Main.lean` 的实际形式。

## 0.5 本稿的最终结论形式

源码声明层是无参数形式：

\[
\boxed{\operatorname{RH}}.
\tag{0.1}
\]

这里的“无参数”只指 `Main.lean` 的定理签名没有外部假设。证明体内部仍然有
`VWinAt`、`HostExW`、`ChainTied`、`CoreAtH` 这些结构；它们由源码中的具体
定理项填充。把“无参数”读成“证明体没有中间义务”会误读源码；把“中间义务”
读成“外部假设”会误读 `Main.lean`。

## 0.6 核验状态

- 本稿的数学重建基于固定提交 `7cbf7a0c32fca1badf05931879a37c3f8a2b03b4` 的源码阅读；
- 本稿的目标是源码路径重建，不把本机 Lean 编译作为交付条件；
- **没有完成** Lean/Lake 编译，**没有**做 kernel replay；2026-11-26 的 `lake build Main` 尝试因工作树与依赖未建全而失败，仅作为附注记录；
- **没有**对全部 175,187 个模块做独立编译；
- 没有实际 PDF/Word 排版页数；页数是按 Markdown 字符数的估算。

因此，本稿中“源码已证”只能表示“固定源码中存在该声明和证明体”，不表示“本机重新验证过”。

## 0.7 阅读顺序

建议按以下顺序阅读：

1. 第 1–2 章：五个定理、源码最终路径、O1/O2 的内部位置；
2. 第 3–5 章：解析记号、窗口、Landau 工具；
3. 第 6–9 章：自守—Galois、theta、`VWin`、`HostExW`、`TopG`、`ZeroFreeAll` 的最终路径；
4. 第 10–13 章：`EAtH`、`CoreAtH`、尺寸账、`core_gm`；
5. 第 14–17 章：`PoleData`、`WindowHypU`、Landau 极点排除、`ZeroFree`；
6. 第 18–21 章：Euler 因子、`EveryCharacter`、函数方程反射、最终定理。

第 0–2 章是最后写的，目的是让摘要与正文的实际状态一致；若正文修改，这三章必须同步修改。
