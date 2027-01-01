---
type: bullets
caption: 口径：新增 agent 6 步闭环；路径模板 <division>/<division>-<slug>.md。
source: CONTRIBUTING.md:29-49,87-96,153-173,255-286；scripts/lint-agents.sh:13-25
title: 新增一个 agent 的最小闭环是 6 步：写对文件、跑通 lint、按规矩提 PR
claim: 新增 agent 不是写 prompt，而是满足目录/字段/章节/示例/指标五项规范并通过 lint
notes: |
  这一页把新增 agent 落成可以照着做的 6 步，从「看懂」切到「动手」。第 1 步目录：常规文件是 <division>/<division>-<slug>.md，例如 testing/testing-accessibility-auditor.md；例外是 game-development，按引擎分子目录（unity/、unreal-engine/、godot/、roblox-studio/、blender/），共 20 个 agent。想开新 division 先开 GitHub Discussion（CONTRIBUTING.md:255-261），因为新目录要同步改 convert.sh 和 lint-agents.sh 的目录清单。第 2 步 frontmatter：CONTRIBUTING.md:87-96 的模板列出 name/description/color/emoji/vibe 五个字段，services 可选，只有需要外部服务才写（目前全库仅 marketing/marketing-carousel-growth-engine.md 声明 Gemini API 与 Upload-Post）；lint 只硬查 name/description/color，但 emoji 和 vibe 是规范要求，注意 description 里出现冒号要加引号，zk-steward 就是反例。第 3 步正文：按 CONTRIBUTING.md:153-173 的两段式分组——Persona 放 Identity & Memory、Communication Style、Critical Rules，Operations 放 Core Mission、Technical Deliverables、Workflow Process、Success Metrics、Advanced Capabilities；convert.sh 依赖这些章节标题做工具格式转换。第 4 步内容：CONTRIBUTING.md:269-273 要求至少 2–3 个代码或模板示例、可度量的成功指标（官方例子是「3G 下页面加载小于 3 秒」「10,000+ combined karma」），并在真实场景里测试迭代。第 5 步校验：本地跑 ./scripts/lint-agents.sh 你的文件路径，只检查该文件；不带参数则默认全量扫描 11 个部门目录 149 个文件，实测 0 error / 55 warning，warning 全部是 Identity、Core Mission、Critical Rules 三个推荐章节缺失——所以新文件出现 warning 不奇怪，lint 也只查格式，内容可读性与指标是否可度量只能靠自己。第 6 步提交：一 PR 一文件，分支 add-agent-name，commit 用 Add [Agent Name] specialist，PR 标题 Add [Agent Name] - [Category]（CONTRIBUTING.md:275-286）。现场演示可以直接敲这几条命令：git checkout -b add-agent-name、写好文件、./scripts/lint-agents.sh design/design-your-agent.md、再 commit 和 push。文件跑通 lint 只是闭环前半段，下一页把它送进 convert → install。
---
- 目录：常规 <division>/<division>-<slug>.md（如 testing/testing-accessibility-auditor.md）；game-development 按引擎分子目录
- frontmatter：规范要求 name/description/color/emoji/vibe，services 可选；lint 只硬查 name/description/color，值带冒号要加引号
- 两段式正文：Persona = Identity & Memory / Communication Style / Critical Rules；Operations = Core Mission / Deliverables / Workflow / Metrics / Capabilities
- 内容：2–3 个代码/模板示例 + 可度量指标（如 3G 下 <3 秒），真实场景迭代（CONTRIBUTING.md:269-273、189-193）
- 校验：./scripts/lint-agents.sh <file>；默认全量扫 11 个部门 149 个文件，实测 0 个错误 / 55 条警告；缺推荐章节只告警
- 提交：每个 PR 只改 1 个 .md；分支 add-agent-name，commit "Add [Agent Name] specialist"，PR 标题 "Add [Agent Name] - [Category]"（CONTRIBUTING.md:275-286）
