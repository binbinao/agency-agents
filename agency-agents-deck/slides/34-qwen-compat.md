---
type: bullets
caption: 口径：Qwen Code 只要求 name/description；正文经 get_body 原样透传 ${variable} 模板。
source: CONTRIBUTING.md:219-221；scripts/convert.sh:343-376
title: Qwen 兼容：最小 frontmatter + 正文模板原样透传
claim: Qwen Code 只认 name/description，转换器输出最小头并原样保留正文 ${variable} 模板
notes: |
  这一页收束第 3 章的格式地图，讲 Qwen 兼容的两个关键设计：最小 frontmatter + 正文原样透传。Qwen Code 的 SubAgent 规范在 CONTRIBUTING.md:219-221 写明：frontmatter 只要求 name 和 description 两个字段，color、emoji、version 这些其他宿主会写的字段直接省略，因为 Qwen 不使用它们。convert_qwen（scripts/convert.sh:343-376）就实现这个最小兼容面：用 get_field 取 name、description、tools，slugify 把名字转成小写 kebab-case 作 name（例如 "Frontend Developer" 变成 "frontend-developer"），description 原样透传，输出 integrations/qwen/agents/<slug>.md。tools 是唯一可选字段——只有源文件有 tools 字段时才输出 tools: 行；实测 162 个 agent 里只有 15 个声明 tools，所以绝大多数 qwen 产物头部只有两行。正文用 get_body 去掉原 frontmatter 后整段拼进 HEREDOC，一个字符都不改，因此 ${variable} 模板能活到 Qwen 运行时。举个实际例子：agent 正文里的 bash 代码块如果写 project="${project_name}" 和 echo "Deploying ${project_name} to ${environment}"，Qwen 执行时会按当前上下文替换 project_name、environment；同样 ${task_description} 也能用在提示语里。对比其他目标：opencode 保留 name 原名并追加 mode: subagent、把 color 解析成 hex（scripts/convert.sh:203-226）；cursor 追加 globs: "" 和 alwaysApply: false（:229-249）；Qwen 不加任何宿主扩展字段。工程铁律：给新工具写 converter 之前，先确认宿主对 frontmatter 的约束（哪些必填、哪些可选、哪些保留字），再写 HEREDOC 模板；不要复制粘贴别的工具的整块头，宿主不认的字段轻则被忽略，重则让 frontmatter 解析失败。下一页看 convert --parallel 的并发边界。
---
- Qwen Code SubAgent 只要求 name、description 两个 frontmatter 字段；color、emoji、version 一律省略（CONTRIBUTING.md:219-221）
- convert_qwen：name = slugify(name)，description 原样透传，输出 integrations/qwen/agents/<slug>.md（scripts/convert.sh:343-376）
- tools 仅当源文件声明时才输出 tools: 行；162 个 agent 中只有 15 个带该字段，其余产物头部只有两行（呼应第 23 页）
- 正文经 get_body 原样拼进 HEREDOC，不转义 ${project_name}、${task_description}；Qwen 运行时替换为动态上下文
- 对照：opencode 追加 mode: subagent + color→hex（scripts/convert.sh:203-226），cursor 追加 globs: "" + alwaysApply: false（scripts/convert.sh:229-249）；Qwen 不加扩展字段
- 加新工具先确认宿主 frontmatter 约束（必填/可选/保留字）再写 HEREDOC；不要复制粘贴整块头部，避免塞进宿主不认的字段
