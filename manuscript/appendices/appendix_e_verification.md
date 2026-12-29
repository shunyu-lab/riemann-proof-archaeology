# 附录 E 外部核验与本地状态

## E.1 已记录的基线

项目早期记录的外部基线为：

- 175,187 个模块编译；
- 五个标题定理依赖 `propext`、`Classical.choice`、`Quot.sound`；
- 公开归档 commit 为 `40e56bab`。

**[C]** 这是外部核验记录，不是本稿重新运行的结果。

## E.2 本稿实际做了什么

- 阅读固定源码的声明和证明体；
- 把证明组织翻译成数学正文；
- 对第 14–16 章做了实际修复（R-01 至 R-09）；
- 对第 17 章做了写作与复核；
- 对第 0–13、18–21 章做了编排与条件标注；
- 把 `vwin_of_row → supplyChi → TopG → ChainTied → CoreAtH → core_gm` 的主脊重写到接口层。

## E.3 本稿没有做什么

- 没有完成 Lean/Lake 编译；2026-11-26 的 `lake build Main` 尝试因工作树/依赖未建全而失败，错误为 `some modules have bad imports`；
- 没有 kernel replay；
- 没有 `#print axioms`；
- 没有对全部 175,187 个模块重新核验；
- 没有实际 PDF/Word 排版；
- 没有逐行重写 `topDesWin` 九项各自的证明体（`link_g/link_eta/link_irr/link_brest/link_alt/link_gl/link_ex`），也没有逐字段重写 `EAtH/CoreAtH` 的全部内部构造；
- 已逐行重写 `core_gm` 的 74 行与 `shapeWin` 的九项合成，并锁定最终路径常数 `(Cabs,C0,eD,eL)=(2,3,2,0)`。

## E.4 结论

当前可以确认的是：

\[
\text{源码中存在相应声明与证明体}
\tag{E.1}
\]
以及
\[
\text{源码路径上的主脊可读、可检查；O1/O2 是内部构造义务。}
\tag{E.2}
\]

不能确认的是：

\[
\text{本机 kernel 已接受全部声明}
\tag{E.3}
\]
和
\[
\text{本稿已逐字段核验 }ChainTied/CoreAtH/core_gm\text{ 的全部内部估计。}
\tag{E.4}
\]

## E.5 外部核验与数学重建的分界

外部核验回答“Lean 是否接受某个证明”；数学重建回答“这个证明在人类可读语言中说了什么”。二者不能互相替代：

- 一个 Lean 证明可能依赖未展开的定义或公理；
- 一个自然语言重建可能看起来正确，但没有经过 kernel；
- 本稿同时保留这两条轴，不把任何一条写成另一条。
