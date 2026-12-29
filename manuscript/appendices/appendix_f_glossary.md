# 附录 F 术语和符号表

| 符号/术语 | 含义 |
|---|---|
| `RH` | Riemann Hypothesis，zeta 非平凡零点实部 \(1/2\) |
| `GRH` | 广义 RH，Dirichlet L 函数临界带零点实部 \(1/2\) |
| `PChar` | 原特征的形式化类型 |
| `L(\chi,s)` | Dirichlet L 函数 |
| `LFunction` | 项目/Mathlib 中的 Dirichlet L 函数接口 |
| `ZeroFree F θ` | 特征族 \(F\) 在 \(\operatorname{Re}s>\theta\) 无零点 |
| `ZeroFreeAll` | 所有原特征在 \(\operatorname{Re}s>1/2\) 无零点 |
| `EveryCharacter` | 所有 Dirichlet 特征在右半平面非零（主特征 \(s=1\) 除外） |
| `Gm(F,x)` | 特征族加权 Chebyshev 型函数 |
| `gm F(u)` | \(Gm(F,e^u)\) |
| `PoleData` | Laplace 变换的极点数据七字段 |
| `WindowHyp` | 幂窗口条件 |
| `WindowHypU` | 对数窗口条件 |
| `EAtH` | 显式公式误差接口 |
| `CoreAtH` | 尺寸/误差/预算数据包 |
| `ChainTied` | 族级窗口账单四张对齐表 |
| `VWinAt` | 单特征窗口供给接口 |
| `HostExW` | host 侧窗口供给接口 |
| `TopG` | 窗口类与 `HostExW` 的中间接口 |
| `O1` | 窗口账单来源缺口 |
| `O2` | `VWinAt/HostExW` 与 theta 文献接口缺口 |
| `[P]` | 本文推导 |
| `[C]` | 经典外部结论 |
| `[I]` | 项目输入包/接口 |
| `[F]` | 未闭合缺口 |

## F.1 记号约定

- \(\operatorname{Re}s\) 表示 \(s\) 的实部；
- \(\theta\) 是零点排除的目标实部界，\(0<\theta<1\)；
- \(\delta>0\) 是窗口宽度参数；
- \(\varepsilon>0\) 是小参数；
- \(eD,eL\) 是除法/损失误差指数；
- \(\Lambda.o\) 是 `Level` 的指数；
- \(c\) 是极点留数；
- \(S\) 是零点阶加权和。

## F.2 常见混淆

1. `ZeroFreeAll` 与 `EveryCharacter` 不是同一个命题：前者是原特征层，后者包含非原特征和主特征例外。
2. `core_gm` 是窗口上界，不是零点定理。
3. `PoleData` 是 Laplace 变换的极点数据，不是零点表。
4. `tiedCore_of_chainTied` 是字段重排，不是新不等式。
5. `Nonempty HypsAlt` 不是 `ZeroFreeAll`。
6. O1/O2 不是“技术细节”，而是最终定理的条件。
