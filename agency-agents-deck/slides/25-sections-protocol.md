---
type: two_column
caption: 口径：scripts/convert.sh:252-341 的 convert_openclaw 逐行解析 ## 标题；### 不触发切分。
source: scripts/convert.sh:252-341；CONTRIBUTING.md:153-174；实测 --tool openclaw（162 个目录）
title: 章节标题是解析协议：OpenClaw 按关键词拆 SOUL.md 与 AGENTS.md
claim: "convert_openclaw 逐行匹配 ## 标题关键词，把正文分流到 SOUL.md 与 AGENTS.md，未匹配章节默认落入 AGENTS.md"
notes: |
  这一页解释「格式即协议」：convert.sh 并不是把 agent 正文原样复制给 OpenClaw，而是解析它的章节标题。看 scripts/convert.sh:252-341 的 convert_openclaw：逐行读正文，遇到以 "## " 开头的行就先 flush 上一节，再把标题转小写做子串匹配——命中 identity、communication、style、critical.rule、rules.you.must.follow 任意一个就设 current_target=soul，否则设 current_target=agents（272 行初始值也是 agents，所以第一个 ## 之前的内容也默认进 AGENTS.md）；每个节连同 ## 标题行一起累积，最后分别写进 SOUL.md（315-318 行）和 AGENTS.md（320-323 行），IDENTITY.md 则来自 frontmatter 的 emoji 与 vibe。容易讲错的两点：memory 不单独匹配，靠 Identity & Memory 里的 identity 命中；### 不触发切分。继续追代码：CONTRIBUTING.md:153-174 说不需要特殊格式，却要求 Persona（identity/communication/rules）与 Operations（mission/deliverables/workflow/metrics）分组，并明说 convert.sh 用这些标题拆分——这就是贡献模板坚持两段式分组的原因：写作约定，实际是下游解析器的接口。副作用很直接：改一个 ## 标题就会改变转换结果，例如把 "## Communication Style" 改成 "## Collaboration"，整节会从 SOUL.md 消失进 AGENTS.md；把 "## Coding Style" 写进 Operations，它会被吸进 SOUL.md；另外 ### 不触发切分，SOUL/AGENTS 内部按原文出现顺序拼接而非按分组重排。实测 ./scripts/convert.sh --tool openclaw 产出 162 个 <slug>/{SOUL.md, AGENTS.md, IDENTITY.md}，每个 agent 都被这套标题规则解析过一遍。下一页给这套协议打分：lint 会拦什么、只警告什么？
---
## 匹配规则（convert_openclaw）
- SOUL.md：标题含 identity、communication、style、critical.rule、rules.you.must.follow 即命中；memory 不单独匹配，靠 Identity & Memory 里的 identity（292-300）
- AGENTS.md：mission、deliverables、workflow、metrics、advanced 等其余章节全进；第一个 ## 之前的正文也归默认桶（272, 299, 320-323）
- 未匹配默认 agents：current_target 初值即 agents，不命中关键词就走 else；Role Definition 等非模板章节同样落 AGENTS.md

## 约定与副作用
- CONTRIBUTING.md:153-174 说无特殊格式，却要求 Persona 与 Operations 分组，并承认 convert.sh 用这些标题自动拆分工具格式
- 副作用：改标题即改结果——Stakeholder Communication 因含 communication 整节进 SOUL；### 不触发切分，组内按原文顺序拼接
- 证据：scripts/convert.sh:252-341；实测 --tool openclaw 转出 162 个目录，每个含 SOUL.md、AGENTS.md、IDENTITY.md 三件套
