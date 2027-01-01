---
type: closing
title: "15 分钟自测：\n4 个回答 + 1 个瑕疵 + 1 条命令"
claim: 能复述 4 件事、说出 1 个瑕疵与 1 条可复现命令，就具备独立走通新增 → lint → convert → install 的把握
notes: |
  这是收尾的 15 分钟自测，不引入新事实，只检验前面章节是否真的能复述和复现。先给自己一个完整答案：一个 Markdown 仓库靠格式（frontmatter + Persona/Operations）、流水线（convert 10 种 / install 12 种）、质量门槛（PR 粒度 + CI 增量 lint + 设计原则），变成 11+ 种工具里的 162 个专家。然后留 15 分钟，围绕页面上的 4 件事逐个复述，每个问题约 2–3 分钟：① 13 个部门与 162 个 agent：说出部门划分口径和 162 的校验方式，并能区分 README 11 种工具、convert.sh 10 个转换目标、install.sh 12 种工具这三个口径；② agent 文件两段式规范：frontmatter（name/description/color/emoji/vibe，可选 services）加 Persona（Identity & Memory / Communication Style / Critical Rules）与 Operations（Core Mission / Technical Deliverables / Workflow Process / Success Metrics / Advanced Capabilities）；③ convert 10 种 / install 12 种的分工与格式差异：convert.sh 把 13 个部门源文件转成各工具格式产物（Cursor .mdc、Claude Code/Copilot 原生 .md 等），install.sh 把 integrations/ 产物复制到 12 种工具配置目录；④ 3 个业务 agent 的场景与指标：Agents Orchestrator（Phase 1–4、Dev↔QA 循环与重试）、Deal Strategist（MEDDPICC /40、Deal Verdict）、Accessibility Auditor（WCAG 2.2 AA、自动扫描仅覆盖约 30%）。四题复述完后，再自己说出 1 个已知瑕疵：specialized/zk-steward.md 的 description 含未加引号冒号、严格 YAML 解析失败（convert.sh 的 awk 提取仍能处理），或 lint-agents.sh 默认只扫 11 个目录 149 个文件、漏掉 academic 5 + sales 8 共 13 个（CI 的 paths 也漏 academic）。最后复述 1 条可复现命令，例如 ./scripts/lint-agents.sh 或 ./scripts/convert.sh --tool cursor --out /tmp/cursor-test。四题都能讲清、并能给出 1 个瑕疵与 1 条可复现命令，说明已具备独立走通 新增 → lint → convert → install 的能力；若某题卡壳，按章节回到对应页面：地图看第 1 章、格式看第 2 章、流水线看第 3 章、门槛看第 4 章、业务与实操看第 5 章。最后回到开头的三个问题——现在你应该能不看笔记回答：11+ 是 11/10/12 三个口径；一份 .md 靠 frontmatter 模板和固定章节进入工具；lint PASSED 之外，还有 13 个文件需要你显式补扫。下一步，就是去仓库里新增你的第一个 agent。
---

答案：格式、流水线、质量门槛，让 162 个 agent .md 走进 11+ 种工具。
自测 4 件事：① 13 个部门 / 162 个 agent（README 11 种｜convert 10 种｜install 12 种）
② 两段式规范 ③ convert/install 分工 ④ 3 个业务 agent
加码：1 个瑕疵（zk-steward YAML / lint 漏 13 个）+ 1 条命令：./scripts/lint-agents.sh
