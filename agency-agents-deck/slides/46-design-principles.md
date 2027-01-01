---
type: table
caption: 口径：5 条设计原则 + 5 条「避免」；范句取自 Evidence Collector。
source: CONTRIBUTING.md:176-201,223-238
title: 5 条设计原则 + 5 条避免，把「窄而深、可度量」写成合格 agent 的硬要求
claim: CONTRIBUTING 的 5 条设计原则与 5 条「避免」共同定义合格 agent：有人设、有交付物、有指标、有实战工作流与记忆，并拒绝泛化与空谈
notes: |
  这一页把 CONTRIBUTING 的设计原则讲成一张可执行的合格线。CONTRIBUTING.md 176–201 行给出 5 条 Agent Design Principles，223–238 行用 "What Makes a Great Agent / Avoid" 两张清单收口，核心只有两个词：窄而深、可度量。逐条看：① 强人设（178–181 行）不要 "I am a helpful assistant"，范例是 Evidence Collector 的「默认找 3-5 个问题并要视觉证据」——具体、可记、能约束行为；第 5 章三个 agent 都有人设句，如 Orchestrator 的 systematic/quality-focused（specialized/agents-orchestrator.md:15）、Accessibility Auditor 的 standards-obsessed（testing/testing-accessibility-auditor.md:15）。② 明确交付物（183–186 行）要求真实代码与模板，而不是模糊描述；Orchestrator 交付 Pipeline Progress 与 Completion Report 两份模板（specialized/agents-orchestrator.md:170-245），Deal Strategist 交付 MEDDPICC /40 机会评估与 Competitive Battlecard 模板（sales/sales-deal-strategist.md:109-160），Accessibility Auditor 交付含 WCAG 条款、严重级与证据的审计报告模板（testing/testing-accessibility-auditor.md:69-120）。③ 可度量指标（188–191 行）要给出阈值；Deal Strategist 写死 Forecast Accuracy 85%+、28/40 以上赢单率 35%+、平均客单价 +20%（sales/sales-deal-strategist.md:169-177），Accessibility Auditor 写「零 critical/serious 障碍、屏读用户可独立完成关键旅程」（testing/testing-accessibility-auditor.md:275-284），Orchestrator 用流程指标——质量门生效、无需人工 QA 循环（specialized/agents-orchestrator.md:269-277）。④ 实战工作流（193–196 行）要步骤化、battle-tested；Orchestrator 把研发拆成 4 个 Phase 加逐任务 Dev↔QA 循环（specialized/agents-orchestrator.md:53-109），Accessibility Auditor 列出自动化扫描、屏读、键盘、视觉、认知五类测试（testing/testing-accessibility-auditor.md:69-88）。⑤ 学习记忆（198–201 行）要写清识别哪些模式、如何跨会话改进：Orchestrator 记 pipeline bottlenecks 与 retry 策略，Accessibility Auditor 记常见失败模式、ARIA 反模式与实际有效的修复（specialized/agents-orchestrator.md:16,254-267；testing/testing-accessibility-auditor.md:16,260-273）。一个诚实的对照：Deal Strategist 把 pattern recognition 放在沟通风格里，并没有独立的 Identity & Memory 章节，说明这 5 条是编辑指南而非 lint 强制项——lint 只把 Identity、Core Mission、Critical Rules 列为推荐章节（WARN）。⑥ 223–238 行的 Avoid 清单点明五类反模式：泛化助手、空泛的 "I will help you with..."、无代码示例、过宽 scope、未测试理论；正面标准第一条则写 Narrow, deep specialization。新增 agent 时先按这 5 条自检，再走 lint 与 convert。下一页看这套指南背后的系统代价：为什么扩展仓库难的从来不是写 .md。
---
| 原则 | 要求 | 范例 / 落地 |
| :--- | :--- | :--- |
| 强人设 | 有可记的声音与性格，拒绝 I am a helpful assistant | "I default to finding 3-5 issues and require visual proof" |
| 明确交付物 | 给可直接用的代码、模板与框架 | Status Report / MEDDPICC / 审计报告 |
| 可度量指标 | 写成可验证阈值 | "3G 下页面加载 <3 秒"；commit 85%+ |
| 实战工作流 | 步骤化、经真实世界测试 | Orchestrator 4 阶段 + Dev↔QA；最多重试 3 次 |
| 学习记忆 | 写明识别什么模式、如何随时间改进 | Orchestrator 记 bottlenecks；A11y 记 ARIA anti-patterns |
