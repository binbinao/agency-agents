---
type: table
caption: 6 个逐 agent 单文件目标：slugify(name) 定文件名；emoji / vibe / services 被丢弃，只留宿主认识的字段
title: 6 个工具按「每 agent 一个文件」输出，目录、后缀与 frontmatter 各取所需
claim: 10 个转换目标里有 6 个逐 agent 生成独立文件；差异集中在目录结构、文件后缀和各自保留的 frontmatter 字段
notes: |
  这一页看 10 个目标里「每 agent 一个文件」的 6 个：antigravity、gemini-cli、opencode、cursor、qwen、omp。共同机制有三点。① 文件名由 slugify(name) 决定——convert.sh:104 转小写、非字母数字替换成连字符、合并连续连字符并去掉首尾，例如 Frontend Developer → frontend-developer；antigravity 额外加 agency- 前缀（convert.sh:110-134，目录 antigravity/agency-<slug>/SKILL.md）。② 每个转换函数只用 awk 的 get_field 抽取少量字段，再配自己的模板写 frontmatter：emoji、vibe、services 等被丢弃，只保留宿主认识的字段；gemini-cli 只留 name 和 description（136-157）；cursor 固定 description、globs 为空、alwaysApply 为 false，改成 .mdc 后缀（229-250）；opencode 把 color 通过 resolve_opencode_color（160-201）映射成 #RRGGBB 并加 mode: subagent（203-227）；qwen 原样追加 tools 行、omp 把 tools 包成数组（343-376、418-449）。③ 正文由 get_body 原样保留，Persona/Operations 内容不变，变的只是外壳。这也解释了为什么严格 YAML 解析失败的 zk-steward 仍能转出 162 个产物——get_field 不依赖完整 YAML 解析。下一页看另外 4 个不按「一 agent 一文件」走的工具。
source: "scripts/convert.sh:104-449"
---
| 目标 | 产物路径 | frontmatter 差异 |
| :--- | :--- | :--- |
| antigravity | antigravity/agency-<slug>/SKILL.md | risk: low、source: community、date_added |
| gemini-cli | gemini-cli/skills/<slug>/SKILL.md | 仅 name（slug）与 description |
| opencode | opencode/agents/<slug>.md | mode: subagent；color 命名色→#RRGGBB |
| cursor | cursor/rules/<slug>.mdc | description / globs 空 / alwaysApply:false |
| qwen | qwen/agents/<slug>.md | name=slug + description；有 tools 才输出 |
| omp | omp/agents/<slug>.md | name=slug + description；有 tools 追加数组 |
