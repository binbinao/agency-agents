---
type: image
image: assets/command-cheatsheet.png
alt: convert 与 install 可复现命令：convert --tool cursor 实测 162 个 .mdc；--parallel 只并行 7 个独立目录工具，aider 与 windsurf 串行；install 按用户目录、项目目录、单文件三类落点分发，生成物永不入库
caption: "口径：convert 实测 162 个产物；--parallel 只并行 7 个工具；install 按工具落点分发；生成物永不入库。\n来源：scripts/convert.sh:62,610；scripts/install.sh:105"
title: "从 agent 到工具：convert 162 个产物，install 分发\n生成物永不入库"
claim: 完整流水线可复现：convert 实测 162 个产物，install 按工具位置分发，生成物不入库
notes: |
  这一页把 convert → install 流水线落到可以直接照做的命令上，是 58 页之后的后半段。先生成：单工具用 ./scripts/convert.sh --tool cursor --out <目录>，本会话实测指向 agency-agents-deck/.scratch/agency-agents/convert-cursor，输出 162 个 cursor/rules/*.mdc，与 162 个 agent 一一对应；不传 --out 时默认写到仓库根 integrations/<tool>/（convert.sh:62）。全量重生成用 ./scripts/convert.sh --parallel：10 个转换目标里只有 7 个各写独立目录的工具并行（antigravity、gemini-cli、opencode、cursor、openclaw、qwen、omp，convert.sh:610），aider 与 windsurf 共享单文件 CONVENTIONS.md / .windsurfrules 必须串行。生成物不能进仓库：.gitignore 排除了 integrations/ 下的全部生成文件，只跟踪各工具 README.md；CONTRIBUTING.md:264-265 明确把提交生成产物、未经讨论批量改现有 agent 列为永远关闭的 PR。再分发：交互式跑 ./scripts/install.sh（终端里弹出复选框），或在脚本/CI 里用 ./scripts/install.sh --no-interactive --tool cursor 跳过交互只装一个；integrations/ 缺失时脚本先报错要求跑 convert。要特别提醒：install 是整条流水线唯一有副作用的步骤，它会真的往本机用户目录（~/.claude、~/.copilot、~/.gemini、~/.openclaw、~/.config/kimi）或当前项目目录（${PWD}/.cursor、.opencode、.qwen、.omp）写文件，所以项目级工具要从目标项目根目录运行。覆盖规则也不同：aider 的 CONVENTIONS.md 和 windsurf 的 .windsurfrules 已存在时只 warn、不覆盖，需要手动删掉再装；目录型工具则直接覆盖同名文件。到这里，新增 → lint → convert → install 四步你已经全部走过；下一页用 15 分钟自测把它们收束成你自己的话。
---
