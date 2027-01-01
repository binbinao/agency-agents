---
type: table
title: install.sh 将 12 种工具按落点分 4 类安装
claim: 同一个安装入口按路径表把 12 种工具分发到用户级目录、项目级隐藏目录、单文件或 CLI 注册，只有单文件在已存在时拒绝覆盖
caption: 用户级写 HOME，项目级写 ${PWD}；openclaw 另做 CLI 注册；单文件存在只 warn
source: "scripts/install.sh:105,136-147,303-518,540-650"
notes: |
  这一页回答 install.sh 到底把东西放到哪、会不会覆盖。入口先用 ALL_TOOLS 列出 12 种工具（scripts/install.sh:105），再用 12 个 detect_* 函数（136-147）判断本机是否安装或已有配置目录，例如 claude-code 看 ~/.claude、cursor 看 cursor 命令或 ~/.cursor、aider 只看命令是否存在。默认在终端里弹出交互复选框（interactive_select，188 行起）：[*] 表示探测到，数字 1-12 切换勾选，a/n/d 分别全选、全不选、只选探测到的；--tool <name> 跳过交互只装一个，--no-interactive 自动选中全部探测到的工具，--parallel 通过 xargs -P 并行跑各工具，--jobs N 控制并发数（默认 nproc 或 4）。落点分四类：第一类用户级 ~/，claude-code 直接拷仓库原始 .md 到 ~/.claude/agents/，copilot 拷到 ~/.github/agents/ 和 ~/.copilot/agents/ 两份，antigravity 拷 integrations/antigravity/<name>/SKILL.md 到 ~/.gemini/antigravity/skills/，gemini-cli 装扩展清单和 skills 到 ~/.gemini/extensions/agency-agents/，kimi 拷 agent.yaml 与 system.md 到 ~/.config/kimi/agents/<slug>/；openclaw 虽然也落 ~/.openclaw/agency-agents/<slug>/，但同时属于第四类 CLI 注册——拷完每个 SOUL.md、AGENTS.md、IDENTITY.md 后，如果本机有 openclaw 命令就调用 openclaw agents add <name> --workspace 注册，并提示 openclaw gateway restart 才生效。第二类项目级 ${PWD}/：opencode 写 .opencode/agents/、cursor 写 .cursor/rules/、qwen 写 .qwen/agents/、omp 写 .omp/agents/，都会警告 project-scoped、要从项目根目录运行。第三类单文件：aider 写当前目录 CONVENTIONS.md、windsurf 写 .windsurfrules，目标已存在时只 warn 并 return 0，不覆盖，要重装得手工先删；其余目录型安装同名文件直接覆盖。提醒：install 是本流水线唯一有本机副作用的步骤，会在 ~/.claude、~/.gemini、~/.openclaw、~/.config/kimi 写配置，或在当前目录生成 .opencode、.cursor、.qwen、.omp 和两个单文件。第 3 章到此结束：你已经能从源文件一路追到工具配置目录。下一页进入第 4 章——产物能生成，但什么能被合入？还有，谁在守门，谁又漏掉了谁？
---
| 类别 | 工具 | 行为（落点与覆盖） |
| :--- | :--- | :--- |
| 用户级 ~/ | claude-code、copilot、antigravity、gemini-cli、openclaw、kimi | 写 HOME 配置；前 2 种拷源 .md，其余拷 integrations/ |
| 项目级 ${PWD}/ | opencode、cursor、qwen、omp | 写当前目录隐藏目录；同名直接覆盖 |
| 单文件 | aider CONVENTIONS.md、windsurf .windsurfrules | 写 ${PWD}/；已存在只 warn 不覆盖，需先删再装 |
| CLI 注册 | openclaw | 拷 SOUL/AGENTS/IDENTITY.md 后调 openclaw agents add |
| 选择方式 | 全部 12 种 | detect_* 复选框；--tool 单装 |
