# 附录 C 外部定理引用表

| 编号 | 定理 | 用途 | 正文位置 | 核验状态 |
|---|---|---|---|---|
| EXT-01 | zeta 函数方程 | 第 20 章反射 | 第 20.2 节 | Mathlib 固定声明；未本机编译 |
| EXT-02 | Dirichlet L 函数 completed 函数方程 | 第 20.5 节 | 第 20.5 节 | 源码声明；常数因子未逐行核对 |
| EXT-03 | Gamma 在正实部非零 | 第 20.4 节 | 第 20.4.2 节 | Mathlib 声明 |
| EXT-04 | 复余弦零点分类 | 第 20.4 节 | 第 20.4.3 节 | 经典 + Lean 调用 |
| EXT-05 | Euler 积 / change-of-level | 第 18 章 | 第 18.2–18.4 节 | 经典公式；有限指标集待核对 |
| EXT-06 | Landau 极点方法 | 第 16 章 | 第 16 章 | 本项目窗口化重建，非直接引用 |
| EXT-07 | Howe 对偶 / Siegel–Weil | 第 7 章 | 第 7.3–7.5 节 | **未核实**作者/版本/定理号；属 `EveryCharacter` 文献接口，不是 `VWinAt/HostExW` 的定义来源 |
| EXT-08 | 自守—Galois 对应 / 局部 Langlands | 第 6 章 | 第 6.1–6.2 节 | 接口级；深层未展开 |

## C.1 引用规则

1. 只有能给出准确陈述、假设和来源的条目，才写成 `[C]`；
2. 只有字段名、没有定理陈述的，写成 `[I]`；
3. 无法确认作者/版本/定理号的，写成 `[F]`，不得写成“标准定理”；
4. 项目源码中的声明存在，不等于本稿已经独立验证其证明。

## C.2 仍需补的引用

- `OpenLiteratureStatements` 的 `published_results_eigen`/`first` 对应的具体论文；
- `VWinAt` 的 `JointWin(401)`/`ThmBcFree` 与 `ThmBab(K,401)` 的定理来源；
- `HostExW` 的 `HostGood`/`hostOfField` 所需的 `shortNorm`/`smallOne` 定理来源；
- `zeroFreeOn_of_tiedWin_cyc` 的输入包来源（证明体已定位，输入未核实）；
- completed L 函数的 gamma 因子奇偶分支；
- `TieLocal` 的局部秩/对偶测度/高度的标准文献对应。
