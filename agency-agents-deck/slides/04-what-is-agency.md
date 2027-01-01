---
type: two_column
caption: 仓库定位是 agent 人设库：Markdown 定义 + 3 个分发脚本，不是运行时框架。
source: README.md:12-21；CONTRIBUTING.md:81-175；scripts/convert.sh；scripts/install.sh
title: The Agency 是 agent 人设库，不是可运行框架
claim: 仓库交付的是带人设与交付物规范的 Markdown 定义，不是运行时或 SDK
notes: |
  先把你可能有的直觉说破：看到 162 个 .md，很容易以为这是一个「可运行的 agent 框架」。不是。README.md:12-21 把它称为「collection of meticulously crafted AI agent personalities」，强调 Specialized / Personality-Driven / Deliverable-Focused / Production-Ready，用法只有两种：把文件复制进 ~/.claude/agents/，或当参考阅读。左栏是它「是」什么：13 个部门目录里 162 个带 YAML frontmatter 的 .md，正文按 Persona / Operations 两组组织，写清身份、沟通风格、硬规则、任务、交付物模板、工作流和成功指标（CONTRIBUTING.md:81-175 给模板；lint-agents.sh 查 name/description/color 三个必需字段和 Identity/Core Mission/Critical Rules 三个推荐章节）；scripts/ 下只有 convert.sh、install.sh、lint-agents.sh 三个 Bash 脚本。右栏是它「不是」什么：没有可执行应用代码、没有运行时或 API，一个 agent 文件自己不会推理；convert.sh 只是把 .md 文本改写成各工具格式（Cursor .mdc、Aider CONVENTIONS.md、OpenClaw SOUL.md 等 10 种目标），install.sh 只是把产物复制到 12 种工具配置目录，真正的模型调用、工具使用与会话发生在 Claude Code、Cursor 等宿主里。跨工具能成立，正因为它是纯文本 + frontmatter + 固定章节结构；它是宿主工具的内容供给层，不替代宿主。下一页把「内容」和「构建系统」拆成 4 类资产。
---
## 是：162 个 Markdown 定义 + 3 个分发脚本
- 13 个部门目录共 162 个带 YAML frontmatter 的 .md（name/description/color/emoji/vibe），README 名册 162 = 162 全覆盖
- 正文按 Persona / Operations 两组组织：Identity & Memory、Communication Style、Critical Rules；Core Mission、Technical Deliverables、Workflow Process、Success Metrics
- 3 个 Bash 脚本负责分发与检查：convert.sh（680 行，10 种转换目标）、install.sh（664 行，12 种工具）、lint-agents.sh（116 行，查字段与推荐章节）

## 不是：可执行应用、运行时或宿主替代品
- 没有可执行应用代码或依赖构建：agent 是交给宿主加载的文本，推理与工具调用发生在 Claude Code、Cursor 等宿主里
- 没有运行时、服务或 API：不调用模型；convert.sh 只把 .md 改写成目标格式，install.sh 只把产物复制到工具配置目录
- 不替代宿主工具：只做跨工具打包适配（Cursor .mdc、Aider CONVENTIONS.md、OpenClaw SOUL.md 等 10 种），不提供会话与工具执行能力
