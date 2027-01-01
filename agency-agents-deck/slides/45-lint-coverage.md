---
type: big_number
value: "149/162"
label: 默认全量扫描：11 / 13 个部门
title: 默认全量 lint 只扫 149/162 个 agent，漏掉 academic 与 sales 共 13 个
claim: 默认全量扫描范围 11 个目录 = 149 个文件，与实际 162 个 agent 之间有 13 个缺口
notes: |
  这一页把第 27 页提到的「lint 全量漏 13 个」拆开讲清楚。根因是 scripts/lint-agents.sh 第 13–25 行的 AGENT_DIRS 数组硬编码了 11 个部门目录，没有 academic，也没有 sales；不传参数时脚本第 86–92 行只遍历这 11 个目录，实测扫到 149 个文件，结果为 0 error(s)、55 warning(s) 并打印 PASSED。而 13 个部门实际共有 162 个 agent：缺失的正是 academic 5 个加 sales 8 个，共 13 个，占 162 的约 8%。关键在于 PASSED 不等于全部 162 个都被检查过——默认全量扫描不会发现这 13 个文件的问题。第 82–84 行的另一个分支是：只要命令行传入文件参数，files=("$@") 就直接按传入列表 lint。我们实测单独传 academic 与 sales 的 13 个文件得到 0 error / 10 warning，传全部 162 个文件得到 0 error / 65 warning（55+10）。这也解释了 CI 的行为：.github/workflows/lint-agents.yml 第 11 行 paths 和第 32 行 changed glob 都包含 sales，所以 PR 里改动 sales 文件时，CI 会把变更文件作为参数显式传给 ./scripts/lint-agents.sh，sales 改动其实是会被检查的；但 CI 的 paths 与 glob 都漏了 academic，academic 的改动连 workflow 都不会触发。这是脚本目录清单与 CI paths 清单不同步的后果，也正是第 47 页「扩展仓库要同步三处清单」的现成例子（convert.sh AGENT_DIRS、lint-agents.sh AGENT_DIRS、CI paths）。因此本地要复现全量 162 覆盖，必须显式传入文件列表，例如用 git ls-files 列出 13 个目录的 162 个 .md 再传给脚本；默认的 ./scripts/lint-agents.sh 永远只覆盖 149 个。下一页换到内容质量：脚本不管的那些事，CONTRIBUTING 怎么写。
---
漏掉 academic 5 个 + sales 8 个 = 13 个（约 8%）。传参补扫 162 个：0 个错误 / 65 条警告；默认 149 个：0 个错误 / 55 条警告。补扫：./scripts/lint-agents.sh $(git ls-files 'academic/*.md' 'sales/*.md')
