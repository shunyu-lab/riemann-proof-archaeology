# 从 Lean 到人类可读证明：Riemann 猜想的源码路径重建

**状态：22 章 + 附录的源码路径重建稿；结论按固定源码的声明与证明体重建；Lean 编译仅作为附注，不是本稿交付条件；O1/O2 是证明体内部的构造义务，不是 `Main.lean` 的外部参数。**

固定源码提交：`7cbf7a0c32fca1badf05931879a37c3f8a2b03b4`。

## 摘要

本稿把固定 Lean 源码中的证明组织翻译成可逐章阅读的数学文本。源码 `Main.lean` 的 `riemannHypothesis` 是无参数定理；完整路径不是四步，而是 `Row0b → VWin → HostExW → TopG → ChainTied → CoreAtH → core_gm → ZeroFreeAll → EveryCharacter → RH`。其中 `VWin` 由 `vwin_of_row` 从 `Row0b` 给出，`HostExW` 由 `supplyChi` 从 `VWinAt` 给出，`TopG` 由 `shapeWin` / `shape_closed_link_n_of_green` 给出，`ChainTied` 由 `topDesWin` 的九项合成，`CoreAtH` 由 `tiedCore_of_chainTied` 重装，`core_gm` 由 `EAtH + CoreAtH` 给出窗口上界。

本稿严格区分四类陈述：本文推导 `[P]`、经典外部结论 `[C]`、项目输入包/接口 `[I]`、未核验项 `[F]`。2026-11-25 的完整上游树核对已定位 `VWinAt`、`HostExW`、`HostConditions` 的定义；源码中没有 `axiom`、`sorry`、`admit`、`opaque` 或 `unsafe`。按源码声明，最终结论是无参数形式。

但“无参数”不等于“证明体没有中间义务”。`EAtH` 由 `hostOfField + boundedTw` 在 `supplyOfAdm` 内装配；`CoreAtH` 由 `ChainTied` 重装；`ChainTied` 由 `shapeWin` 的 `topDesWin` 九项合成。O1/O2 在证明体内部被填充，而不是作为 `Main.lean` 的假设出现。`JointWin/ThmBc/Counts` 与 `linkCore` 是第二条供给/构造路线，不是最终路径的必经节点。最终路径的 `shapeWin` 实参是 `(Cabs,C0,eD,eL)=(2,3,2,0)`，因此 `core_gm` 给出的是 `1/2+9ε`，不是抽象的 `eD+eL`。

本稿不把 Lean/Lake 编译、kernel replay 或 `#print axioms` 作为交付条件；2026-11-26 的构建尝试仅作为附注记录，不构成正文的阻断项。页数为 Markdown 字符数的估算，不是实际 PDF/Word 排版页数。

## 目录

- 第 0 章 前置说明
- 第 1 章 问题与主要结论
- 第 2 章 证明架构总览
- 第 3 章 解析数论约定
- 第 4 章 Mellin、Laplace 与窗口预备
- 第 5 章 极点排除引理的解析预备
- 第 6 章 自守—Galois 输入
- 第 7 章 文献接口与 theta 组装
- 第 8 章 窗口数据接口与最终供给路径
- 第 9 章 从窗口到 ZeroFreeAll
- 第 10 章 窗口账单 I：EAtH 的最终装配
- 第 11 章 窗口账单 II：CoreAtH 与尺寸预算
- 第 12 章 尺寸估计与指数账
- 第 13 章 core_gm 与窗口上界
- 第 14 章 PoleData 七字段构造
- 第 15 章 WindowHypU 换元与窗口供给接口
- 第 16 章 Landau 极点排除
- 第 17 章 回到特征族：lemmaL 与 ZeroFree
- 第 18 章 Euler 因子与全体特征
- 第 19 章 右半平面与 EveryCharacter
- 第 20 章 函数方程与临界带反射
- 第 21 章 最终定理
- 附录 A 参数、常数与指数账
- 附录 B 长技术估计与公共引理
- 附录 C 外部定理引用表
- 附录 D Lean 来源映射
- 附录 E 外部核验与本地状态
- 附录 F 术语和符号表

---

