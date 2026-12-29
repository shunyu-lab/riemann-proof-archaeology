# Riemann Proof Archaeology

对固定 Lean 形式化源码进行**人类可读重建、依赖审计、文献定位与方法研究**。

本仓库不是一套新提出的独立 RH 证明，也不代表作者原稿、Lean 社区或任何审稿人的背书。当前成果是“可阅读、可追踪、部分关键节点已展开”的研究稿，而不是每个数学叶子均已独立闭包的完整论文。

## 从这里开始

- **交给下一个 AI 直接续作：** [`NEXT_AI_PROMPT.md`](NEXT_AI_PROMPT.md)
- **22 章合订稿：** 运行 `python scripts/assemble_full_draft.py` 生成 `manuscript/riemann_proof_archaeology_full_draft.md`；逐章稿位于 `manuscript/chapters/`
- **目标 A 状态：** [`STATUS.md`](STATUS.md)
- **最终路径第二版审计：** [`analysis/phase8_4/source_final_path_audit.md`](analysis/phase8_4/source_final_path_audit.md)
- **`core_gm` 74 行审计：** [`analysis/phase8_5/core_gm_line_by_line.md`](analysis/phase8_5/core_gm_line_by_line.md)
- **`shapeWin/topDesWin` 九项审计：** [`analysis/phase8_5/shapewin_line_by_line.md`](analysis/phase8_5/shapewin_line_by_line.md)
- **外部形式化核验基线：** [`analysis/verification/external_verification_baseline.md`](analysis/verification/external_verification_baseline.md)
- **固定来源与哈希：** [`research/SOURCES.md`](research/SOURCES.md)

## 当前状态

已完成：

- 22 章、附录 A–F 的 Markdown 合订稿；
- 最终主脊 `Row0b → VWin → HostExW → TopG → ChainTied → CoreAtH → core_gm → ZeroFreeAll → EveryCharacter → RH` 的源码重建；
- `core_gm` 外层 74 行、阈值、常数与指数账审计；
- `shapeWin/topDesWin` 九项合成及 `(Cabs,C0,eD,eL)=(2,3,2,0)` 的实参审计；
- 第 14–17 章的阶段性修复与复核；
- 候选方法工具 T001–T014、符号断层清单和开放问题记录。

尚未完成：

- `topDesWin` 九项各自证明体的全部逐行展开；
- `LinkGLOBAL` 的全部族级内部构造；
- `ch_core/ch_top/sigA_le/charsA` 等窗口估计叶子的全部数学闭包；
- `EAtH/CoreAtH` 全字段来源、端点条件及精确文献题录的闭包；
- 本项目本机的全量 Lean 构建、`#print axioms` 与 kernel replay。

因此，**人类可读重建的阶段性目标已经达成；“每个细节均可独立审读”的完全体尚未达成。**

## 两条不能混淆的边界

1. **外部公开核验 ≠ 本机复核。** 仓库记录了 Lean/Mathlib 社区与 Andrew Sutherland 的公开核验结果；本项目没有把这些外部结果冒充为本机重跑，也没有把本机不完整构建的失败解释为数学反例。
2. **外层展开 ≠ 内部叶子闭包。** `core_gm` 74 行与 `topDesWin` 九项合成已写，不代表 `ch_core/ch_top` 或九项内部证明体已全部展开。

旧文档保留阶段性措辞；若发生冲突，以固定源码、路径行号和后期专项审计为准，并在新审计中记录修正。

## 固定研究对象

- 阅读镜像：<https://github.com/CocoSgt/riemann-hypothesis-lean>
- 固定提交：`7cbf7a0c32fca1badf05931879a37c3f8a2b03b4`
- Lean：`leanprover/lean4:v4.33.1`
- Mathlib：`0df444a360eaa60ab8c11dca51a86af692955474`
- 社区 pristine 线：<https://github.com/leanprover-community/riemann-hypothesis>
- 作者说明：<https://alpo.ge/remark.pdf>
- 公开核验说明：<https://leanprover-community.github.io/blog/posts/riemann-hypothesis/>
- Andrew Sutherland 核验页：<https://math.mit.edu/~drew/grh/>

版本对应、来源差异和证据范围见 `analysis/verification/` 与 `research/SOURCES.md`。

## 仓库结构

```text
manuscript/   22 章合订稿、逐章稿和附录
analysis/     数学重建、依赖审计、开放问题、候选方法工具与阶段记录
scripts/      静态索引、合订稿组装、打包和核查脚本
tests/        轻量离线检查
indexes/      由有限源码子集生成的声明与文件索引
reports/      静态检查报告
research/     来源目录与可得性审计
data/         清单与处理状态；不包含上游 raw 源码副本
```

本发布仓库为文本精选版：逐章稿和合订稿组装脚本已入库，合订稿由脚本生成；完整离线交接包（含 290 个精选文件与本地 `MANIFEST.sha256`）由作者保留。本发布版不包含视频、视频工作文件、缓存、不完整 checkout、完整上游源码树或大型证明导出。上游材料请按固定 URL 与 commit 获取；再分发边界见 [`NOTICE.md`](NOTICE.md)。

## 建议的下一轮工作

不要继续重复顶层包装。优先建立声明级闭包总账，然后深入一个真实数学叶子，例如 `link_gl` 或 `link_brest`；并行保持 `ch_core/ch_top` 的显式公式与误差账支线。完整执行规范、审计卡模板、优先级和第一阶段交付要求均写在 [`NEXT_AI_PROMPT.md`](NEXT_AI_PROMPT.md)。

## 快照日期

研究内容的当前快照主要形成于 2026-11-26；本交接仓库于 2026-12-29 整理。外部网页状态必须按各自记录时间理解，后续更新需要重新取证。
