---
type: bullets
caption: 口径：README 列 11 种工具；ALL_TOOLS 12 种（多 omp）；convert 只转 10 种。
source: "scripts/convert.sh:541-552,580；scripts/install.sh:105,303-340；integrations/claude-code/README.md；docs/adr/0002-data-definitions-and-throughline.md"
title: Claude Code 与 Copilot 免转换：直接复制原生 .md
claim: README 11 种工具里 2 种原生 .md 免转换，install 直接复制；实际 ALL_TOOLS 为 12 种（多 omp）
notes: |
  这一页讲分发流水线的两个例外。convert.sh 只处理 10 种需要格式转换的工具：antigravity、gemini-cli、opencode、cursor、aider、windsurf、openclaw、qwen、kimi、omp；有效目标清单（scripts/convert.sh:580）和转换 case（:541-552）里都没有 claude-code 或 copilot，传 --tool claude-code 会被判为 Unknown tool 退出。原因是 Claude Code 和 GitHub Copilot 本来就接受 .md + YAML frontmatter 格式，所以 install_claude_code（install.sh:303-320）直接遍历 13 个部门目录，跳过首行不是 --- 的非 agent 文档，把每个 .md cp 到 ~/.claude/agents/；install_copilot（:321-340）更直接：同一份文件同时复制到 ~/.github/agents/ 和 ~/.copilot/agents/，每个 agent 落两份。这也解释了为什么 integrations/claude-code/ 和 integrations/github-copilot/ 下各只有一个 README.md，没有任何转换产物，.gitignore 里也没有它们的产物规则。原生 .md 和转换产物的分界就在这一步：转换产物是宿主不认识源格式时才需要生成的中间层，而原生工具消费的就是源文件本身。代价体现在口径上：README「Supported Tools」列 11 种（漏了 omp），install.sh 的 ALL_TOOLS 是 12 种（install.sh:105，多 omp），convert.sh 只转 10 种；ADR 0002 要求按上下文精确引用这三个数字，概括时才写「11+ 种工具」。实际收益是修改 agent 后无需重跑 convert，直接 install --tool claude-code 即可拿到最新文件——免转换工具最省事，但也最容易和文档口径打架。下一页把 Cursor / OpenCode / Qwen 三种真实产物并排放在一起。
---
- convert.sh 只列 10 个转换目标（antigravity 到 omp）：清单与 case 均不含 claude-code、copilot；--tool 不接受二者（scripts/convert.sh:580、541-552）
- install_claude_code：遍历 13 个部门目录，跳过首行不是 --- 的文档，把原生 .md 直接 cp 到 ~/.claude/agents/（scripts/install.sh:303-320）
- install_copilot：同一份 .md 同时复制到 ~/.github/agents/ 与 ~/.copilot/agents/，一个 agent 落两份（scripts/install.sh:321-340）
- integrations/claude-code/ 与 github-copilot/ 下各只有一个 README.md（写明无需转换），无转换产物，.gitignore 也无对应规则
- 口径打架：README 列 11 种（未列 omp），install.sh 的 ALL_TOOLS 实装 12 种（多 omp），convert.sh 只转 10 种（README.md:514-524、scripts/install.sh:105，ADR 0002）
- 含义：免转换最省事——改完 agent 无需重跑 convert，install --tool claude-code 直接拿最新 .md；但清单缺单一事实源，最易与文档口径打架
