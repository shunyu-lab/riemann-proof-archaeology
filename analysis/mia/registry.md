# MIA 候选登记

协议：`PROTOCOL.md`。日期：2026-11-23。

状态只表示研究流程，不表示原创性。本表没有“已确认创新”行。

| 编号 | 名称 | 状态 | 怀疑层级 | 复用 | 原创性 | 数学轴 | 文献轴 | 下一件工作 |
|---|---|---|---|---|---|---|---|---|
| A | 窗口化 Landau 排除引擎 | 结案 | L1、L2、L4 | 未成立 | 经典 Landau 族中的具体重构；G1 只是更宽的参数范围 | 3，不再加码 | 4 | 归档于 `reports/phase7_4_architecture_audit.md` |
| B | PoleData 七字段 | 候选 | L3 | 去掉结构体后是经典解析输入 | 不升为新工具 | 2 | 1 | K2+K6，见 `phase7_4/region_pole_and_window.md` |
| C | WindowHypU | 候选 | L1、L2 | 换元与正部控制，不脱离排除定理 | 未作为新工具 | 2 | 1 | K1+K2，不重复迁移 |
| D | ChainTied / Frame / Host 分工 | 候选 | L3、L4 | 类型分裂是接口；`core_gm` 仍是 K3 候选，声明级扫描未过深度重建门槛 | 系数 7 未检索到相同公式，不记为原创 | 1 | 2 | 见 `statement_scan/phase7_4_final_report.md` |
| F | 全局证明架构 | 候选，未评级 | L4 只覆盖已读串联；整链未裁决 | 已读后半段不能脱离窗口账单使用 | 已读部分不是新路线；窗口供给未判断 | 1 | 2 | Phase 7.6 为 No-Go：已定位链未出现可除性—格尺寸比较的证明，也未出现已点名定理的数值代入；`EAtH` 由 `HostConditions` 装配，`CoreAtH`/`ChainTied` 是条件包。若继续，只补 `VWinAt`/`HostExW` 与 `CoreAtH` 构造子的定点来源；找到具名比较前不重建。见 `phase7_6/phase7_6_final_report.md` |
| E | 指数预算 `13/8+1+3/8` | 候选，低优先级 | L2 | 可能只是常数管理 | 未判断，预期偏低 | 2 | 1 | 搁置，除非迁移时常数结构被用到 |

试验材料：

- A 的标准命题、文献和四组试验：`trials/landau_engine/`
- B–F 的档案：`candidates/`。全局分类：`phase7_4/contribution_map.md`。
- Phase 7.4 声明级分支已结束。Phase 7.5 只审计已读整链：`phase7_5/phase7_5_final_report.md`。F 仍未评级。

搁置且不进入登记表的缺口：`CErr` 与 `KBig` 的定义式。重新打开的条件写在 Phase 6 报告的收尾节。
