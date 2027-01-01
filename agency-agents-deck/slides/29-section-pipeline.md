---
type: section
title: 03 分发流水线
subtitle: "本章问题：一份 .md 如何变成 11+ 种工具认得的样子？\n上一站：格式即协议 → 这一站：跟着一份文件走完流水线"
claim: convert.sh 把 162 个 agent 转成 10 种格式的 integrations/ 产物；install.sh 分发 12 种工具——Claude Code / Copilot 直接复制源 .md，其余工具读取 integrations/ 产物
notes: |
  第 3 章开场（30 秒）：上一章你把一份 .md 放在显微镜下，发现「章节标题就是解析协议」，而转换器只做字段过滤、正文透传。现在把这份文件放回流水线：它如何变成 11+ 种工具认得的样子？这一章回答：convert.sh 与 install.sh 如何分工（页 30）；10 个转换目标如何分成「每 agent 一文件」6 个与聚合/拆分 4 个（31–32）；每个宿主只保留自己认识的 frontmatter、正文原样透传（33–34）；--parallel 为什么只并行 7 个、哪 2 个必须串行（35）；扫描范围与 awk 解析约定（36）；Claude Code / Copilot 走原生 .md 免转换（37）；Cursor / OpenCode / Qwen 三种产物对比（38）；最后落到 install.sh 的 4 类安装位置与交互选择（39）。记住：转换器是字段过滤器加模板，不是重写 agent；README 11 种与 install 12 种的口径差会在本章说清。本章 11 页，约 20.5 分钟，到第 39 页结束。
---
