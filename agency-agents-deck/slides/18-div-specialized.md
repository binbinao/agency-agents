---
type: table
caption: 口径：specialized/ 目录 28 个 agent；末行为其余 23 个汇总。
source: README.md:258-285；specialized/ 目录（2026-12-21）
title: specialized：28 个 agent 收纳跨域专才与协调者
claim: specialized 是第二大部门（28 个），收纳无法归入职能部门的跨域专才与多 agent 协调者
notes: |
  第十一站 specialized：28 个 agent，规模第二，仅次于 marketing 的 29，来源是 specialized/ 目录下 28 个带 frontmatter 的 .md（README 名册第 258–285 行列全）。先纠正一个误解：specialized 不是「垃圾桶」，里面是两类明确的跨域角色。第一类是多 agent 与流程协调者：Agents Orchestrator 是自主流水线经理，串起 PM → ArchitectUX → Dev↔QA 逐任务循环 → 最终集成四阶段，每任务 QA PASS 才推进，失败带具体 QA 反馈回炉，单任务最多重试 3 次后升级——第 5 章页 49–50 精读它；Workflow Architect 在写代码前把每条路径（happy path、分支、失败恢复、交接契约）画成 workflow tree，产 build-ready 规格；Automation Governance Architect 用 n8n 做治理，先审价值、风险与可维护性，再在 APPROVE / APPROVE AS PILOT / PARTIAL AUTOMATION ONLY / DEFER / REJECT 五个结论里选一个。第二类是垂直领域专才：MCP Builder 做 Model Context Protocol 服务器，强调工具名与描述就是给 agent 看的 UI，参数用 Zod/Pydantic 强类型校验，并用真实 agent 测试；Document Generator 用代码生成 PDF/PPTX/XLSX/DOCX；Compliance Auditor 做 SOC 2、ISO 27001、HIPAA、PCI-DSS 的就绪评估、控制映射与证据收集。其余 22 个覆盖 Salesforce Architect、Model QA、Blockchain Security Auditor、Study Abroad Advisor、Civil Engineer，以及供应链、招聘、身份图、法务合规、多语言市场顾问等。记住页首的 Agents Orchestrator：第 5 章第一个精读对象；一句话——specialized 不是杂项，是「跨域协调者 + 垂直专才」。
---
| Agent | 职责 / 范围 | 指标 / 边界 |
| :--- | :--- | :--- |
| Agents Orchestrator | 自主流水线经理：PM → ArchitectUX → Dev↔QA | QA 通过才推进；单任务最多重试 3 次后升级 |
| Workflow Architect | 写代码前画 workflow tree 与交接契约 | 产 build-ready 规格供实现与 QA 对照 |
| Automation Governance Architect | n8n 治理：先审价值、风险与可维护性 | 五选一结论（APPROVE/PILOT/PARTIAL/DEFER/REJECT） |
| MCP Builder | 设计并测试 Model Context Protocol 服务器 | 工具名零歧义；Zod/Pydantic 强类型；真实 agent 测试 |
| Document Generator | 用代码生成 PDF/PPTX/XLSX/DOCX | 按格式选 reportlab、puppeteer、openpyxl |
| 其余 23 个 | Compliance Auditor；Salesforce、Model QA 等垂直专才 | SOC 2/ISO/HIPAA 审计；供应链、区块链、留学等 |
