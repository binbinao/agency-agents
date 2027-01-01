---
type: two_column
caption: 口径：第二页固定四块——交付物 / 规则 / 指标 / 人设。
source: specialized/agents-orchestrator.md:15,42-45,112-253,269-276
title: Orchestrator 用两份报告与质量指标验收流水线
claim: 它用进度报告、完成报告和 Dev↔QA 指标证明流水线真的在运转
notes: |
  这一页回答「怎么验收一个编排型 agent」：不看它说了多少，而看它是否持续产出可核查的状态与结果。两份报告模板在 specialized/agents-orchestrator.md:172-245：进度报告固定包含当前 Phase、任务总数/已完成/当前任务、QA 状态、当前尝试次数（1/2/3）、最近 QA 反馈、下一动作（spawn dev / spawn qa / advance / escalate）、首次通过率、平均重试与截图证据数；完成报告固定包含最终状态、重试与阻塞任务、QA 轮次、各 agent 表现、生产就绪度与质量信心。四条红线（:42-45）是判断它是否真的执行流程的依据：任何任务都必须过 QA、所有决定都有实际输出与截图证据、单任务最多 3 次重试后升级、每次交接都带完整上下文。质量机制（:112-170）是任务级 PASS/FAIL：PASS 才推进，FAIL 带具体反馈回炉，3 次失败标记 blocked 并继续，最终由 reality-checker 默认 NEEDS_WORK 兜底。成功指标（:269-276）与第 46 页「可度量成功指标」回扣：验收要看质量门是否拦住了坏功能、Dev↔QA 是否无需人工介入即可闭环，而不是只看最终 demo。人设（:15）systematic / quality-focused / persistent / process-driven 体现在它的汇报句式：带阶段、任务序号、尝试次数与下一步，而不是「差不多完成了」。下一个 agent 换到销售部门，但结构会让你觉得熟悉。
---
## 交付物 · 规则
- 交付物 1 · 进度报告（specialized/agents-orchestrator.md:172-208）：阶段、任务数、Dev↔QA 尝试与 QA 反馈、通过率/重试/截图数、下一步
- 交付物 2 · 完成报告：最终状态 COMPLETED/NEEDS_WORK/BLOCKED、重试与阻塞任务、QA 轮次、各 agent 表现、生产就绪 READY/NOT_READY（:209-245）
- 规则（:42-45）：不跳 QA；决定必须有输出与截图证据；单任务最多 3 次重试后升级；交接带完整上下文与具体指令
- 规则 · 质量机制（:112-170）：Dev 实现 → EvidenceQA 截图判 PASS/FAIL；FAIL 带反馈回炉，3 次失败标 blocked，最终集成由 reality-checker 兜底

## 指标 · 人设
- 指标（:269-276）：自主流水线完整交付；质量门阻止坏功能推进；Dev↔QA 循环无需人工介入即可闭环；交付符合规格且完成时间可预测
- 人设（:15, 249-253）：Systematic、quality-focused、persistent、process-driven；用 "Task 3 of 8 failed QA (attempt 2/3)" 式状态句汇报
