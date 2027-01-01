---
type: table
title: 每个工具只拿到它认识的 frontmatter，正文原样透传
claim: 转换器是字段过滤器 + 模板，不是重写：宿主约定决定哪些字段保留、改写或丢弃
caption: 同一份正文经 get_body 原样拼进各宿主 frontmatter 模板；tools 仅在源文件声明时输出
source: scripts/convert.sh:98-449（get_body:98、slugify:104、antigravity:110、gemini_cli:136、opencode:203、cursor:229、qwen:343、omp:418）
notes: |
  这一页讲 convert.sh 的核心设计——正文不变、frontmatter 变。脚本先用 awk 的 get_field 取字段、get_body 去掉原 frontmatter 留下正文，再用 slugify 把 name 转成小写 kebab-case，然后把同一份正文原样拼进每个宿主的 frontmatter 模板。逐行看：cursor 只要 description，并追加 globs 空串和 alwaysApply:false，原 name、color、emoji、vibe 全丢，产物是 cursor/rules/<slug>.mdc；opencode 保留原始 name 而不是 slug，description 之外补 mode: subagent，color 通过 resolve_opencode_color 把 cyan/purple 等命名色映射成 #RRGGBB，产物 opencode/agents/<slug>.md；qwen 和 omp 都用 slug 作 name，只带 description，且 tools 仅当源文件有 tools 字段时才输出——omp 还要写成 tools 数组形式；antigravity 与 gemini-cli 都输出 SKILL.md，gemini 只保留 name=slug 和 description，antigravity 额外加 risk: low、source: community、date_added: 当天日期，且 name 带 agency- 前缀。共同点：color、emoji、vibe 对大多数宿主都被丢弃，因为它们属于仓库自己的叙事字段，不是宿主格式的一部分。这张表覆盖 6 个转换目标；openclaw、kimi、aider、windsurf 走别的结构（如 openclaw 按章节拆 SOUL/AGENTS/IDENTITY，kimi 是 agent.yaml + system.md），不在本表展开。下一页用 Qwen 这个最精简的宿主，把「最小兼容面」讲透。
---
| 目标 | 保留或改写 | 丢弃 | 说明或产物 |
| :--- | :--- | :--- | :--- |
| cursor | description；追加 globs 空串、alwaysApply:false | name、color、emoji、vibe | rules/<slug>.mdc（正文原样拼接） |
| opencode | name 原名、description、color→hex | emoji、vibe | 加 mode: subagent → agents/<slug>.md |
| qwen | name=slug、description；可选 tools | color、emoji、vibe | 仅源有 tools 才输出；agents/<slug>.md |
| omp | name=slug、description；可选 tools[] | color、emoji、vibe | 仅源有 tools 才输出；agents/<slug>.md |
| antigravity + gemini | name=slug（antigravity 前缀）、description | color、emoji、vibe | SKILL.md；加 agency- 与 risk/source/date_added |
