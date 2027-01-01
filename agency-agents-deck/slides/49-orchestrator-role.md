---
type: two_column
caption: 口径：第一页固定四块——定位 / 适用场景 / 边界 / 触发，加 1 个关键数字。
source: specialized/agents-orchestrator.md:13-170
title: Agents Orchestrator：编排带质量门的研发流水线
claim: Orchestrator 的角色不是写代码，而是编排阶段、交接上下文、强制 QA 通过才推进
notes: |
  这一页换到业务视角，看一个真实 agent 怎么「替人干活」。Agents Orchestrator 替的是项目经理加 QA 这条线：它自己一行代码不写，负责把多个 specialist agent 编排成一条从需求文档到可交付系统的研发流水线。工作分四步：先让 project-manager-senior 把 project-specs 里的需求拆成任务清单，再让 ArchitectUX 搭技术与 UX 底座，然后进入逐任务的 Dev↔QA 循环——每个任务由对应的开发 agent 实现，由 EvidenceQA 拿截图证据判 PASS/FAIL；全部任务通过后才交给 testing-reality-checker 做最终集成验收，它的默认结论是 NEEDS WORK，除非有压倒性证据证明可上线。整条流水线的硬规则是质量门：一个任务没过 QA 就不能开始下一个，失败会带着具体 QA 反馈回到开发 agent 重做，同一个任务最多重试 3 次，超限就标记 blocked 并升级报告，而不是无限循环或悄悄跳过。使用时只要一条 Orchestrator Launch Command，指定 project-specs/[project]-setup.md，它就会自己 spawn 下游 agent 跑完全程。注意边界：它依赖前置的 spec 文件、任务清单与其他 agent 存在，本身不是拿来写单个功能或修一个 bug 的编码 agent；如果你只需要单点编码，直接找 Frontend Developer 或 Backend Architect 更合适。下一页看怎么验收它：不是听它汇报进展，而是看两份报告和四个指标。
---
## 定位 · 适用场景
- 定位：替项目经理加 QA 这条线，把 specialist agent 编排成从需求文档到可交付系统的研发流水线；它自己一行代码不写
- 适用场景：多 agent 全流程交付；把 project-specs 拆成任务清单；逐任务 Dev↔QA 循环与最终集成验收
- 关键数字：同一任务最多重试 3 次，超限标 blocked 并升级报告

## 边界 · 触发
- 边界：依赖前置 spec 文件、任务清单与其他 agent；不用于单点编码或修一个 bug（直接找 Frontend Developer / Backend Architect）
- 触发：给出 Orchestrator Launch Command，指定 project-specs/[project]-setup.md，它自动 spawn 下游 agent 跑完全程
