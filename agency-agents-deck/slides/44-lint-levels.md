---
type: chart
chart: bar
unit: 条
x_label: 扫描范围
y_label: 缺失警告数
title: 默认 149 个文件 55 条警告，补扫 162 个文件 65 条
claim: 同一套 lint 规则下默认扫描只覆盖 149 个文件、55 条警告；补扫全量 162 个文件后为 65 条警告，新增 10 条来自 academic + sales
caption: 默认 149 个文件 55 条警告；补扫 162 个文件 65 条警告（+10 来自 academic 与 sales）。
source: scripts/lint-agents.sh:37-79；2026-12-21 实测
notes: |
  这一页把 warning 总数从「规则是什么」推进到「扫描范围差多少」：同一套 lint 规则、同一份仓库，默认只扫 11 个部门目录的 149 个文件，实测 0 error(s)、55 warning(s)；把 academic 5 个与 sales 8 个共 13 个文件显式传给脚本后，全量 162 个文件得到 0 error(s)、65 warning(s)，多出的 10 条警告全部来自这 13 个文件（academic 与 sales）。所以 55 不是仓库全部警告数，而是默认覆盖面的警告数；规则分类（2 条 ERROR + 2 条 WARN、55 条全部来自推荐章节缺失，分布 16/18/21）见第 26 页，这里不再重复。scripts/lint-agents.sh 第 82–84 行：只要命令行传入文件参数，files=("$@") 就直接按传入列表 lint；不传参数时才遍历 AGENT_DIRS 的 11 个目录（第 13–25 行、86–92 行）。因此默认 ./scripts/lint-agents.sh 与显式传入 162 个文件的结果不同，CI 又只检查 PR 改动文件（页 43），三者口径要分开记。下一页把「149/162」这 13 个缺口逐个数清。
---
| 扫描范围 | 缺失警告数 |
| :--- | ---: |
| 默认 149 个文件 | 55 |
| 补扫 162 个文件 | 65 |
