---
type: table
title: lint 只拦 frontmatter 硬错误，章节缺失一律只报警告
claim: 4 条规则里只有前两条报 ERROR，55 条警告全部来自推荐章节缺失，不是 0 条警告
caption: 4 步检查在 lint_file() 中依次执行；实测 ./scripts/lint-agents.sh 默认扫描 11 个部门目录（149 个文件）
source: scripts/lint-agents.sh:37-79；实测 ./scripts/lint-agents.sh（149 个文件，0 errors / 55 warnings）
notes: |
  这页纠正两个常见误解。第一，lint 是格式门槛，不是质量评审：它只确认文件开头有 --- 且 YAML 块非空、必需字段 name/description/color 存在，其余全是警告。scripts/lint-agents.sh:37-53 检查 frontmatter 起始 --- 与非空，第 55-61 行按 REQUIRED_FRONTMATTER（第 27 行）逐个 grep 必需字段，这两类才计入 errors；第 63-72 行检查 Identity、Core Mission、Critical Rules 三个推荐章节，缺失只记 WARN；第 74-78 行检查正文是否少于 50 words，同样只记 WARN。第二，别把 PASSED 当成 0 warning：2026-12-21 实测 149 个文件得到 0 error(s)、55 warning(s)，其中 Identity 缺 16 次、Core Mission 缺 18 次、Critical Rules 缺 21 次，16+18+21=55，全部来自推荐章节缺失；正文过短 0 次。另外注意 scripts/lint-agents.sh 的 AGENT_DIRS 只列 11 个目录，没含 academic 和 sales，所以覆盖 149 个而不是全部 162 个 agent——这就是为什么它没发现那 13 个文件。写新 agent 时，lint 通过只说明格式没硬伤，章节完整性仍靠人和规则自觉。下一页我们把这句「覆盖 149 个而不是 162 个」拆成三个真实的边界现场。
---
| 规则 | 级别 | 实测 |
| :--- | :--- | :--- |
| frontmatter 起始 --- 且非空 | ERROR | 0 次触发 |
| 必须含 name、description、color | ERROR | 0 次触发 |
| 推荐章节 Identity、Core Mission、Critical Rules 缺失 | WARN | 55（16 / 18 / 21） |
| 正文 <50 words | WARN | 0 次触发 |
