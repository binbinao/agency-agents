---
type: table
title: 正文不动，frontmatter 与后缀按宿主重写
claim: 三个宿主产物都原样保留正文，但 frontmatter 字段集与文件后缀完全不同
caption: 口径：同一源文件经 get_body 逐字透传，差异只在 frontmatter 与后缀。
source: scripts/convert.sh:203-250,343-376；testing/testing-accessibility-auditor.md；实测 .scratch/agency-agents/convert-cursor/（162 个 .mdc）
notes: |
  先看 Cursor 的真实产物 .scratch/agency-agents/convert-cursor/cursor/rules/accessibility-auditor.mdc：开头只有三行——description 原样保留源文件的一句话专长，globs 为空串，alwaysApply 为 false；源文件的 name、color、emoji、vibe 全部丢弃，后缀也从 .md 换成 .mdc。同一源文件转给 OpenCode 会变成 opencode/agents/accessibility-auditor.md：name 保留原始名称而不是 slug，补 mode: subagent，color 经 resolve_opencode_color 把命名色映射成 #RRGGBB；转给 Qwen 则是 qwen/agents/<slug>.md，name 用 slugify 后的 slug，只留 description，且仅当源文件声明 tools 时才多一行 tools。三种目标的后缀与字段集完全不同，但正文都由 get_body 去掉原 frontmatter 后原样拼接——这正是 convert.sh 的核心设计：正文不动，frontmatter 由宿主约定决定。对照第 33 页的字段表：这一页是同一结论的实物证据。下一页看 install.sh 把这些产物放到哪里、会不会覆盖。
---
| 目标 | 实测产物（accessibility-auditor） | frontmatter 逐字段 |
| :--- | :--- | :--- |
| cursor | cursor/rules/accessibility-auditor.mdc | description（原句）；globs: ""；alwaysApply: false |
| opencode | opencode/agents/accessibility-auditor.md | name（原名）；description；mode: subagent；color: '#0077B6' |
| qwen | qwen/agents/accessibility-auditor.md | name（slug）；description；源有 tools 才多一行 tools: |
