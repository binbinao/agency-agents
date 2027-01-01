---
type: table
caption: 4 个多文件或单文件聚合目标；aider 与 windsurf 先写 mktemp 临时文件，main 尾部再 cp 到 integrations/
source: scripts/convert.sh:252-519
title: 4 个工具不是一 agent 一文件，而是合并或拆分输出
claim: 10 个转换目标中有 4 个走多文件或单文件聚合：openclaw、kimi、aider、windsurf
notes: |
  上一页 6 个目标是「一个 agent 一个文件」，这一页剩下 4 个分成两种形态。第一种是「每个 agent 一个目录、但目录里不止一个文件」。openclaw 最重要：把 body 按 ## 章节标题关键词拆成两个桶——命中 identity、communication、style、critical rule、rules you must follow 的进 SOUL.md（人设、语气、边界），其余 mission、deliverables、workflow 等以及未命中的默认进 AGENTS.md；IDENTITY.md 从 frontmatter 取 emoji + name + vibe，缺失时回退到 name + description。这种拆分完全依赖第 2 章讲的 Persona / Operations 章节协议：章节标题不按约定写，关键词就匹配不上。kimi 是 <slug>/agent.yaml + system.md：yaml 固定 version: 1、name=<slug>、extend: default、system_prompt_path: ./system.md，正文进 system.md（378-409）。第二种是「所有 agent 聚合进一个文件」：aider 把所有 agent 依次追加到单一 CONVENTIONS.md（每 agent 一个 ---、## <name>、> description、正文，481-499）；windsurf 追加到单一 .windsurfrules（每 agent 以 80 个 = 与 ## <name>、description 分隔，501-519）。聚合产物先写 mktemp 临时文件，main 尾部才 cp 到 integrations/aider 与 integrations/windsurf（453-479, 660-670）。并发边界也随之确定：openclaw、kimi 各写各的目录可并行；aider、windsurf 共享单文件只能串行（610-632，接 35 页）。下一页把这两类放到一张表里，看每个宿主到底保留哪些字段。
---
| 目标 | 输出形态 | 机制 / 落点 |
| :--- | :--- | :--- |
| openclaw | <slug>/{SOUL.md, AGENTS.md, IDENTITY.md} | 按 ## 关键词拆 body；IDENTITY 取 emoji+vibe |
| kimi | <slug>/agent.yaml + system.md | yaml 固定 version: 1、extend: default、system_prompt_path |
| aider | 单一 CONVENTIONS.md | 每 agent 追加 ---、## <name>、> description、正文 |
| windsurf | 单一 .windsurfrules | 80 个 = 与 ## <name>、description 分段追加 |
