---
type: chart
chart: line
title: 规模集中在 3 个部门：marketing、specialized、engineering 占 51%
claim: 162 个 agent 分布在 13 个部门，前三大部门 marketing、specialized、engineering 共 83 个（51%）
unit: 个
x_label: 部门（按规模降序）
y_label: 累计 agent 数
caption: 按规模降序累计：前 3 个部门 83 个（51%）；13 个部门合计 162 个。
source: agent frontmatter 实测（2026-12-21）
notes: |
  现在看地图的形状。把 13 个部门按人数从多到少排开，你会看到明显的头部集中：marketing 29、specialized 28、engineering 26，三个部门合计 83 个，占 162 的 51%；再加上 game-development 20 个，前四个部门覆盖 103 个（64%）。剩下 10 个部门是长尾：design、sales、testing 各 8 个，paid-media 7 个，project-management、spatial-computing、support 各 6 个，academic、product 各 5 个。你可能会问：为什么能确定是 162？口径是扫描 13 个部门目录下带 YAML frontmatter 的 agent .md 逐一计数，再把 README 名册里形如 (<division>/.../*.md) 的唯一链接与实际文件集合做集合比较，162 = 162，无缺失也无多余；该口径由 ADR 0002 固定，访谈里提过的 181 和仓库自述的 140+ 都不再使用。下一页我们就去面对后一个数字：仓库自己说的，为什么不作数。
---
| 部门 | 累计 agent 数 |
| :--- | ---: |
| marketing | 29 |
| specialized | 57 |
| engineering | 83 |
| game-development | 103 |
| design | 111 |
| sales | 119 |
| testing | 127 |
| paid-media | 134 |
| project-management | 140 |
| spatial-computing | 146 |
| support | 152 |
| academic | 157 |
| product | 162 |
