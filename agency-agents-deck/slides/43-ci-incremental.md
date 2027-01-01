---
type: bullets
caption: 口径：CI 只对 PR 改动文件跑 lint；paths 12 个部门 glob，缺 academic。
source: .github/workflows/lint-agents.yml:1-34；scripts/lint-agents.sh:13-25
title: CI 只 lint 本次 PR 改到的文件，不做全仓库扫描
claim: GitHub Action 是增量护栏：只在 PR 改动命中路径时对 changed files 跑 lint
notes: |
  这一页讲 .github/workflows/lint-agents.yml 的增量设计，以及为什么本地跑 ./scripts/lint-agents.sh 与 CI 结果可能不同。先看触发：workflow 只监听 pull_request，paths 列出 12 个部门目录 glob（design、engineering、game-development、marketing、paid-media、sales、product、project-management、testing、support、spatial-computing、specialized），没改到这些路径的 PR 整个 workflow 都不触发，所以它不是全仓库扫描，而是 PR 增量护栏。注意 12 个 glob 里没有 academic，academic 的改动不会触发 CI。checkout 设置 fetch-depth: 0，是为了拿到完整历史，让后面的三点 diff origin/<base_ref>...HEAD 能算出 base 与 HEAD 的分叉点。Get changed agent files 步骤用 git diff --name-only --diff-filter=ACMR 加 12 个 **/*.md pathspec，把结果写进步骤输出 files（heredoc 包住多行），空结果时打印 No agent files changed.。Run agent linter 步骤带 if: steps.changed.outputs.files != ''，无改动直接跳过；有改动时 chmod +x scripts/lint-agents.sh，再执行 ./scripts/lint-agents.sh $CHANGED_FILES，把文件列表作为位置参数传入。关键差异在 scripts/lint-agents.sh 的参数分支：不带参数时它遍历 AGENT_DIRS 的 11 个目录（缺 academic 和 sales），本仓库实测扫 149 个文件、0 errors / 55 warnings；带文件参数时只 lint 传入的那批文件。于是本地默认全量会漏掉 academic 5 个与 sales 8 个、共 13 个（149/162），而 CI 的 glob 包含 sales 却不含 academic；另外 CI 的 ACMR 过滤会忽略纯删除，只看新增/复制/修改/重命名。结论：CI 只保证本 PR 改动过的文件，本地全量验证仍是必要的。下一页把 lint 规则拆开：它到底在拦什么，又放过了什么？
---
- 触发：pull_request + paths 命中 12 个部门 glob（.github/workflows/lint-agents.yml:1-17）；未命中不启动 workflow
- checkout 配 fetch-depth: 0，拉全历史，让 origin/<base_ref>...HEAD 三点 diff 找得到分叉点
- 取 changed files：git diff --name-only --diff-filter=ACMR origin/base...HEAD -- 12 个 'dir/**/*.md'，写入 steps.changed.outputs.files
- 无改动：打印 No agent files changed.，lint step 因 if: steps.changed.outputs.files != '' 跳过
- 有改动：chmod +x scripts/lint-agents.sh 后执行 ./scripts/lint-agents.sh $CHANGED_FILES，只检查传入文件
- 结论：CI 是 PR 增量护栏，不能代替本地 ./scripts/lint-agents.sh 全量扫描（11 个部门 / 149 个文件）
