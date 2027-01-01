# 0001: 自学型深度 deck 采用 claim-first 标题与 5 章结构

- **Date:** 2026-12-21
- **Status:** accepted

## Context

受众是演讲者本人，用于 2 小时深度学习 `agency-agents` 仓库（105 分钟正文 + 15 分钟回顾/自测，≤60 页）。原 Q4 接受过一套对外推广语气的 takeaway/行动，在第 2 轮 Q1 已校准为学习目标：学完能讲清仓库设计，并能独立走通 新增 agent → lint → convert → install。版式约束为低密度页 ≤10%（含目录 1 页 + 每章 1 页 divider）。

## Decision

- deck 定位为纯自学 digest，正文中文，每页 speaker notes 当讲稿。
- 每页标题采用 claim-first：写成一句可验证主张，而不是主题标签。
- 内容按 5 章组织（第 3 轮 Q4 确认）：1 总览与仓库地图；2 agent 文件解剖与规范；3 分发流水线；4 质量门槛与贡献流程；5 业务解读与案例（含 3 个 agent × 2 页）。1 页目录 + 5 页 section divider 共 6 页，占 60 页上限的 10%。
- 关键 claim 必须带仓库来源路径；允许在 `.scratch/` 真实运行脚本取产物作证据。

## Consequences

- 标题本身承载结论，目录页不能替代内容页的信息密度。
- 60 页预算下，每个主题都要压缩为可验证的机制/数据/对比，不能写提纲。
- 后续 `/to-deck-spec` 和 `/build-deck` 的 claim-first 验收以本 ADR 为前提。
- speaker notes 质量成为完成标准的一部分。

## Alternatives considered

- **topic-first 提纲式 deck**：便于覆盖全仓库，但页面信息密度低，不能检验是否真正理解，未选。
- **对外推广 pitch deck**：15 分钟、少页数、营销语气，不符合"2 小时深度学习"的受众与目标，未选。
