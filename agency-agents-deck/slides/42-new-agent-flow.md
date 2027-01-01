---
type: image
image: assets/pr-gate-flow.png
alt: 新增 agent 的 6 步与 PR 门禁：选目录（路径模板 <division>/<division>-<slug>.md）、写 frontmatter 与两段式正文、提供 2–3 个示例与可度量指标、真实场景测试、运行 lint-agents.sh、每个 PR 只改一个文件提交；PR 模板要求动机/信息/Checklist，CI 只 lint 本次 PR 改到的文件
caption: "口径：6 步路径 + PR 门禁；路径模板 <division>/<division>-<slug>.md；CI 只查本次改动。\n来源：CONTRIBUTING.md:29-49；PULL_REQUEST_TEMPLATE.md"
title: 新增 agent 的 6 步标准路径与 PR 模板证据
claim: 仓库用「模板 + 示例 + 指标 + PR 证据」四件事验收一个 agent
notes: |
  这一页把新增 agent 的完整路径串起来，也回答「什么算合格贡献」。第 1 步，fork 后在 13 个 division 目录中选一个；CONTRIBUTING.md:29-49 的分类清单只手写了 11 个目录，漏了后来加的 academic 和 sales，实际目录以仓库顶层为准；想开新分类先开 GitHub Discussion（CONTRIBUTING.md:255-261），因为新目录要同步改 convert.sh、lint-agents.sh 和 CI paths 三处清单（详见第 47 页）。第 2 步，照 CONTRIBUTING.md:89-119 的模板写 frontmatter 和正文：frontmatter 至少 name/description/color，规范还要求 emoji/vibe，可选 services；正文按两段式组织约 8 个章节——Persona 组放 Identity & Memory、Communication Style、Critical Rules，Operations 组放 Core Mission、Technical Deliverables、Workflow Process、Success Metrics、Advanced Capabilities，因为 convert.sh 依赖这些章节标题做拆分（CONTRIBUTING.md:146-168）。第 3 步，交付物给足：至少 2–3 个代码/模板示例，加可度量的成功指标，例如「3G 下页面加载 <3 秒」（CONTRIBUTING.md:267-273、189-193）。第 4 步，在真实场景里用过并迭代，不要交未经验证的理论方案。第 5 步，分支名用 add-agent-name，commit 用 Add [Agent Name] specialist，push 后开 PR，标题格式 Add [Agent Name] - [Category]（CONTRIBUTING.md:275-286）。第 6 步，PR 正文按 .github/PULL_REQUEST_TEMPLATE.md 填：What does this PR do?、Agent Information（Agent Name/Category/Specialty）、Checklist 五项——遵循模板、含 name/description/color frontmatter、有具体代码/模板示例、真实场景测试过、校对无误；CONTRIBUTING.md:295-317 的 PR Template 块另有一个四段版本，多了 Motivation 与 Testing 两节和 7 项 Checklist。重点：这份 Checklist 就是审稿人的检查表，逐项勾选等于提前自检；这些条目恰好对应第 46 页的五条设计原则——强人设、明确交付物、可度量指标、既成工作流、真实测试。PR 审核流程是社区评审、迭代、维护者批准、合并（CONTRIBUTING.md:288-293）。下一页看自动化如何接手：CI 只查你改到的文件。
---
