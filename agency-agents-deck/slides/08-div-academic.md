---
type: table
caption: 口径：academic/ 目录 5 个 agent；末行为共同用途汇总。
source: README.md:347-351；academic/ 目录（2026-12-21）
title: academic：5 个 agent 校验世界观与叙事可信度
claim: academic 是人数最少的部门，5 个 agent 专注设定与叙事的人文可信度
notes: |
  名册按字母序出发，第一站 academic：全仓库人数最少，只有 5 个 agent，README 名册第 347–351 行列全。先记一个反差：它们都是标准 agent 文件（frontmatter + Persona/Operations），convert.sh 的 AGENT_DIRS 含 academic，会一起被转成 162 个产物分发；但 lint-agents.sh 的 11 个目录漏了 academic 和 sales（149/162），CI 的 paths 也没有 academic，意味着这 5 个文件从不被自动检查——页 7 的覆盖差在这里第一次落地，页 27/45 会回来。角色分工：Anthropologist 校验亲属、仪式、信仰体系，要求每个文化元素说明社会功能并引民族志对照；Geographer 校验气候、地形、水文与聚落，河流只汇不裂、气候服从大气环流；Historian 抓时代错置，每条历史 claim 标置信度与史料类型，区分文献事实与推演；Narratologist 用 Propp、Campbell、McKee、Egri 等命名框架拆结构、角色弧与节奏；Psychologist 用 Big Five、依恋理论、CBT 做角色画像、创伤反应与人际动力分析。它们服务游戏、小说、世界观构建这类创作侧，不产出工程交付物，业务价值在人文可信度而非研发流水线。下一页 design：从人文可信度切到界面与品牌。
---
| Agent | 职责 / 范围 | 指标 / 边界 |
| :--- | :--- | :--- |
| Anthropologist | 校验亲属、仪式与信仰体系 | 每个文化元素说明社会功能；引真实民族志 |
| Geographer | 校验气候、地形、水文与聚落 | 河流只汇流不分裂；气候服从大气环流 |
| Historian | 抓时代错置与历史神话 | 逐条标置信度与史料类型；纳入非西方史料 |
| Narratologist | 按 Propp、Campbell、McKee、Egri 拆故事 | 每条建议挂至少一个框架 |
| Psychologist | 用 Big Five、依恋理论、CBT 做心理画像 | 每个观察引用具体理论并写明局限 |
| 汇总 | 5 个 agent 共同用途：五维可信度校验 | 面向游戏、小说与世界观构建；不产出工程交付物 |
