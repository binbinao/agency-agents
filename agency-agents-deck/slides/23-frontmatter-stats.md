---
type: chart
chart: bar
title: "frontmatter 实测：核心字段接近全覆盖，\n扩展字段仍然属于少数派"
claim: 161 个可严格解析的 agent 中核心字段覆盖 160–161，tools 15、services 1、author 7
unit: 个
x_label: 字段类别
y_label: agent 文件数
caption: 161 个可严格解析 agent 的字段覆盖（zk-steward 因 YAML 错误未计入）。
source: frontmatter 实测（2026-12-21）
notes: |
  口径先讲清楚——为什么这张图的分母是 161 而不是 162。我们扫描 13 个部门目录下所有带 frontmatter 的 agent .md（共 162 个），用 YAML 解析器逐个解析 frontmatter：161 个能严格解析，只有 specialized/zk-steward.md 解析失败，因为它的 description 里有未加引号的冒号，触发 YAML 语法错误；zk-steward 这个边界案例在第 27 页单独处理。再看分布形状：核心四字段 name、description、color、emoji 在 161 个文件里全部出现（各 161）；vibe 出现在 160 个文件，唯一缺失的是 engineering/engineering-cms-developer.md。扩展字段完全是少数派：tools 只有 15 个文件声明（全部集中在 marketing 和 paid-media：8 个 marketing/product 文件写 WebFetch, WebSearch, Read, Write, Edit，7 个 paid-media 文件在此基础上多一个 Bash）；author 7 个，全部是同一个作者 John Williams (@itallstartedwithaidea) 署名的 paid-media 文件；services 只有 1 个——marketing/marketing-carousel-growth-engine.md 声明了 Gemini API 与 Upload-Post。结论：frontmatter 的稳定契约就是核心四字段加 vibe；tools/author/services 属于个别作者的扩展用法，写新 agent 时不应假定它们普遍存在。下一页从「头上有什么字段」切到「正文怎么写」。
---
| 字段类别 | agent 文件数 |
| :--- | ---: |
| 核心四字段 | 161 |
| vibe | 160 |
| tools | 15 |
| author | 7 |
| services | 1 |
