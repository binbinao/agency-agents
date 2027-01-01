---
type: image
image: assets/agent-anatomy.png
alt: 一个 agent .md 文件的解剖：frontmatter 5 个标准字段、lint 硬查 name/description/color；正文分为 Persona（Identity & Memory、Communication Style、Critical Rules）与 Operations（Core Mission、Technical Deliverables、Workflow Process、Success Metrics、Advanced Capabilities）
title: 一个 agent 文件 = 5 个标准字段 + 两段式正文
claim: 规范要求 name/description/color/emoji/vibe 五个字段，lint 只硬查前三，正文按 Persona/Operations 两大组组织
caption: "口径：一个 agent 文件 = frontmatter + Persona/Operations；lint 硬查 name/description/color，规范 5 个字段；161 个可严格解析。\n来源：AGENTS.md:45；scripts/lint-agents.sh:27；frontmatter 实测"
notes: |
  把一份 agent 文件想象成一张身份证 + 一份岗位说明书。先看 frontmatter：AGENTS.md:45 的规范列了 5 个字段——name、description、color、emoji、vibe，外加可选的 services；但 lint-agents.sh:27 的 REQUIRED_FRONTMATTER 只硬查 name、description、color 三个，emoji 和 vibe 缺失不会报 error——这是「规范」与「检查」的第一道缝。实测 161 个可严格 YAML 解析的文件（specialized/zk-steward.md 因 description 含未加引号的冒号解析失败，已剔除）：五个标准字段里 name/description/color/emoji 都是 161/161，只有 vibe 是 160/161，唯一缺 vibe 的是 engineering/engineering-cms-developer.md；可选扩展 tools 15 个、services 1 个、author 7 个。以 engineering/engineering-code-reviewer.md:1-8 为例：name 是 Code Reviewer，color 为 purple，emoji 为 👁️，vibe 是一句「像导师而不是守门人一样评审代码」的人设钩子。正文分成两大组：Persona 组放 Identity & Memory、Communication Style、Critical Rules；Operations 组放 Core Mission、Technical Deliverables、Workflow Process、Success Metrics、Advanced Capabilities。这个分组和章节标题不是装饰：convert.sh 把 agent 拆成各工具格式时依赖这些标题做解析，所以改标题要谨慎（页 25 见分晓）。一句话记忆：写作看 5 个字段，lint 卡 3 个字段，正文按 Persona/Operations 两组写。
---
