---
type: quote
quote: "The fastest path to a merged PR is one markdown file — a new or improved agent. That's the sweet spot."
attribution: CONTRIBUTING.md:246 · Pull Request Process
title: 每个 PR 只改一个 .md 最快合入；越界改动先讨论
claim: 贡献指南把「一 PR 一文件」写成最快路径，并对越界改动分级处理
notes: |
  这一页讲贡献流程里第一道、最日常的门槛：PR 该开多大。CONTRIBUTING.md 第 246 行写得很直白——最快合入的路径是一个 markdown 文件，即新增或改进单个 agent，原文称之为 the sweet spot；第 248 行说超出这个范围就按下面规则分流。指南把贡献行为分三档：第一档 Always welcome（250-253 行），直接开 PR 即可，包括新增一个单 .md 的 agent、改进现有 agent 的 content/examples/personality、修 typo 或澄清文档。第二档 Start a Discussion first（255-261 行），适合四类改动：新工具/构建系统/CI workflow、架构改动（新目录、新脚本、site generator）、跨多文件改动、新 integration 格式或平台；先讨论是为了在写代码前对齐方案，第 261 行说这省的是贡献者自己的时间。第三档 Things we'll always close（263-265 行），两类 PR 必关：一是提交生成产物，包括 _site/、编译资产、转换后的 agent 文件，指南明确 users run convert.sh locally 且产物全部 gitignore——正好呼应第 30 页「integrations/ 不手工编辑、不入库」；二是未经讨论就批量修改现有 agent，哪怕只是好意的格式化，也会给其他贡献者制造 merge conflict。为什么这样分级：仓库核心价值是 162 个 agent 的内容密度，小 PR 让评审能逐条看内容质量，也把合并冲突控制在单个文件内。对照你将来提 PR 的实操预期：一次改一个 agent，别一次提 60 个文件——那属于「批量改」，先开 Discussion。下一页看一个合格的新增 PR 具体长什么样。
---
