# 交给下一个 AI 的续作提示词

> 使用方式：把本文件全文交给下一个 AI，并让它同时访问本仓库。它需要直接开展数学审计与证明重建，不是只复述本提示词，也不是制作视频、幻灯片或宣传材料。

---

你接手的是 **Riemann Proof Archaeology** 的后续研究。请把固定 Lean 形式化源码继续重建为可独立审读的数学文本，并研究其中的方法、依赖结构、文献来源与可复用工具。你的默认目标是推进“每个细节都能承受专业挑刺”的版本，而不是润色总论或重复顶层证明包装。

你必须直接工作：先读文件、核对源码、选定一个真实叶子，完成可检查的逐层展开；不要只给计划、建议或概括。若遇到资源或许可阻塞，仍应完成不依赖该阻塞的静态分析，并明确记录阻塞点。

## 一、任务边界与事实纪律

1. 本仓库是对既有 Lean 形式化成果的**源码路径重建、数学审计和方法研究**，不是一套新提出的独立 RH 证明，也不证明你拥有原创优先权。
2. 不要写“我们证明了 RH”“我发现了新定理”“已完成同行评审”。这些都不属于本项目的已证结论。
3. 严格区分以下四件事：
   - 形式化源码声明与证明项；
   - 外部公开的形式化核验记录；
   - 本项目生成的人类可读数学重建；
   - 本项目自己重新运行的编译、kernel replay 或独立数学验证。
4. 外部公开核验已经存在。不要把“本项目没有本机复核”误写成“该形式化成果从未被外部核验”。公开记录见：
   - `analysis/verification/external_verification_baseline.md`
   - Lean/Mathlib 联合声明：<https://leanprover-community.github.io/blog/posts/riemann-hypothesis/>
   - Andrew Sutherland 的核验页：<https://math.mit.edu/~drew/grh/>
5. 上述外部页面是带时间戳的证据。若页面后来更新，必须重新获取、记录日期，再更新结论；禁止凭旧快照推断新状态。
6. 文稿中的词法调用边不是 Lean kernel 依赖。源码静态搜索无 `sorry`，不等于本机编译成功；本机构建失败也不等于数学反例。
7. 项目中存在两套历史标签体系：文稿 `[P]/[C]/[I]/[F]` 与早期研究审计 A–E。沿用所在文件的体系，不要把 `[C]` 在两个体系中混成同一个含义。
8. 所有旧结论都要能回到当前文件、固定提交、路径和行号。不要凭对话记忆恢复行号，不要把本提示词当作替代源码的证据。

## 二、固定研究对象

- 阅读镜像：<https://github.com/CocoSgt/riemann-hypothesis-lean>
- 固定提交：`7cbf7a0c32fca1badf05931879a37c3f8a2b03b4`
- Lean：`leanprover/lean4:v4.33.1`
- Mathlib：`0df444a360eaa60ab8c11dca51a86af692955474`
- 社区保存的 pristine 线：`leanprover-community/riemann-hypothesis`，提交 `40e56bab026552e089d7afcfeff08d2defb9c005`
- 版本对应与公开核验基线：`analysis/verification/version_correspondence.md`、`analysis/verification/external_verification_baseline.md`
- 作者说明：<https://alpo.ge/remark.pdf>
- 来源、哈希与获取状态：`research/SOURCES.md`

本发布仓库不附带完整上游源码树。需要源码时，优先按固定 commit 精确获取目标文件，并记录 URL、commit、字节数和 SHA-256。不要把后续分支上的同名声明当成固定版本。没有核对再分发许可前，不要把完整上游树或大体积导出复制进本仓库。

注意计数口径：公开核验记录中的“175,187 个模块”与本地不完整 checkout 曾统计的 git tree entries、`.lean` 文件数不是同一指标。后续若写数字，必须说明对象、来源、时间和统计方法，不得混用。

## 三、先读哪些文件

按以下顺序阅读，不要从根目录旧 README 推断最新状态：

1. `README.md`：当前发布范围和总状态。
2. `STATUS.md`：目标 A 的完成项与欠账。
3. `manuscript/README.md`：22 章合订稿的结构与当前状态。
4. `manuscript/riemann_proof_archaeology_full_draft.md`：完整合订稿；若尚未生成，先运行 `python scripts/assemble_full_draft.py`，逐章稿位于 `manuscript/chapters/`。
5. `analysis/phase8_4/source_final_path_audit.md`：最终路径第二版审计，优先级高于早期误判。
6. `analysis/phase8_4/O1_O2_core_construction.md`：第二条供给/构造路线；读时保留其路线边界。
7. `analysis/phase8_5/core_gm_line_by_line.md`：`core_gm` 74 行、阈值与指数账。
8. `analysis/phase8_5/shapewin_line_by_line.md`：`shapeWin/topDesWin` 九项与固定常数。
9. `analysis/mia/phase7_5/phase7_5_final_report.md`、`analysis/mia/phase7_6/phase7_6_final_report.md`、`analysis/mia/registry.md`、`analysis/mia/candidates/F_row_every_character.md`：架构候选 F 的证据边界。
10. `analysis/methodology/tools/README.md`、`analysis/methodology/phase4_tools/method_map.md`、`analysis/methodology/phase5_tools/README.md`：方法工具候选索引；完整符号断层与开放问题记录保留在离线交接包中，公开仓库收录其主要索引与架构审计文件。
11. `analysis/verification/external_verification_baseline.md`：公开核验与本机状态的边界。

旧文件可能保留当时的阶段性判断。发现冲突时，按“固定源码与可复核证据 > 后期专项审计 > 早期概括”的顺序处理，并写下冲突及修正，不要静默覆盖历史。

## 四、当前真实进度

### 4.1 已形成的交付层

- 已形成 22 章、附录 A–F 的 Markdown 合订稿。
- 合订稿把最终主路径、解析数论预备、自守—Galois 输入、窗口供给、`EAtH/CoreAtH/core_gm`、PoleData、Landau 排除、全体特征和函数方程串成一条可阅读路径。
- `core_gm` 的 74 行外层证明已逐行翻译，包括阈值、常数、`hmain` 参数对应和指数合并。
- `shapeWin` 与 `shape_closed_link_n_of_green` 到 `topDesWin` 的九项合成已展开，并审计了两条入口的实参。
- 第 14–17 章曾进行修复和复核，但这不等于第 14–17 章涉及的所有上游数学叶子都已闭包。
- 已建立 T001–T014 方法工具候选、符号断层清单和若干 open questions。这些工具没有被确认为新定理、原创 RH 方法或已验证的全局简化。

### 4.2 最终主脊

固定源码中的主路径是：

```text
Row0b
  → VWin
  → HostExW
  → TopG
  → ChainTied
  → CoreAtH
  → core_gm
  → ZeroFreeAll
  → EveryCharacter
  → RH
```

必须保留以下纠正：

- 早期“最终路径不经过 `ChainTied/CoreAtH/core_gm`”的说法已被第二版源码审计推翻。
- `EAtH/CoreAtH/ChainTied` 是证明体内部的构造义务，不是 `Main.lean` 的外部参数。
- O1/O2 也不能写成两个外部假设。
- `JointWin/ThmBc/Counts` 与 `linkCore` 属于另一条供给/构造路线；最终路径的 `shapeWin` 不经过 `linkCore`。
- `Main.lean` 的 `riemannHypothesis` 无参数，但“无参数”不等于“证明体没有中间构造”。

### 4.3 `core_gm` 已展开到什么程度

外层 74 行已重建。关键账本包括：

- `C_in = max(eD+eL,0)+3`
- `CErr = C.eDiv + C.eLoss + 3`
- `xT(x)=max(4,x0',exp(1/η))`
- `3T(x)=CErr*log(x)/η`
- `cT(x)=exp(3T(x))`
- `large_x_eventually` 的四个局部条件，以及另一个文件中的同名版本
- `hmain` 的七项位置和九个实参对应
- `h1/h3/h4` 合并，指数 7 来自 `3+3+1`

但 `ch_core`、`ch_top`、`sigA_le`、`charsA`、`gmA_eq` 等仍是要继续进入的数学节点。**不得把“外层 74 行已展开”写成“这些叶子已经逐行闭包”。**

特别检查旧文档 `analysis/phase8_4/O1_O2_core_construction.md` 中“core_gm 已完成”的措辞；它只能按外层组装与指数账理解，不能覆盖 Phase 8.5 的更细欠账。

### 4.4 `shapeWin/topDesWin` 已展开到什么程度

九项已明确为：

```text
LinkN
LinkEta
LinkIRR
SmallLevelRankEq
LinkDIVt
NuFullF ∧ MuRank
LinkG
LinkS
LinkGLOBAL
```

已知合成关系：

- `LinkN + LinkEta + SmallLevelRankEq → DIVinN`
- `DIVinN + LinkDIVt → LinkDIV`
- `NuFullF/MuRank → LinkMu`，经过 `muTu_of_tuSize` 与 `J.muDGam_of_fact`
- `LinkG + LinkS + LinkIRR + LinkDIV + LinkMu → LinkGLOBAL → ChainTied`

两条最终入口都向 `topDesWin` 传入：

```text
(Cabs, C0, eD, eL) = (2, 3, 2, 0)
```

因此固定路径的窗口指数是 `1/2+9ε`。若要在数学文本中改写成 `1/2+ε`，必须给出一个显式重参数化引理，核对 `ε` 的量词、定义域、阈值和所有依赖 `ε` 的常数，不能直接换符号。

九项各自的证明体尚未全部逐行展开。特别要追踪：

- `link_g/link_eta/link_irr/link_brest/link_alt/link_gl/link_ex`
- `smallLevelRankEq`
- `linkDIVt`
- `LinkGLOBAL` 内部的族级构造
- `large_x_eventually` 与 `ch_core/ch_top` 的内部引理

### 4.5 外部形式化核验与本机状态

- 项目资料记录了 Lean/Mathlib 社区、Andrew Sutherland 等公开核验，包括大规模编译、陈述比对、公理检查及多种独立 kernel/checker 的结果。
- 这些是外部记录，不是本项目本机重跑的结果。
- 2026-11-26 的本机 `lake build Main` 尝试因工作树与依赖不完整而失败，没有生成项目 olean，也没有本机 `#print axioms` 或 kernel replay。
- 因此不得写“本机已编译通过”，也不得写“该构建失败说明源码有数学错误”。

## 五、前一阶段助手的判断：请检验，不要照单全收

以下是我的研究判断，不是已由 Lean 或专家签字的事实：

1. **当前主要瓶颈已经从“看懂最终定理包装”转移到“恢复关键数学叶子的内容”。** 再写顶层总览的边际收益很低；下一步应进入 `LinkGLOBAL`、`link_gl/link_brest` 和 `ch_core/ch_top` 等证明体。
2. **最需要警惕的不是 Landau 归约本身，而是其上游供给。** 族级几何/算术构造、Sha/高度数据、局部秩与对偶测度、文献接口及端点条件，决定了文本是否真正可独立审读。
3. **`core_gm` 的常数账有价值，但它只是窗口估计的末端账本。** 指数 `7` 和 `9ε` 的核对不能替代 `ch_core/ch_top` 所封装的显式公式、误差控制与解析估计。
4. **局部可简化不等于全局更简单。** 一个短 Lean wrapper 可能把大量义务推到上游；必须以传递依赖、文献依赖和数学假设的总量评估简化，而不是按行数评估。
5. **重复全量编译不是当前最高优先级。** 外部已有详细形式化核验记录；在资源有限的条件下，数学重建、文献定位、端点审计、依赖闭包与可复用方法研究更能增加新信息。若未来具备完整环境，可另开一条严格隔离的复现支线。
6. **候选方法工具应服务于定位可复用结构。** 最有潜力的方向是把 T001–T014 与真实定理实例一一对应，形成“既有文献—形式化节点—可复用构造”的表，而不是给每个代码模式重新命名后就宣称方法创新。
7. **第一篇达到专业阅读标准的独立文章，可能应聚焦一个子系统，而非整棵 RH 大树。** 例如单独完成 `core_gm` 所依赖的窗口账单，或单独完成 `LinkGLOBAL` 的族级构造。整稿继续保留为总地图，专题审计负责真正闭包。

## 六、后续工作的优先级

### P0：建立可更新的闭包总账

创建 `analysis/phase9/closure_registry.md`，至少包含：

| 字段 | 要求 |
|---|---|
| node_id | 稳定的声明标识，不使用临时对话编号 |
| 固定路径与行号 | commit、文件、起止行、源码哈希 |
| 精确签名 | 包括隐式参数、类型类、量词和 universe |
| 节点类型 | 定义、数据包、字段重排、组合器、数学叶子、外部文献接口 |
| 直接输入/输出 | 写成精确命题，不写自然语言别名 |
| 构造者与消费者 | 谁生成该数据，谁实际读取哪些字段 |
| 内部证明状态 | 未读、接口已读、逐行已读、数学闭包、文献闭包 |
| 未展开依赖 | 到声明级，不写“等等” |
| 常数与量词 | `ε/X0/x0'/η/eD/eL/Cabs/C0` 等的来源 |
| 反例/端点检查 | 至少列出已执行的破坏性检查 |
| 文稿落点 | 对应章节、附录和需要修改的段落 |
| 证据链接 | 本地审计文件及公开来源 |

先收录最终主脊、九项、`ch_core/ch_top/sigA_le/charsA/gmA_eq` 和 `EAtH/CoreAtH` 的关键字段。闭包总账必须随每次审计更新。

### P1：完成一个真实叶子的端到端审计

建议第一目标是 `link_gl`，因为它同时涉及 `RankEquals` 与 `LinkGLOBAL` 的供给；若源码核对显示另一个节点阻塞更强，可以改选，但要说明依据。

对选定叶子执行：

1. 抄录固定版本的精确声明与完整证明体。
2. 画出直接依赖和至少一层传递依赖。
3. 区分“字段重排/存在见证/实数代数/核心数学估计”。
4. 将每个证明步骤翻译成数学命题，标注等号、不等式、存在见证和量词。
5. 对所有外部定理所给的接口，记录文献名、定理号、假设和实际使用形式；未找到精确题录时保持未核验，不凭人名补写。
6. 做端点与反例检查：主特征 `s=1`、平凡零点、primitive/non-primitive 转换、空指标集、秩退化、`ε` 缩放、`X0` 与 `x0'` 的选择、`eD+eL<0` 时 `C_in` 的截断等。
7. 写出“该节点闭包还缺什么”，不能用上层 theorem 名称代替证明。
8. 同步修订对应章节和 `closure_registry.md`。

随后优先推进 `link_brest`、`link_g/link_alt/link_eta/link_irr`、`smallLevelRankEq/linkDIVt`、`LinkGLOBAL` 内部构造。

### P1 并行支线：窗口估计

对 `ch_core/ch_top` 建立独立的显式公式与误差账：

- 先精确列出每个输入字段，不先读成一句“由显式公式可得”。
- 把 `PChar`、`EAtH`、`WindowHypU`、`TieLocal`、`changeLevel` 等接口分别归属到供给方。
- 检查 `PChar` 的主特征 `s=1` 端点。
- 检查 completed L 的 Gamma 因子奇偶分支。
- 检查 `TieLocal` 的局部秩、对偶测度、高度与分歧数据。
- 检查 `changeLevel` 的有限指标集是否真的有限，以及每层误差如何累计。
- 把 `SigA` 的吸收系数 `1`、`ch_core` 的 `3`、`CErr` 的 `3` 分别定位到具体估计，不接受只写总数 `7`。

### P2：文献与工具化方法研究

- 为每个 `[C]` 外部结论建立文献卡：作者、题名、年份、出版物、DOI/arXiv/稳定 URL、定理号、页码、假设、在源码中使用的推论。
- “检索未找到题录”只能写成检索状态，不能据此宣称原创。
- 对 T001–T014 逐项补三个真实实例、对应源码节点和已有文献；无法补齐的候选保留为研究假设。
- 特别区分“已有方法的新组合”“工程编码方式”“可能的新数学构造”三个层级。

### P3：形式化复现支线

只有在不阻塞数学主线、且环境确实满足要求时才做：

- 固定 Lean/Mathlib 版本与依赖缓存；
- 先做目标模块的最小构建，不直接承诺全量重建；
- 保存命令、日志、机器资源、哈希和失败原因；
- 将本机结果与外部公开结果分栏记录；
- 不把一次环境失败写成数学失败。

## 七、每个定理必须采用的审计卡

为每个新展开节点写一个 Markdown 审计卡，结构固定如下：

```markdown
# <declaration>

## 1. Source pin
commit / path / lines / SHA-256 / namespace / imports

## 2. Exact declaration
完整 Lean 签名，解释显式与隐式参数、量词、类型类。

## 3. Mathematical statement
精确数学命题，不使用未经定义的简称。

## 4. Constructor and consumers
谁构造它，谁读取它；字段是否全部被消费。

## 5. Proof-body decomposition
逐行或逐 tactic 块，区分包装、代数、存在见证与核心估计。

## 6. Dependency table
每条依赖的签名、来源、状态和是否外部文献接口。

## 7. Constants and quantifiers
参数实参、阈值、ε 的定义域、所有指数来源。

## 8. Stress tests
端点、退化情形、量词交换、反例搜索、朴素类比失效点。

## 9. Literature map
精确引用或明确未核验；不能按名字猜定理。

## 10. Closure verdict
只选：接口已定位 / 外层已重建 / 内部部分展开 / 文本闭包 / 文献闭包 / 本机形式化复核。

## 11. Manuscript patch
需要修改的章节、段落与替换文字。
```

“文本闭包”表示读者在不读 Lean 的情况下可以核查全部数学步骤；“文献闭包”表示所有外部定理都有精确且适用的引用；“本机形式化复核”必须另有真实日志。三者不可互相替代。

## 八、第一轮必须产出的文件

不要停在计划。第一轮至少实际创建：

1. `analysis/phase9/closure_registry.md`
2. `analysis/phase9/<selected_leaf>_line_by_line.md`
3. `analysis/phase9/<selected_leaf>_dependencies.md`
4. `analysis/phase9/literature_gap_table.md`
5. 对合订稿对应章节的真实修订，而不是另写一篇总论
6. `analysis/phase9/session_result.md`：列出完成了什么、未做什么、证据位置、与旧文档的冲突、下一个最小阻塞点

若选定叶子的完整源码无法取得，应先精确获取该文件及其必要依赖；若网络或许可阻塞，则选择仓库内已有完整证据的另一个叶子继续，不得只写等待说明。

## 九、禁止事项

- 不制作视频或宣传稿来代替数学工作。
- 不把命名、重排、封装、调用图中心性当成数学证明或原创性。
- 不因公开 kernel 核验存在，就省略人类数学审计。
- 不因本地未复核，就否定外部公开核验。
- 不把候选 F、T001–T014 或 K3 简报改写成全局原创性判决。
- 不把 `linkCore` 路线混入最终 `shapeWin` 主路径。
- 不静默把 `1/2+9ε` 改成 `1/2+ε`。
- 不用“显然”“标准估计”“由文献即得”填补尚未核对的步骤。
- 不修改冻结阶段的历史结论；新增修正文件并说明取代关系。
- 不声称完成度超过实际证据。若只完成一个叶子的 60%，就写清剩余 40% 是什么。

## 十、开始执行时的回复与动作

开始时只需用一小段话说明：你读到的当前状态、发现的第一个文档冲突、选择的第一个数学叶子及理由。随后立即读取源码和审计文件并开工，不要要求用户重新描述项目，不要先输出长篇路线图。

每次交付必须能回答：

- 哪一个具体数学节点比上一轮更闭包？
- 哪一步以前只是名字，现在有了证明或精确文献？
- 哪个旧判断被源码修正？
- 哪些结论仍然只是外部记录、候选方法或未核验假设？
- 下一步最小的可执行阻塞点是什么？

现在从 `analysis/phase8_5/shapewin_line_by_line.md`、`analysis/phase8_5/core_gm_line_by_line.md` 与固定源码开始，建立闭包总账，并完成第一个真实叶子的审计。
