---
type: two_column
caption: 口径：13 个部门 162 个 agent 的章节标题关键词实测；文件数与出现次数分开记。
source: CONTRIBUTING.md:153-174；scripts/convert.sh:265-311；scripts/lint-agents.sh:28,63-71
title: "Persona / Operations：章节标题既是写作规范，也是转换器解析接口"
claim: "Persona/Operations 两分组既驱动 convert.sh 按标题拆分 SOUL.md/AGENTS.md，也是贡献模板的语义骨架，章节出现率反映规范执行度"
notes: |
  这一页把上一页的字段落到正文章节上。先说结论：Persona / Operations 不是视觉排版，而是有功能含义的语义分组。CONTRIBUTING.md:153-174 的 Agent Structure 明确写着，agent 正文按两组组织并映射到 OpenClaw 的 workspace 格式：Persona（谁）包含 Identity & Memory、Communication Style、Critical Rules；Operations（做什么）包含 Core Mission、Technical Deliverables、Workflow Process、Success Metrics、Advanced Capabilities；上方模板（136 行）还列出 Learning & Memory 章节，因此本页右栏按 6 类标题统计。文档还特别说明不需要特殊格式，只要把 persona 相关章节和 operational 章节分开，convert.sh 会用这些 section header 把 agent 拆成不同工具的格式。实现上，scripts/convert.sh:265-311 的 convert_openclaw 逐个扫描 ## 标题：标题含 identity、communication、style、critical rule 或 rules you must follow 的段落进 SOUL.md（人设、语气、边界），其余全部进 AGENTS.md（任务、交付物、流程、指标），未匹配的默认归 AGENTS.md。也就是说，标题词汇直接决定转换结果，不只是写给人看的。再看出现率：对 13 个部门 162 个 agent 文件的全部标题行做关键词实测（含 emoji 前缀、大小写与重音变体，并把 Critical Rules You Must Follow 计入 Critical Rules），左栏 Persona 是 Identity & Memory 精确 141 次 / 141 文件（另有 3 个文件用 Your Identity & Mindset 或 Your Identity，identity 类标题共覆盖 144 文件）、Communication Style 140 次 / 140 文件、Critical Rules 137 次 / 137 文件；右栏 Operations 是 Core Mission 140 次 / 140 文件、Technical Deliverables 104 次 / 104 文件、Workflow Process 117 次 / 117 文件、Success Metrics 150 次 / 146 文件、Advanced Capabilities 105 次 / 105 文件、Learning & Memory 精确 83 次 / 83 文件（广义 learning 标题 97 次 / 91 文件，含 Learning & Accumulation、Learning from Experience 等）。Success Metrics 出现最多（150 次），说明多数作者照着模板写；但缺口同样真实，比如 Identity 类标题只覆盖 144 个文件。这个缺口正是质量门槛的来源：scripts/lint-agents.sh:28 只把 Identity、Core Mission、Critical Rules 列为 recommended sections，缺失时只发 WARN 不报 ERROR（63-71 行）；实测扫描 149 个文件（脚本未含 academic 与 sales）得到 0 error、55 warning，拆开正好是 16 条缺 Identity、18 条缺 Core Mission、21 条缺 Critical Rules。后文讲 55 条 lint 警告时会回到这里：这些警告全部来自对这套章节骨架的偏离。下一页看「标题即协议」在 OpenClaw 里如何逐行发生。
---
## Persona：谁在做（3 章 · 文件 / 次数）
- Identity & Memory — 141 个文件 / 141 次：写清角色、性格与背景，是 13 个部门 162 个 agent 的人设底座；另 3 个文件用 Identity/Mindset 类标题（合计 144 个文件）
- Communication Style — 140 个文件 / 140 次：定义语气、示例话术与协作方式；如 Code Reviewer 要求先给结论，再按 Blocker / Suggestion / Nit 输出意见
- Critical Rules — 137 个文件 / 137 次（常见变体 Critical Rules You Must Follow）：写死边界与硬约束，如 Evidence Collector 要求每个问题附 Playwright 截图证据

## Operations：做什么（6 章 · 文件 / 次数）
- Core Mission 140 个文件 / 140 次 + Technical Deliverables 104 个文件 / 104 次：主要职责 + 交付模板（审查清单、报告模板、评分表）
- Workflow Process — 117 个文件 / 117 次：分阶段方法论，从 Phase 1 Discovery 到 Phase 4 Review，让 agent 按步骤执行
- Success Metrics 150 次 / 146 个文件 + Advanced Capabilities 105 个文件 / 105 次 + Learning & Memory 83 次 / 83 个文件（广义 97 次 / 91 个文件）：可量化验收指标、进阶技巧与学习记忆（口径：162 个 agent 标题行实测）
