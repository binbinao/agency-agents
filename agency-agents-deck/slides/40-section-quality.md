---
type: section
title: 04 质量门槛与贡献流程
subtitle: "本章问题：什么能合入、什么被拦下、什么被漏掉？\n上一站：流水线 → 这一站：PR 门口"
claim: 能否合入首先由 PR 粒度决定（一 PR 一文件），PR 模板要求动机与测试证据，而自动化只对本次改动的 agent 做增量 lint——什么能被合入、什么被拦下、什么被漏掉，分属三个不同的关口
notes: |
  第 4 章开场（30 秒）：上一章你跟着一份 .md 走完了 convert → install，产物能生成、能装进工具目录。但什么能被合入？什么被拦下？什么会被漏掉？这一章站到 PR 门口，看三道关口。先看「能被合入」：CONTRIBUTING 把「一 PR 一文件」写成最快合并路径，越界改动分级处理（新工具/批量改先开 Discussion，生成产物与未讨论批量重写直接关闭，页 41）；新增 agent 有 6 步标准路径，PR 模板用 Checklist 要求动机、模板示例与真实场景测试证据（页 42）。再看「能被拦下」：GitHub Action 只在 PR 命中 12 个部门路径时，对 git diff 出的 changed files 跑 lint-agents.sh（页 43）；而 lint 只有 frontmatter 起始与必填字段两条是 ERROR，55 条 warning 全是推荐章节缺失（页 44）。最后看「会被漏掉」：默认全量 lint 只扫 11 个部门 149 个文件，academic 5 + sales 8 共 13 个 agent 不在扫描范围（页 45）；CONTRIBUTING 的 5 条设计原则与「避免」清单负责内容质量，但不被脚本强制执行（页 46）；新增部门或工具要同步改 convert.sh、lint-agents.sh、CI paths、install.sh 多处清单，规范漂移正是盲区来源（页 47）。记住：本地 lint 与 CI 结果口径不同，0 error 不等于全部合格。本章 7 页，约 14 分钟，到第 47 页结束。
---
