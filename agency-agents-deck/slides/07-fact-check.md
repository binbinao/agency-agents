---
type: table
title: 仓库自述有 3 处口径差，读仓库要以源文件为准
claim: README/AGENTS 自述与脚本实测不一致：agent 140+→162 个、工具 11 种→install 12 种/convert 10 种、lint 149→162
caption: 自述 = 文档描述或脚本默认清单；实测 = 2026-12-21 扫描 + 运行脚本；口径见 ADR 0002
source: AGENTS.md:7；README.md:515-527；scripts/install.sh:105；scripts/convert.sh:65-68；scripts/lint-agents.sh:13-25
notes: |
  这一页是全 deck 的「读仓库方法」：不要把 README 或 AGENTS 的自述直接当事实，关键数字要回到源文件或实测。三处口径差：① agent 数：AGENTS.md 开头写「140+ 个、12 个部门」，但 13 个部门目录里带 frontmatter 的 agent 文件实测 162 个，README 名册唯一链接与实际文件集合比较 162 = 162，140+ 和 12 个部门都是旧口径；② 工具数：README「Supported Tools」列 11 种，scripts/install.sh:105 的 ALL_TOOLS 有 12 种（多 omp），scripts/convert.sh 只对 10 种做格式转换（Claude Code 与 GitHub Copilot 原生读 .md，不需要转换），所以概括写「11+ 种工具」，不写无口径的 11 或 12；③ lint 覆盖：scripts/lint-agents.sh:13-25 的 AGENT_DIRS 只列 11 个目录，缺 academic 和 sales，实跑 149 files、0 error、55 warning，而实际 162 个 agent 中有 13 个（academic 5 + sales 8）从未被默认 lint 扫到。请记住这个习惯：之后每页的关键数字都带源文件路径或实测方式，口语里「仓库说……」不算证据；三组数字的固定口径见 ADR 0002。带着这套证据标准，我们从第 8 页开始按 README 名册顺序过 13 个部门，每个部门只记「一个定位 + 几个代表 + 一个钩子」。
---
| 项目 | 自述 | 实测 | 证据 |
| :--- | :--- | :--- | :--- |
| agent 数 | AGENTS 称 140+ | 162 个 / 13 个部门；名册 162=162 | AGENTS.md:7；README 名册；frontmatter 扫描 |
| 工具数 | README 列 11 种 | install 12 种（多 omp）；convert 10 种转换 | README.md:515-527；install.sh:105；convert.sh:65-68 |
| lint 覆盖 | 脚本默认扫 11 个目录 | 实跑 149 文件；实际 162，漏 13 个 | lint-agents.sh:13-25；漏 academic 5 + sales 8 |
