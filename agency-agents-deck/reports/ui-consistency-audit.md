# UI Finish-Gate 一致性审计与优化方案

- **审计对象**：`/Users/duobinji/Documents/GitHub/agency-agents-worktrees/ui-redesign/agency-agents-deck`（下称 `R`）
- **审计范围**：60 页 slide 源文件（`R/slides/01-title.md` … `60-closing.md`）、`theme.yaml`、`deck.yaml`、`DESIGN.md`、`docs/visual-system-redesign.md`、11 张 `R/assets/*.png`、60 张 `R/dist/png/slide-*.png`，并与 `agency-agents-deck/BRIEF.md`、`GLOSSARY.md`、`.scratch/agency-agents/spec.md`、`repo-facts.md` 对照；只读审计，不改动任何 slide、theme、dist 产物。
- **检查方式**：60 张 PNG 全量接触表浏览 + 高风险页原尺寸目检；13 张部门名册页逐页对照；11 张图示逐张查看；扫描全部 slide frontmatter/body；解包 `dist/agency-agents-deck.pptx` 核对 speaker notes 实际导出文本。
- **日期**：2026-12-21

---

## 1. Product / Deck Lens

这是一个**单人自学的 120 分钟仓库导览**，不是演讲提案，也不是产品官网。读者打开任意一页时，第一件事是**定位“这一页在五章路线中的位置 + 这一页要我记住的一个 claim”**，第二件事是**沿 13 个部门名册建立可比较的心智地图**，第三件事是**回到仓库源文件核对数字和路径**。最高频工作流不是“看漂亮图表”，而是**翻页对照、回查、复述、按命令复现**：先横向快速翻完 8–20 页比较 13 个部门，再在 21–39 页沿着文件 → 章节 → 转换 → 安装的链路核对，最后在 49–59 页把三个业务 agent、nexus 案例和实操命令连成可复述的闭环。

因此本 deck 的 finish gate 不只看单页是否干净，更看三件事：**同一语义族是否有同一副骨架**（13 个名册页、3 个业务角色页、15 个表格页、11 个图示页）、**同一事实是否有同一套单位与措辞**（162 个 / 12 种 / 55 条等）、**同一 claim 是否有同一种可回查的出处格式**。版式上它已经摆脱了“纯文本墙”，但仍偏“每页各自发挥”：页面像 60 个分别打磨的单品，尚未完全成为一套可导航的仓库界面系统。设计上应保留现有的白底、靛蓝主强调、3000×1074 图示与 claim-first 标题，不需要推倒重来；需要的是**收敛规则、统一页面原型、修复会破坏自学事实链的缺陷**。

---

## 2. Decision

**HOLD（暂不放行）**

理由：不是审美不够，而是存在 **1 个 P0 内容损坏 + 多组 P1 结构/事实一致性缺口**：

1. **P0**：第 25、31、32 页的 speaker notes 因 YAML plain scalar 中出现 ` ## ` / ` #RRGGBB` 被当成注释，导出的 PPTX 实际只保留了原稿的 **29% / 70% / 10%**（302/1029、549/783、94/922 字符）；第 25 页 `claim` 也被截断到 21/77 字符。作为“self-study digest”，讲稿丢失是阻断级问题。
2. **P1**：13 个部门名册页使用 **5 种页面原型、4 套字段口径、5 种标题模板**；3 个业务 agent 的首屏（49/51/53）分别用 image / bullets / big_number，且 53 页缺失“场景/边界/触发”可见字段；26 与 44 两页重复讲同一条 lint 结论；图表/图片/表格/双栏/要点页的 caption/source 规范分裂为 5 套。
3. **P1**：单位与术语漂移（“162 产物/12 工具/7 并行/8 agents” vs “162 个/12 种/7 个/8 个 agent”；“警告/warning/WARN”混用）；MEDDPICC 在 16 页 notes 写“0–5 分”，在 51/52/55 页写“1–5 分”；29/30 页 claim 对“install 读取产物分发 12 工具”的表述与 37/39 页“Claude Code、Copilot 直接复制源 .md”矛盾。

**PASS 需要满足的条件**（详见 §9）：P0 清零；13 个名册页共用同一骨架与标题公式；3 个业务角色页字段对齐；全 deck 单位/术语表落地；caption/source 模板统一；事实矛盾与重复页处理完毕；重新导出后 notes 与源文件逐页字符级核对一致。

---

## 3. Comparable Reference Patterns（参照，不是硬性要求）

| 参照系统 | 模式 | 对本 deck 的转译 |
| --- | --- | --- |
| Stripe / GitHub 的架构文档 | 每个图族固定“标题 kicker + 主体图 + 底部 legend/source”，图内文字与正文共用一套术语 | 保留现有 11 张图的 kicker 系统；把图内单位、legend、source 也纳入同一套术语表 |
| 技术会议 deck 的章节族 | 同一 section 内同类页面复用同一标题公式；标题长度控制在两行内且不切断语义词 | 13 个名册页共用一个标题公式；长标题宁可换动词/删修饰，不在“测试”“判断”中间断行 |
| 教材 / 手册的页脚 | 每页都有固定的“读法 caption + 来源 source”位置，正文引用与页脚引用不混 | 表格、图表、图片、双栏、要点统一页脚组件；正文内只用短引用，首次出现给全路径 |

---

## 4. Evidence Table（按严重度）

> `R` = `/Users/duobinji/Documents/GitHub/agency-agents-worktrees/ui-redesign/agency-agents-deck`。  
> PNG 证据均为 `R/dist/png/slide-XX.png`。严重度：P0 阻断交付；P1 必须修正的一致性问题；P2 可选打磨。

| 严重度 | 页码 | 观察到的证据 | 为什么伤害自学读者 |
| --- | --- | --- | --- |
| **P0** | 25, 31, 32 | `R/slides/25-sections-protocol.md:5`、`31-convert-targets-a.md:6`、`32-convert-targets-b.md:7` 使用单行 plain YAML `notes:`；文本含 ` ## ` 或 ` #RRGGBB`。导出 `R/dist/agency-agents-deck.pptx` 的 `notesSlide25/31/32.xml` 实际字符数 **302/1029、549/783、94/922**；第 25 页 `claim`（`25:4`）被截为 21/77 字符（停在“第一个”前）。 | 这三页恰好是“章节标题解析协议 / 6 个单文件目标 / 4 个聚合目标”的关键讲稿；读者翻到 notes 只看到半句话，无法完成自学闭环。 |
| **P1** | 08–20 | 13 个名册页类型分布：bullets 2（08/12）、two_column 4（09/14/18/20）、table 5（10/13/15/17/19）、image 2（11/16）。字段从“角色/职责/关键要求”“Agent/技术栈 / 焦点/关键要求”到“Agent/负责/指标 / 规则”各不相同；标题 5 套公式（见 §5）。 | 读者横向比较 13 个部门时，每翻一页都要重新找“数量、代表角色、指标、边界、来源”放在哪；名册的“可比较性”被版式差异抵消。 |
| **P1** | 09, 10, 12, 13, 18, 20 | “一实体一行”规则破裂：`13-div-paid-media.md:16` 用一行 `Auditor + Tracking` 代表 2 个 agent（7 agents 只有 6 行）；`20-div-testing.md:15` 最后一条 bullet 同时塞入 Test Results Analyzer / Tool Evaluator / Workflow Optimizer；`10:16` 用“其余 21 个”一整行；`09:15` 用“另 3 个”一条 bullet；`12:11` 末尾附“其余 8 个”；`18:15` 末尾附“其余 22 个”。 | 读者无法把 7 个/8 个/26 个角色与页面条目一一对应；想自测“说出这个部门有哪些角色”时，最后一条同时是角色又是汇总，记忆锚点不稳定。 |
| **P1** | 29, 30 vs 37, 39 | `29-section-pipeline.md:5` 写“convert.sh 只把 162 个 agent 转成 integrations/ 产物，install.sh 才把它们分发进 12 种工具”；`30-convert-vs-install.md:7` 写“install.sh 读取产物分发给 12 种工具”。但 `37-native-tools.md:4-5` 明确 Claude Code / Copilot 免转换、install 直接复制源 `.md`；`39-install-targets.md:11` 表写“前 2 种拷源 .md，其余拷 integrations/”。 | 同一 pipeline 在章节入口与细节页给出不同事实，读者按 29/30 的表述会误以为 12 种工具都消费 integrations/ 产物，后文再纠偏会产生“到底哪个对”的不信任。 |
| **P1** | 08–20 | 来源/页脚割裂：10/13/15/17/19 有 `caption` + `source`；08/09/12/14/18/20 无 caption 无 source，且除 09 notes 外页面正文无可见来源；11/16 有 caption 但无 `来源：` 也无 `source` 字段。 | 同为“部门名册”，一半 pages 可当场核对来源，一半只能翻 notes；读者无法用同一种方式判断“这个数字/角色来自哪里”。 |
| **P1** | 02, 30, 45, 47, 56, 59, 60 | 单位与量词省略/漂移：`30:5` “分发 12 工具”；`47:5` “规范 5 字段 vs lint 3 个；services 1/162”；`56:5` “8 agents”“8 服务架构”；`59:5` “162 产物，--parallel 7 并行”；`60:9` “13 部门 / 162 agents（README 11｜convert 10｜install 12）”；`02:15` “3 agents × 2 页”；而 01/04/06 等用“162 个 agent”“13 个部门”“12 种工具”。 | 读者在口头复述和做笔记时会复制不同口径；尤其 “162 产物 / 7 并行 / README 11” 容易被误记成裸数字，与 decks 自己立下的“数字要带口径”原则冲突。 |
| **P1** | 16 vs 51, 52, 55 | MEDDPICC 分值区间矛盾：`16-div-sales.md:8` notes 写“八要素各 0–5 分”；`51-deal-role.md:8`、`52-deal-deliverables.md:8`、`55-agent-compare.md:12` 写“1–5 分 / 满分 /40”；仓库源文件 `sales/sales-deal-strategist.md:115` 为 `[X/40] (5-point scale per element)`，8×5=40。 | 若按 0–5 计，8 项满分可能是 40 但会出现 0 分档，与源文件 5-point scale 不一致；读者复习时会直接记错评分规则。 |
| **P1** | 41 | `41-pr-granularity.md:5` 标题“一 PR 一 .md 最快合入，越界改动先讨论”在 `slide-41.png` 大字号渲染为“— PR — .md 最快合入…”，两个“一”与空格组合被读成破折号。 | 标题的第一眼被误读成“PR — .md”，claim-first 标题失效；这是纯排版造成的可读性 bug。 |
| **P1** | 16, 20, 23, 42, 53 | 标题自动换行产生孤字/断词：`16`（`slide-16.png`）第二行仅“阶段”2 字；`20`（`slide-20.png`）第二行仅“判断”2 字；`23`（`slide-23.png`）第二行仅“少数派”3 字；`42`（`slide-42.png`）把“测试”拆成“测 / 试”跨行；`53`（`slide-53.png`）第一行以全角逗号“，”收尾。 | 标题本应是一句可复述 claim；孤字和断词让标题在投影/PDF 缩略图中失去节奏，也让读者第一眼抓不到关键词。 |
| **P1** | 13, 20 | `13-div-paid-media.md:9` 表头是“角色 / 范围 / 关键细节”，`15/17/19` 是“Agent / …”，`10` 是“角色 / 职责 / 关键要求”；`13:16` 合并 `Auditor + Tracking`；`20:14` 使用 ASCII 直引号 `"零问题"`，其余中文正文用「」/“”。 | 表格家族没有统一列语义，读者无法用同一套问题读表（“这个角色范围是什么、指标是什么、边界是什么”）；中英文标点混用增加“拼贴感”。 |
| **P1** | 26 vs 44 | `26-lint-rules.md:3-6` 与 `44-lint-levels.md:7-10` 几乎重复同一 claim：4 条规则、仅前两条 ERROR、55 条 warning 全部来自推荐章节缺失（16/18/21）；26 用 table，44 用 bar chart。 | 60 页里有一页在重复上一页结论；读者会怀疑“这两页有什么区别”，而真正需要展开的“lint 不检查内容质量 / 与 45 页补扫 65 warning 的关系”反而没有专门承载。 |
| **P1** | 49, 51, 53 | 三个业务 agent 首屏对应同一 brief 字段（定位 / 适用场景≥3 / 边界 / 触发），但 49 是 image，51 是 bullets（6 条字段齐全），53 是 big_number + 一行技术说明；`53-a11y-role.md:9` 页面可见内容只有 30/70、WCAG/POUR 和引用条款，**没有“适用场景 / 不适用边界 / 如何触发”**（notes 有，页面没有）。 | 读者按“3 agents × 2 页”学习时，第三个 agent 的第一页无法与 Orchestrator/Deal Strategist 对齐，自测字段缺失；也违反 BRIEF 对每个业务 agent 第一页的内容要求。 |
| **P1** | 27 vs 57 | 仅有的两页 `statement`：`slide-27.png` 标题为正常字距、正文偏左块；`slide-57.png` 标题与正文都有明显宽字距、居中对齐。`27` 标题 28 字符，`57` 标题 23 字符，但两者视觉上不像同一组件。 | 低密度页本应形成“停下来”的呼吸节奏；两页风格不一致时，读者感知不到这是一个有意设计的页面族，而像两次临时套版。 |
| **P1** | 全 deck / 文档 | 低密度页预算与 BRIEF 冲突：BRIEF 约束“低密度页（section/statement/quote/big_number）合计 ≤10%”；实际 section 5 + statement 2 + quote 2 + big_number 2 = **11/60 = 18.3%**（加 title/closing 为 13/60 = 21.7%）。`DESIGN.md` 只统计“低密度内容页 6/60 + 结构页 13/60”，未解释为何新增 6 页低密度内容。 | 自学 deck 的密度被稀释；更严重的是文档规则与实际页型不一致，后续维护者不知道该信 BRIEF 还是 DESIGN.md。 |
| **P1** | 44 | `44-lint-levels.md:6` `y_label: 缺失文件数`，`unit: 条`，但数据 16/18/21 是警告条数，同页表头（`:13`）写“缺失警告数”；`slide-44.png` 图表 y 轴“缺失文件数（条）”与标题“55 条警告”语义打架。页脚 `· 来源：` 在行尾被拆开，`scripts/...` 孤悬下一行。 | 读者会把“缺失文件数”和“警告数”混为一谈；同页表和图对同一指标用了两个名字。 |
| **P1** | 58, 42 | `58-howto-add-agent.md:7` 写“常规为 division/division-slug.md”，`assets/pr-gate-flow.png`（42 页图示）同样写 `division/division-slug.md`；而 `11-div-game.md:5`、`58:5` notes 写 `<division>/<division>-<slug>.md`。 | “新增 agent”是最终行动目标；路径模板少一层占位符/角括号，读者照抄时容易误以为文件名只叫 `division-slug.md`。 |
| **P2** | 05, 11, 16, 22, 30, 35, 42, 47, 49, 56, 59 | 图示色彩语义与 DESIGN.md 的描述不完全一致：DESIGN 声称“靛蓝=手写源与主强调、青绿=生成产物/通过、琥珀=警告/边界、红=缺口/阻止”，实际青绿同时承担“Operations 分组”（22）、“生成产物”（30）、“项目级安装”（59）、“并行”（35 用浅绿）；琥珀同时用于“规范 vs lint 差异”（22）、“单文件/命名例外”（11/35）、“仓库记录 caveat”（56）。 | 色彩家族本身好看且统一，但颜色并不严格表意；读者若把颜色当图例，会得到不稳定语义。建议明确声明“图示分区色是分类色，只有红/琥珀承担风险语义”，或收敛颜色语义。 |
| **P2** | 02, 06, 38, 44 | 表格密度/换行不一致：`slide-02.png` 多个单元格用 `·` 分隔并出现 `· lint`、`· 实操` 单独掉行；`slide-38.png` 行高很大、路径列换行；`slide-06.png` caption 结尾“前 3 部门”缺“个”；`slide-44.png` footer 把 caption/source 挤成一行。 | 表格是证据页的主承载；同样的 16pt 表格，有的像证据卡，有的像拥挤的附录。 |
| **P2** | 24, 40, 50, 52, 54 | 计数记号与表头表达不统一：`24:8,15` 用“141/141”“150/146”“精确 83/83（广义 97/91）”解释为“次数/文件”，但其他页从未使用该记号；50/52/54 的右栏标题分别“质量机制 · 指标 · 人设”“指标 · 人设”“规则 · 指标 · 人设”，缺“交付物”等字段时未说明是刻意省略。 | 读者需要停下来解码“150/146”是次数还是文件数；两栏页的“字段篮子”不稳定，横向比较成本高。 |
| **P2** | 25, 31, 32, 33, 34, 36, 38, 43 | notes YAML 写法不统一：5 页（33/34/36/38/43）用 folded block `notes: >-`，1 页（24）用双引号，其余 plain scalar；长度从 94 到 1845 字符（修复截断后 32 页仍仅 94 字符，最短 vs 最长差 20 倍）。 | 源文件可维护性差；plain scalar 还直接导致 P0 截断。即使修复，讲稿长度/段落结构仍会让某些页“只有一句提示”、某些页“像小论文”。 |
| **P2** | 01, 02, 03, 04, 20, 60 | “专家”与“agent”口语/正式混用：01/02/03/04/60 出现“162 个专家”（GLOSSARY 允许封面/开场/throughline 口语），但 53 notes 也用“三合一专家”；body 的 `20:14` 用 ASCII `"零问题"`；`20:10` 用 `10x`，`52:14` 用 `2×`；`48:5`/`60:4` 有/无空格箭头并存（`新增→lint` vs `新增 → lint`）。 | 单个看都不影响理解，累积起来就是用户说的“格式一致性不太行”；尤其口语“专家”和正式“agent”在同一页周边反复切换。 |
| **P2** | 06, 23, 44 | 图表家族细节：三张图都正确带 `unit`/`x_label`/`y_label`，但 06 是累积折线、23/44 是柱状；06 的 x 轴标签旋转 45° 且 13 类较拥挤；截图 44 的 footer 断行不佳。 | 不构成阻断，但影响“数据证据”页的整齐度；可作为统一 chart footer 的附带收益。 |
| **P2** | 章节页 03/21/29/40/48 | 5 个 section divider 彼此一致（章节号+标题+两行 subtitle），但没有进度/章节地图；与内容页顶部的靛蓝短条、封面的左侧色带、60 页顶栏不是同一视觉体系。`03` 缺 `claim` 字段而 21/29/40/48 有。 | Section divider 是刻意低频页面，可接受更简；但当前更像默认模板留白，和“可导航仓库界面”的概念连接较弱。 |

---

## 5. 13 个部门名册页逐页对照（同一语义族，5 种骨架）

| 页 | 部门 | 类型 | 标题公式 | 可见字段 / 覆盖方式 | 可见来源 | 主要不一致点 |
| ---: | --- | --- | --- | --- | --- | --- |
| 08 | academic | bullets | `academic 仅 5 个 agent：校验…` | 5 agent + 共同用途 | 无 caption/source | 唯一用“仅”的标题；最后一条不是 agent 而是 summary |
| 09 | design | two_column | `design 8 个 agent 覆盖…` | 5 角色 + “另 3 个” + 指标 | 无 | 无来源；第 6 条同时是 3 个角色 |
| 10 | engineering | table | `从架构到固件：26 个 agent 覆盖…`（标题无部门名） | 角色/职责/关键要求；5 行 + 其余 21 | caption + source | 标题丢部门名；最后一行“其余 21 个”不是角色；列名“角色”与其他表“Agent”不同 |
| 11 | game-development | image | `game-development 是唯一按引擎分子目录的部门`（标题无数量） | 目录树 6 组计数 + 通用 5 角色 | 仅 caption，无 source 路径 | 同类中唯一不显示 20 的标题；caption 又重复 20 计数；缺来源 |
| 12 | marketing | bullets | `marketing 29 个 agent 是…最全的部门` | 6 代表 + “其余 8 个” | 无 | 无来源；最后一条附 8 个；标题 2 行末“全的部门”孤行 |
| 13 | paid-media | table | `paid-media 用 7 个 agent 覆盖…` | 角色/范围/关键细节；6 行覆盖 7 个 | caption + source | `Auditor + Tracking` 合行；表头“角色/范围/关键细节”与其他表不同 |
| 14 | product | two_column | `product 用 5 个 agent 串起…` | 5 角色 + 全周期串联 | 无 | 无来源；唯一把流程总结放最后的 2 栏页 |
| 15 | project-management | table | `project-management 用 6 个 agent 覆盖…` | Agent/职责/指标 / 场景；6 行 | caption + source | 表头“指标 / 场景”使用带空格斜杠，其他页不统一 |
| 16 | sales | image | `sales 用 8 个 agent 覆盖…` | 6 阶段 + 2 横切 | 仅 caption，无 source 路径 | 标题末“阶段”孤行；图示缺来源；caption 重复图示计数 |
| 17 | spatial-computing | table | `spatial-computing 6 个 agent 覆盖…` | Agent/技术栈 / 焦点/关键要求；6 行 | caption + source | 标题 2 行以“、”收尾；单元格“交互区”跨行；表头斜杠空格不统一 |
| 18 | specialized | two_column | `specialized 28 个 agent 分…` | 3 + 3 + “其余 22 个” | 无 | 无来源；最后一条同时承担第 6 角色与 22 个总结 |
| 19 | support | table | `support 不止客服：6 个 agent 管…` | Agent/负责/指标 / 规则；6 行 | caption + source | 唯一用“不止”转折；表头“负责”与其他表“职责”不同 |
| 20 | testing | two_column | `testing 的 8 个 agent 不写…` | 3 + 3（最后 bullet 实含 3 agent） | 无 | 无来源；最后 bullet 塞 3 个角色；ASCII 引号；标题末“判断”孤行 |

**结论**：这不是“每个部门内容形态不同，所以自然不同”的问题——8–20 中有 7 页是“6 个左右角色 + 3 个字段”的同构内容，完全可以使用同一表格/卡片骨架；只有 game-development（目录树）和 sales（阶段流）因为有真实结构差异而值得保留 image 原型。即使保留两种原型，也必须统一**标题公式、数量徽标、字段顺序、caption/source**。

---

## 6. Keep List（已经服务产品、不要动）

1. **核心视觉概念**：靛蓝短条 + 白底 + 深色标题 + 底部页脚的“仓库界面”语言已经成立；`theme.yaml` token 与对比度符合 DESIGN 记录（text 17.85:1、muted 7.58:1、accent 7.90:1），不要为了“更花”破坏它。
2. **图示基础系统**：11 张图示全部 3000×1074，左上英文 kicker（`REPO MAP` / `FILE ANATOMY` / `PIPELINE` / `FILE TREE` / `HANDS-ON` 等）+ 右上元信息 + 64px 内容边距，是一套可识别的家族，保留。
3. **60 页结构**：1 title + 1 TOC + 5 section + 52 内容/案例 + 1 closing 的骨架清晰；section divider 彼此一致，保留其低密度定位。
4. **quote 家族**：28/41 两页使用同一版式（左侧竖线 + 大字英文引文 + attribution），且只引仓库原文，是全 deck 最稳的低密度页面族，作为 statement/big_number 统一时的参考。
5. **表格/图表的基础可读性**：表头靛蓝白字、16pt、数字列右对齐（06/23/44）和图表单位/轴标题齐全；只需统一列名和 footer，不需要重做组件。
6. **讲稿口吻**（未被截断的页面）：第一人称自学语气、回指前页（“第 27 页会回来”）、在结尾给下一步动作，明显好于干巴巴的要点复述；保留这种声音，只统一源格式和长度。
7. **59 页终端面板**：唯一的深色终端视觉，是“可复现命令”这个内容类型的合理特例，保留（但 caption/source 要统一）。

---

## 7. Required Optimization Plan（按优先级）

### 7.1 P0：修复 speaker notes 截断并建立不可回归的导出检查

**动作**
1. 将 25/31/32 的 `notes:` 改为 block scalar **`notes: |`**，正文缩进 2 空格；包含 `##`、`#RRGGBB` 的内容不再被 YAML 当作注释。
2. 顺手把全 deck 的 `notes:` 统一为 `notes: |`（或统一为双引号 + 转义；推荐 block scalar，最少转义、最好 diff）。当前 33/34/36/38/43 用 `>-`，24 用 `"..."`，其余 plain scalar，本身就是风险面。
3. 25 页的 `claim:` 同样改为引号/block，避免 77→21 字符的截断。
4. 在 `deckkit build` 后增加**notes 完整性校验**：逐页比较 slide 源文件解析后的 notes 文本长度/内容 hash 与 `dist/agency-agents-deck.pptx` 中 `notesSlideN.xml` 的文本；任一页差异 >0 即失败。
5. 修复后重新渲染 60 张 PNG 和新的 PPTX/PDF；确认第 25/31/32 页讲稿恢复完整（目标长度分别 1029/783/922，允许换行归一化后的等价文本）。

**验收**：`grep -n 'notes:'` 不再出现含 ` ## ` 或 ` #` 的 plain scalar；PPTX 中 60 页 notes 与源文件逐页一致；25 页 claim 不再截断。

### 7.2 统一术语、单位、数字与符号表（写入 GLOSSARY / DESIGN，作者按表改写）

| 对象 | 统一写法 | 禁止/替换 |
| --- | --- | --- |
| agent 数量 | `162 个 agent` | `162 agents`、`162 份`、`162` 裸数字（表格数值列除外） |
| 部门数量 | `13 个部门`；表格/徽标可写 `13 部门` 但须有表头“部门数” | `13 division`、`13 目录` 混用 |
| 部门称呼 | 正文用“部门”；`division` 只出现在路径占位符 `<division>` / 代码名 `division/` 中 | 正文“13 个 division 目录” |
| 工具数 | `README 列 11 种`、`convert 10 种转换目标`、`install 12 种工具`；大标题可用 `11+ 种工具` | 裸 `12 工具`、`7 并行`、`README 11｜convert 10` 无单位 |
| 文件路径模板 | `<division>/<division>-<slug>.md`（game-development 例外：`<engine>/<slug>.md`） | `division/division-slug.md`（42 图示、58 bullet 需改） |
| 警告/错误 | 正文：`55 条警告`、`0 个错误`；引用脚本输出时才用 `0 error(s) / 55 warning(s)`；表头“缺失警告数” | `55 条 WARN` / `warning` / `error` 在中文句中混排 |
| MEDDPICC | `MEDDPICC 8 要素各 1–5 分，满分 /40`；具体分数 `28/40` | `0–5 分`（16 notes 修正） |
| 流程 token | 展示层 `Dev↔QA`；正文链路 `conv` 用 `→`；紧凑徽标可无空格，正文加空格 | `Dev-QA`（展示层）、`->`、`Dev↔QA` 与 `Dev-QA` 混用 |
| 箭头 | 正文 `新增 → lint → convert → install`；标题/徽标可 `新增→lint→convert→install`，但同一页只能一种 | 同一页有/无空格混用 |
| 乘号/倍数 | `2×`、`10×` | `10x` |
| 范围 | 行号/文件:line 用 ASCII hyphen：`convert.sh:53-170`；页码/数值范围用 en dash：`页 3–20`、`1–5 分`；日期 `2026-12-21` | 同一类型混用 `-` 与 `–`（当前 206 处 hyphen / 77 处 en dash） |
| 引号 | 中文正文用「」或“”；英文原文/代码用 ASCII `"` | 中文句中的 ASCII `"零问题"` |
| “专家” | 只保留在封面/开场/throughline/收尾，且首次出现后正文用 `agent` | 业务页 notes 的“三合一专家”等随手口语 |

### 7.3 标题模板（claim-first，但同一族必须同公式）

**通用硬规则**
- 标题目标长度：中文正文 ≤ 34 个全角字符（含英文按 0.5 计），最多 2 行；超过时先删修饰，不交给 renderer 随机断行。
- 禁止在语义词中间断行（如“测/试”“阶/段”“判/断”），禁止第二行只剩 1–4 个孤字。
- 标题中“一 PR 一 .md”这类以“一 + 空格 + 英文”开头易被读成破折号，改为“每个 PR 只改一个 .md…”或去掉空格。
- 标题第一行不以 `、`、`，` 结尾（17、53 需要重写）。

**按族模板**
| 页面族 | 统一公式 | 示例（After） |
| --- | --- | --- |
| 13 部门名册 | `<division>：<N> 个 agent <核心结论>`（N 必须是数字且出现在标题中） | `engineering：26 个 agent 覆盖软件生命周期主干`；`game-development：20 个 agent 按引擎分 6 组，是唯一带子目录的部门` |
| 业务 agent 首屏 | `<Agent Name>：<业务定位>，<关键边界/数字>` | `Accessibility Auditor：自动扫描只覆盖 30%，它用真实旅程抓出其余 70%` |
| 机制页 | `<对象> <动词> <结论>`，不用问句 | `每个工具只拿到它认识的 frontmatter，正文原样透传`（现有 33 可保留） |
| 数据/图表页 | `<结论>：<数字> <口径>` | `规模集中在 3 个部门：marketing、specialized、engineering 占 51%`（可保留） |
| 章节 divider | `0N <章节名>` + 两行 subtitle：`本章问题：…` / `上一站：… → 这一站：…` | 现有 21/29/40/48 保持；03 补 `claim` 保持一致 |

### 7.4 Caption / Source 统一模板（一个页脚组件，五种页面都长一样）

**字段规则**
- `caption:` 只写“怎么读 / 口径是什么”，不写来源路径；句末统一用中文句号 `。`（短 caption 可不加，但同一族统一）。
- `source:` 只写来源；格式：`来源：` 由渲染器生成，作者只写 `scripts/convert.sh:62,610；scripts/install.sh:105`。路径统一从仓库根写起（`scripts/…`、`specialized/…`、`examples/…`），行号用 ASCII hyphen，多个来源用 `；` 分隔。
- 同一页正文里首次出现完整路径，后文可用 `（:209-245）` 短引用；但同一 bullet 内不能第一次就省略目录（52:8 的 `sales-deal-strategist.md:109-132` 要补 `sales/`，或统一先声明后短引用）。
- 图片页必须同时有 `caption` + `source`，source 不嵌在 caption 里；当前 11 张图 0 张使用 `source` 字段，9 张把“来源：”塞进 caption，2 张（11/16）完全没有来源，需一次性迁移。
- 双栏/要点页：若 deckkit 暂不渲染 `source`，至少增加统一底部“来源：…”行（或扩展 deckkit 的 footer 支持），不要只把来源藏在 notes。
- Chart footer 不要把 `· 来源：` 挤在 caption 末尾换行；让 `caption` 与 `source` 各占一行（或 caption 左、source 右），与表格页脚一致。

**Before/After 模板**
```yaml
# 统一后
caption: "复现：convert 实测 162 个产物；--parallel 只并行 7 个工具；install 按落点分发，生成物不入库。"
source: "scripts/convert.sh:62,610；scripts/install.sh:105"
```

### 7.5 页面原型契约（按章节）

| 章节 | 页面族 | 统一原型与字段 | 保留特例 |
| --- | --- | --- | --- |
| 01 总览（3–20） | 13 个部门名册 | **统一名册表/卡片**：标题公式（§7.3）；首行徽标 `N 个 agent`；三大固定字段：`角色 / 职责或范围 / 指标或边界`；最后一行只放“其余 N 个：…”且用独立样式，不与某个角色合并在同一行；页脚 `caption + source`。表格 6 行以内时用 table，8+ 角色时用 3 列 card table，但列语义一致。 | 11 game-development（目录树）与 16 sales（阶段流）保留 image，但必须有同款标题公式、数量徽标、caption + source |
| 02 文件解剖（21–28） | 机制/证据 | 22 image、23 chart、24/25 two_column、26 table、27 statement、28 quote；27 与 57 统一 statement 模板；26 与 44 合并/去重（见 7.6）。 | 28 quote 保持，与 41 对齐 |
| 03 流水线（29–39） | 对比/流程 | 表格统一列头：`目标 / 产物路径 / 关键差异` 或 `目标 / 输出形态 / 机制`；image 只用于 30/35；34/36/37 用 bullets，但所有工具数带“种”。 | 37 原生工具页可保留 bullets，注意与 29/30 claim 口径一致 |
| 04 质量（40–47） | 证据/门槛 | 41 quote、42 image、43 bullets、44 chart、45 big_number、46 table、47 image；44 重新定位为“默认 149 vs 补扫 162（55 vs 65 warning）”，26 保留 4 条规则 table，避免重复。 | 45 big_number 与 53 统一 label/body 结构 |
| 05 业务与案例（48–60） | 3 agents × 2 页 | **第一页统一角色档案卡**：`定位 / 适用场景 / 边界 / 触发` 四块 + 1 个关键数字（image 或 big_number 只能作为其中一块，不替代其余字段）；**第二页统一 two_column**：`交付物 / 规则 / 指标 / 人设` 四块（50/52/54 已基本一致）。 | 49 可保留 Orchestrator 图作为“定位”块；53 必须补场景/边界/触发；51 改成同款档案卡 |
| 结构页 | title / section / closing | 保留 1+5+1；section 统一 `0N 标题 + 两行 subtitle`；03 补 claim；可加轻量进度标记（可选） | 封面保留左侧色带，60 保留两级自测结构 |

### 7.6 需要具体改写的页面清单

| 优先级 | 页面 | 具体动作 |
| --- | --- | --- |
| P0 | 25, 31, 32 | 改 `notes: |`；25 页 claim 加引号；重新导出并核对 PPTX notes |
| P1 | 08–20（13 页） | 统一标题公式（部门名 + 数量 + 结论）；统一名册字段与“其余 N 个”独立行；拆开 13 的 Auditor+Tracking、20 的最后 3 合 1、10 的“其余 21 个”行；表格页统一列头；所有页补 `caption`/`source`（或统一页脚来源行） |
| P1 | 16, 51, 53 | 16 notes 改 `1–5 分`；49/51/53 第一页统一四字段，53 增补适用场景/边界/触发；51 由 6 条 bullets 改为同款档案卡（保留 6 个信息点） |
| P1 | 26, 44 | 二选一：合并为一页（26 表 + 44 图数据不重复），或把 44 改成“149 vs 162：55 vs 65 warning”对比页；44 的 `y_label` 改“缺失警告数”，表头与 y 轴一致 |
| P1 | 29, 30 | claim 改为“convert 生成 10 种格式产物到 integrations/；install 分发 12 种工具（其中 Claude Code、Copilot 直接复制源 .md）” |
| P1 | 41 | 标题改“每个 PR 只改一个 .md 最快合入；越界改动先讨论”（或“一 PR 一文件…”不用空格） |
| P1 | 42 | 标题缩短避免“测/试”断行；图示 `division/division-slug.md` 改 `<division>/<division>-<slug>.md` |
| P1 | 58 | bullet `division/division-slug.md` 改 `<division>/<division>-<slug>.md`；补“默认全量 149 文件 / 55 warning”限定词 |
| P1 | 59, 30, 47, 56, 60, 02 | 按 §7.2 补量词/单位：`162 个产物`、`12 种工具`、`5 个字段`、`8 个 agent`、`8 个服务`、`7 个并行工具`、`README 11 种｜convert 10 种｜install 12 种`；59 页 caption/source 拆开 |
| P1 | 27, 57 | 统一 statement 组件：同字号/字距/对齐/标题栏；27 保留左对齐或 57 改左对齐，二者选一后完全一致；若采用 10% 预算方案，将其中一页改为证据页 |
| P1 | 44, 28, 41, 45, 53 | 图表/引文/大数字 footer 统一：caption 与 source 分行；quote attribution 统一 `—` 或 `来源：` 前缀；big_number 45/53 统一 label 斜杠空格（`11 / 13 个部门` vs `30% / 70%` 二选一） |
| P2 | 02, 06, 38 | 02 表格列宽/单元格分隔符（避免 `· lint`、`· 实操` 孤行）；06 caption “前 3 个部门”；38 压缩行高/路径列换行策略 |
| P2 | 24 | “150/146”类记号改为“146 个文件（150 次）”或加脚注，只出现一次的口径不要发明新记号 |
| P2 | 01, 03, 04, 53, 60 | 明确“专家”只在封面/开场/throughline；03 补 claim；53 notes 的“三合一专家”改“三合一 agent” |
| P2 | 42, 49, 59 | 复核图示最小字号；42 的 6 卡 + 门禁、49 的微型说明、59 的命令行注释是视觉最小字，建议在 1334×750 PNG 下按 12pt 下限复核；若低于则减字或拆图 |
| P2 | 图示 05/11/16/22/30/35/42/47/49/56/59 | 在 DESIGN.md 明确“分区色是分类色，红/琥珀才表示风险/边界”，或统一绿色=并行/生成、青色=产物、紫色=阶段等语义；为 35 等图补一次图例说明 |

### 7.7 Speaker notes 结构标准（P2，但建议与 P0 一起做）

- 统一用 `notes: |`；每页 2–4 个短段（一段“这一页讲什么”，一段“关键证据/数字”，一段“回扣/下一页”），避免单段 1000+ 字。
- 长度目标：普通内容页 500–1000 字符；section 250–550；业务精读 700–1200；不要出现 94 字符的“只有一句”或 1845 字符的“小论文”（极端可例外但需统一标注）。
- 开头提示语按族统一：封面“开场（90 秒）”；section“第 N 章开场（30 秒）”；内容页“这一页…”/“第 N 站 …”；业务页“这一页进入…”。
- 数字与路径写法与 slide 正文共用 §7.2 表；notes 中可以用 ASCII hyphen 表示行号，但正文页脚统一用 ASCII hyphen、页码用 en dash。

---

## 8. Before → After（最严重的 8 个具体样例）

### 样例 1｜P0：第 25 页 notes 被 YAML 注释截断

**Before**（`R/slides/25-sections-protocol.md:5`）
```yaml
notes: 这一页解释「格式即协议」：……否则设 current_target=agents（272 行初始值也是 agents，所以第一个 ## 之前的内容也默认进 AGENTS.md）；……
```
实际导出（`notesSlide25.xml`）只有 302/1029 字符，停在“所以第一个”。

**After**
```yaml
notes: |
  这一页解释「格式即协议」：……否则设 current_target=agents
  （272 行初始值也是 agents，所以第一个 `##` 之前的内容也默认进 AGENTS.md）；……
```
（用 `|` 保留 `##` 字面量；`claim` 同步加引号并核对长度。）

**验证**：源文件 notes 与 PPTX notes 文本逐页相等；第 25 页导出长度回到 1029 左右。

---

### 样例 2｜P1：第 13 页名册合并 2 个 agent，表头另起一套

**Before**（`R/slides/13-div-paid-media.md:9,16`）
```md
| 角色 | 范围 | 关键细节 |
| :--- | :--- | :--- |
| Auditor + Tracking | 200+ 检查点审计；GTM/GA4/CAPI | 排修复优先级；增强转化去重 |
```

**After**
```md
| Agent | 职责 / 范围 | 指标 / 边界 |
| :--- | :--- | :--- |
| Paid Media Auditor | 200+ 检查点审计 | 排修复优先级；输出审计结论 |
| Tracking & Measurement Specialist | GTM / GA4 / CAPI 与转化追踪 | 增强转化去重；验证数据完整性 |
```
标题同步改为统一公式：`paid-media：7 个 agent 覆盖付费投放全链路`；caption/source 使用统一页脚。

**验证**：表格行数 = 7 个 agent（不含表头）；列头与 15/17/19 页一致；不再出现 `Auditor + Tracking` 合并实体。

---

### 样例 3｜P1：第 20 页最后一条 bullet 塞 3 个 agent + ASCII 引号

**Before**（`R/slides/20-div-testing.md:14-15`）
```md
- Evidence Collector：默认首批实现有 3–5 个问题，"零问题"与 A+/98 分是幻想报告红旗；……
- Test Results Analyzer 把结果转成缺陷趋势与 go/no-go；Tool Evaluator 用加权评分与 TCO/ROI 选工具；Workflow Optimizer 用 Lean/Six Sigma 消瓶颈并自动化流程
```

**After**
```md
- Evidence Collector：默认首批实现有 3–5 个问题，「零问题」与 A+/98 分是幻想报告红旗；……
- 其余 3 个：Test Results Analyzer（缺陷趋势 / go-no-go）；Tool Evaluator（加权评分 / TCO-ROI）；Workflow Optimizer（Lean / Six Sigma 自动化）
```
更好：在 20 页使用统一名册表，将 8 个 agent 各占一行；若保留双栏，则“其余 3 个”独立成行且不再伪装成第 6 个 agent。标题缩为 `testing：8 个 agent 专做验证与质量判断`（避免“判断”孤行）。

**验证**：8 个 agent 全部可在页面找到；中文引号统一；标题两行内无孤字。

---

### 样例 4｜P1：第 41 页标题被读成破折号

**Before**（`R/slides/41-pr-granularity.md:5`，`slide-41.png`）
```
一 PR 一 .md 最快合入，越界改动先讨论
→ 渲染为 “— PR — .md 最快合入，越界改动先讨论”
```

**After**
```
每个 PR 只改一个 .md 最快合入；越界改动先讨论
```
或
```
一 PR 一文件最快合入；越界改动先讨论
```

**验证**：标题首行不再出现两个独立横线；与下方英文 quote 的 “one markdown file” 含义一致。

---

### 样例 5｜P1：第 29/30 页 pipeline claim 与 37/39 页矛盾

**Before**（`R/slides/29-section-pipeline.md:5`，`30-convert-vs-install.md:7`）
```
convert.sh 只把 162 个 agent 转成 integrations/ 产物，install.sh 才把它们分发进 12 种工具
install.sh 读取产物分发给 12 种工具，只有它会产生本机副作用
```

**After**
```yaml
claim: "convert.sh 把 162 个 agent 转成 10 种格式的 integrations/ 产物；install.sh 分发 12 种工具——Claude Code / Copilot 直接复制源 .md，其余工具读取 integrations/ 产物"
```
（30 页 diagram 已画“免转换例外”，只需让 claim 与图一致。）

**验证**：29/30 页 claim 与 37/39 页表格完全一致；读者不再需要后文纠偏。

---

### 样例 6｜P1：第 16 页备注的 MEDDPICC 分数区间错误

**Before**（`R/slides/16-div-sales.md:8`）
```
Deal Strategist 用 MEDDPICC 八要素各 0–5 分读商机风险
```

**After**
```
Deal Strategist 用 MEDDPICC 八要素各 1–5 分、满分 /40 读商机风险
```
（与 `51/52/55` 页及源文件 `sales/sales-deal-strategist.md:115` 的 5-point scale 一致。）

**验证**：全 deck `rg '0–5|0-5'` 为 0；`1–5 分` 出现处均与 `/40` 配套。

---

### 样例 7｜P1：第 44 页图表指标名与同页表格不一致

**Before**（`R/slides/44-lint-levels.md:6,9-10,13`）
```yaml
y_label: 缺失文件数
unit: 条
caption: 四条规则中仅前两条 ERROR（实测 0 次触发）；55 条 WARN 全部来自推荐章节缺失：Identity 16 + Core Mission 18 + Critical Rules 21。
source: scripts/lint-agents.sh:37-79；实测 149 文件
```
```md
| 推荐章节 | 缺失警告数 |
```

**After**
```yaml
y_label: 缺失警告数
unit: 条
caption: "四条规则中仅前两条为 ERROR（实测 0 次触发）；55 条 WARN 全部来自推荐章节缺失：Identity 16 + Core Mission 18 + Critical Rules 21。"
source: "scripts/lint-agents.sh:37-79；实测 149 文件"
```
并把 26/44 去重：若保留 44，把它改成“默认 149 文件 55 warning / 补扫 162 文件 65 warning（多 10 条来自 academic + sales）”的对比页，承接 45 页。

**验证**：y 轴与表头同为“缺失警告数”；caption/source 分两行不出现 `· 来源：` 在行尾孤悬；26/44 不再同题重复。

---

### 样例 8｜P1：第 53 页业务首屏缺失字段 + 标题逗号收尾

**Before**（`R/slides/53-a11y-role.md:5,9`，`slide-53.png`）
```
标题（渲染）：Accessibility Auditor 不止扫描：自动只覆盖 30%，它用真实旅程抓出另外 70%
页面可见：30% / 70% big number + 一行 WCAG/POUR 技术说明
（无“适用场景 / 边界 / 触发”可见字段）
```

**After**（与 49/51 共用角色档案字段）
```
标题：Accessibility Auditor：自动扫描只覆盖 30%，它用真实旅程抓出其余 70%
定位：上线前无障碍 / 合规审计与 AT 测试
适用场景：上线前审计；设计系统组件审查；ADA / EAA / Section 508 / EN 301 549 合规
边界：拒绝 compliance theater；Lighthouse 绿灯 ≠ 可访问；不替代法务意见
触发：提供页面/组件/用户旅程，要求 WCAG 2.2 AA 审计或修复优先级
关键数字：30% 自动化覆盖 / 70% 手动 AT 覆盖（WCAG 2.2 AA + POUR）
```
（可保留 big_number 作为“关键数字”块，但不能替代其余四字段；具体文案取自 53 notes。）

**验证**：49/51/53 三页均能逐项回答定位、场景≥3、边界、触发；标题不在逗号处断行。

---

## 9. Verification Checklist（改完后逐项跑，不靠目检感觉）

### 自动/脚本检查
- [ ] `R/slides/*.md` 全部 YAML 可解析；`notes:` 统一为 `notes: |`（或全部 quoted）；`rg` 确认无 plain scalar 含 ` ## ` / ` #`。
- [ ] `deckkit build` 后解包 `dist/agency-agents-deck.pptx`：60 页 notes 文本与源文件逐页一致（长度差仅来自换行归一化）；25/31/32 页长度回到 1029/783/922 左右；25 页 claim 完整。
- [ ] 术语脚本扫描：除封面/开头/throughline/收尾外无 `162 agents`、`3 agents`、`12 工具`、`7 并行`、`5 字段`、`162 产物`、`8 服务架构`；`0–5` 为 0；`Dev-QA` 在展示层为 0；`10x` 为 0。
- [ ] 单位/量词：`162 个 agent`、`13 个部门`、`12 种工具`、`10 种转换目标`、`7 个并行工具`、`55 条警告` 在正文/标题/图表/caption 中一致；表格数值列除外。
- [ ] 行号/范围：file:line 用 ASCII hyphen；页码与分值用 en dash；日期用 `2026-12-21`。
- [ ] 13 个名册页：标题均包含 `<division>` 与 `<N> 个 agent`；表格列头统一；每行一个 agent；“其余 N 个”独立成行；每页有 caption + source（或统一来源行）。
- [ ] 26/44 不再重复同一 claim；44 y_label 与表头一致。
- [ ] 42/58 路径模板统一为 `<division>/<division>-<slug>.md`；42 图示已重新生成（不能只改 slide 文字）。
- [ ] 所有图片页（11 页）均有 caption + `source` 字段或统一来源行；不存在 11/16 这类无来源图片页。
- [ ] 检查 2 行以上标题：无第二行 1–4 字孤字；无“测/试”“阶/段”“判/断”等词内断行；标题首行不以 `、`/`，` 结尾；41 标题不再像破折号。
- [ ] `deckkit check` 0 error / 0 warning；`deckkit render` 生成 60 张 PNG。
- [ ] 目检至少：01–07、08–20 全部、25/31/32、41/42、44/45、49–55、57/58/59/60；逐页确认无溢出、无裁切、caption/source 不折行错位。

### 文档与设计契约
- [ ] `GLOSSARY.md`/`DESIGN.md` 增加术语/单位/标题/caption/source/页面原型规则；明确“低密度页预算”是 10% 还是修订后的 18.3%，消除 BRIEF 与 DESIGN 的冲突。
- [ ] `docs/visual-system-redesign.md` 的页面类型统计与实际一致（60 页）；若保留 11 个低密度页，需在文档中显式记录例外理由。
- [ ] 图表色彩语义写成明确规则（分类色 vs 风险色），图示生成脚本/资产同步更新。
- [ ] 重新导出 PDF/PPTX 后做一次“从 60 页任选 10 页”的冷读测试：读者能否在不看 notes 的情况下说出每页 claim、找到来源、复述数字口径。

---

## 10. 不作为硬失败的可选 refinements

- **Section divider 增加进度条/章节地图**：不阻断交付；当前 5 页彼此一致，只是相对内容页偏空。若控制低密度预算，可优先考虑把 27 或 57 改成证据页，而非改 divider。
- **图示内英文 kicker 是否中文化**：现有英文 kicker 不是错误，且与代码/终端气质一致；若改动，11 张图要同步，不要只改一两张。
- **表格斑马纹/行高微调**：38/02 的拥挤可通过列宽与 cell 文案缩短解决，不必更换主题。
- **讲稿长度差异**：在不截断前提下，500–1200 字符都可接受；不要为了字数把有效证据删掉。

---

## 附：审计边界与证据索引

- **实际查看**：`R/dist/png/slide-01.png` … `slide-60.png` 全部 60 张（接触表）与 01/02/03/05/06/10/12/13/16/17/20/22/23/27/28/29/30/41/42/44/45/48/49/51/53/57/59/60 原尺寸；11 张 `R/assets/*.png` 全部；13 个名册页 08–20 全部逐页对照。
- **关键源文件**：`R/slides/25-sections-protocol.md`、`31-convert-targets-a.md`、`32-convert-targets-b.md`、`29-section-pipeline.md`、`30-convert-vs-install.md`、`37-native-tools.md`、`39-install-targets.md`、`13-div-paid-media.md`、`20-div-testing.md`、`10-div-engineering.md`、`44-lint-levels.md`、`53-a11y-role.md`、`58-howto-add-agent.md`、`59-howto-convert-install.md`、`R/theme.yaml`、`R/DESIGN.md`、`R/docs/visual-system-redesign.md`。
- **对照源**：`agency-agents-deck/BRIEF.md`（受众、低密度 ≤10%、业务 agent 两页字段）、`GLOSSARY.md`（agent/division/工具数口径）、`.scratch/agency-agents/spec.md`、`repo-facts.md`；仓库源 `sales/sales-deal-strategist.md:115`（MEDDPICC 5-point scale）。
- **未改动**：任何 slide、theme、dist 文件均未修改；本报告仅写入 `agency-agents-deck/reports/ui-consistency-audit.md`。
