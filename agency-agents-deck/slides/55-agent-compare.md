---
type: table
title: 三个 agent 共享同一副骨架：SOP → 模板 → 指标
claim: 跨 specialized / sales / testing 三个部门看，三个 agent 共享同一结构：SOP 方法 → 可交付模板 → 可验证指标
caption: 横向对比：同一套「方法论 → 模板 → 指标」结构在研发编排、B2B 赢单与无障碍审计上重复出现
source: "specialized/agents-orchestrator.md；sales/sales-deal-strategist.md；testing/testing-accessibility-auditor.md"
notes: |
  这是第 5 章的收束页，把 49–54 页单独讲过的三个角色放到一张表里横向比较。先给结论：虽然它们分属 specialized、sales、testing 三个部门，面对完全不同的业务问题——研发流水线、B2B 商机、无障碍合规——但三份 agent 文件的骨架惊人地一致，都不是「你问我答」的聊天助手，而是把一套专业方法固化成 SOP、可填写的交付物模板和可检查的量化指标。看第一行业务职能：Orchestrator 管多 agent 研发编排，强制每个任务过 QA 门，自己一行代码不写；Deal Strategist 用 MEDDPICC 给 B2B 商机评分并制定赢单策略；Accessibility Auditor 做无障碍合规审计与真实辅助技术测试。第二行方法论：Orchestrator 把流程切成 Phase 1–4 并强制 Dev↔QA 循环；Deal Strategist 对 MEDDPICC 八要素逐项 1–5 分、总分 /40；Accessibility Auditor 锚定 WCAG 2.2 AA 与 POUR，并明确自动扫描只覆盖约 30%、另外 70% 靠手动 AT 测试。第三行典型场景都是在有前置输入和明确验收的流程节点上工作：全流程交付与 Dev↔QA 循环、商机评审与竞品对标、上线前审计与设计系统审查。第四行核心交付物：每个角色都有固定模板——进度/完成报告、Deal Assessment + Battlecard、审计报告 + 修复优先级——模板本身就是工作方法的载体。第五行关键指标：质量门是否拦住坏功能、commit 关单率 85%+ 与 ≥28/40 商机胜率 35%+、0 严重障碍与真正 WCAG 2.2 AA 合规；指标让「这个 agent 干得好不好」可以被验证，而不是靠感觉。所以选 agent 时值得问三个问题：有没有固定方法论、有没有可交付模板、有没有可验证指标——三者齐备才是「业务角色」，否则只是 prompt 模板。这页也回扣第 46 页「可度量成功指标」与第 24 页 Persona / Operations 结构：业务价值藏在 Operations 的 Deliverables、Workflow Process 与 Success Metrics 三个章节里。源文件对应行号见 49–54 页；本页来源为 specialized/agents-orchestrator.md、sales/sales-deal-strategist.md 与 testing/testing-accessibility-auditor.md。下一页看一次真实的多 agent 协作记录。
---
| 维度 | Orchestrator | Deal Strategist | Accessibility Auditor |
| :--- | :--- | :--- | :--- |
| 业务职能 | 多 agent 研发编排，强制 QA 门 | B2B 商机评估与赢单：MEDDPICC 评分 | 无障碍合规：WCAG 2.2 AA 与 AT 测试 |
| 方法论 / SOP | Phase 1–4：PM→UX→Dev↔QA 循环 | MEDDPICC 每项 1–5 分，满分 /40 | WCAG 2.2 AA（POUR）；自动 30%，手动 70% |
| 典型场景 | 全流程交付、Dev↔QA 循环、多 agent 调度 | 商机评审、竞品对标、赢单计划 | 上线前审计、设计系统审查、法规合规 |
| 核心交付物 | 进度报告 + 完成报告（含 QA 指标） | Deal Assessment + Battlecard | 审计报告 + 修复优先级 + 条款号 |
| 关键指标 | 质量门生效、自主交付、Dev↔QA 闭环 | commit 85%+；胜率 35%+ | 0 严重障碍；AA 合规 |
