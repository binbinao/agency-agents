# 视觉系统改版交付说明（UI Redesign + UI Consistency）

> 范围：`agency-agents-deck` 60 页自学 deck 的形式重排与一致性收束；内容事实、数字口径、来源行号、5 章结构与 speaker notes 事实保持不变（UI consistency pass 修复了 P0 notes 截断、名册/业务页/图表口径与路径模板）。
> 生效 token：`theme.yaml`；使用边界：`DESIGN.md`；术语与单位：`GLOSSARY.md`。

## 1. 设计问题与方案

原 deck 中 40/60 页为 `bullets`，9 页表格、2 页图表、2 页双栏，视觉上像一墙要点，无法传达「Markdown 仓库 + 小型构建系统」的结构感。

本次改版把页面组织成一套**可导航的仓库界面语言**：

1. **Markdown 文件 / frontmatter**：文件卡片、等宽代码片段、字段检查标记（页 22）
2. **目录树与仓库地图**：4 类资产、13 个部门规模、game-development 引擎子树（页 5、6、11）
3. **流水线与质量关**：convert → integrations/ → install 单向数据流（页 30）、并发边界（页 35）、新增 agent 6 步 + PR/CI 门禁（页 42）、扩展清单同步（页 47）
4. **业务样本**：销售阶段地图（页 16）、Orchestrator 四阶段 + Dev↔QA 循环（页 49 图示资产仍保留；49 页正文改为统一角色档案卡）、nexus 8 个 agent 协作图（页 56）
5. **终端**：convert / install 可复现命令面板（页 59）
6. **数据证据**：累计规模折线（页 6）、字段覆盖柱状（页 23）、默认/补扫警告对比柱状（页 44）、关键比例 big number（页 45）
7. **真实原文停顿页**：`quote` 只使用仓库原文（CONTRIBUTING.md:215-217、CONTRIBUTING.md:246）；`statement` 用于读仓库方法与协作原则（页 27、57，统一同一组件）

一致性收束（2026-12-21）：

- **13 个名册页（08–20）**：除 11 game-development（目录树）与 16 sales（阶段流）保留 `image` 外，全部改为同一 3 列名册表 `Agent / 职责 / 范围 / 指标 / 边界`；标题统一 `<division>：<N> 个 agent <核心结论>`；一行一个 agent，末行独立 `其余 N 个` 或 `汇总`；全部带 caption + source。
- **3 个业务 agent（49–54）**：首屏统一 `two_column` 四字段 `定位 / 适用场景 / 边界 / 触发`（+ 关键数字；53 保留 30% / 70% 指标）；第二页统一 `two_column` 四块 `交付物 / 规则 / 指标 / 人设`；标题统一 `<Agent Name>：<业务定位>，<关键边界/数字>`。
- **26 / 44 去重**：26 保留「4 条 lint 规则」表；44 改为「默认 149 个文件 55 条警告 vs 补扫 162 个文件 65 条警告」对比图，`y_label` 与表头统一为「缺失警告数」。
- **caption / source**：表格/图表使用 `caption` + `source`（渲染器合并 footer）；图片页按 supported convention 在 `caption` 末尾写 `来源：…`；bullets/two_column 也写 frontmatter 字段与 notes 来源。
- **色彩语义**：图示分区色是分类色，只有红/琥珀承担风险/边界语义（见 `DESIGN.md`「色彩语义」）。

## 2. 设计 token（theme.yaml）

| token | 值 | 校验 / 说明 |
| --- | --- | --- |
| `background` | `#FFFFFF` | 白底 |
| `surface` | `#F3F5FA` | 表格斑马纹、图示面板 |
| `text` | `#0F172A` | 17.85:1（对白底） |
| `muted` | `#475569` | 7.58:1 |
| `accent` | `#4338CA` | 7.90:1；表头/标题条/强调；`on_accent` 白对靛蓝 7.90:1 |
| `series` | `#4338CA` `#0D9488` `#D97706` `#059669` `#7C3AED` | 图表与图示色：分类色 + 确认的风险/通过语义 |
| `fonts` | Noto Sans CJK SC | 标题与正文统一；图示内代码用 Menlo |
| `sizes` | title 34 / statement 32 / body 18 / column 16 / table 16 / small 12 / metric 72 | 正文、双栏、表格 ≥ min_font_pt 12 |

间距沿用 deckkit 布局：16:9、左右边距 0.7in、标题区 1.15in、内容区高 4.8in；表格与图表 footer（caption/source）独立占位。图示画布统一 3000×1074（2.79:1），最小正文 40px，按 deckkit `image` 区域 11.93in 宽等比显示，带 alt 文本。

## 3. 组件库 / 页面原型

| 原型 | slide 类型 | 版式规则 | 使用页 |
| --- | --- | --- | --- |
| 仓库地图 / 流程图 | `image` | 自包含 PNG；caption 以 `来源：…` 结尾；带 alt | 5, 11, 16, 22, 30, 35, 42, 47, 56, 59 |
| 机制双栏 / 角色档案卡 | `two_column` | 恰好两个 `##` 分栏，每栏 2–4 条，合计 ≤6 条；业务首屏四字段、第二页四块 | 4, 24, 25, 49, 50, 51, 52, 53, 54 |
| 证据表 / 名册 | `table` | ≤7 行（含表头）；名册统一 3 列 + 末行汇总；带 caption/source | 2, 7, 8, 9, 10, 12, 13, 14, 15, 17, 18, 19, 20, 26, 31, 32, 33, 38, 39, 46, 55 |
| 数据图 | `chart` | line 用于累计曲线（页 6），bar 用于分类计数（23、44）；unit/轴标题/caption/source 齐全，footer 尽量一行 | 6, 23, 44 |
| 叙述要点 | `bullets` | 仅保留顺序性强、适合讲稿跟随的清单页；≤6 条 | 34, 36, 37, 43, 58 |
| 断言锚点 | `statement` | 大字断言 + 1–3 行 body；27/57 同一组件 | 27, 57 |
| 指标锚点 | `big_number` | value ≤12 字符（`149/162`）；label + body 给口径与补扫命令 | 45 |
| 原文引述 | `quote` | 只引仓库真实英文原文；attribution 统一 `文件:行号 · 章节名` | 28, 41 |
| 结构页 | `title` / `section` / `closing` | 保持 1 + 5 + 1 结构；section 均带 claim | 1, 3, 21, 29, 40, 48, 60 |

## 4. 视觉资产清单（assets/）

| 文件 | 页 | 内容 | 依据 |
| --- | --- | --- | --- |
| `repo-map-assets.png` | 5 | 4 类资产卡片 + 手写源→convert→integrations→install→工具配置 | AGENTS.md:11-40,67；.gitignore:66-82；CONTRIBUTING.md:263-266 |
| `game-tree.png` | 11 | game-development 目录树 5 通用 + 5 引擎子目录 = 20；命名例外 | game-development/ 目录实测；AGENTS.md |
| `sales-stages.png` | 16 | 6 阶段 + 2 横切 = 8 个 agent；阶段指标 | sales/ 目录；README 名册 |
| `agent-anatomy.png` | 22 | frontmatter 5 个字段 + Persona/Operations 章节 + 规范/lint 差异 + 实测覆盖 | engineering/engineering-code-reviewer.md:1-8；AGENTS.md:45；scripts/lint-agents.sh:27 |
| `convert-install-pipeline.png` | 30 | 13 个部门 162 个 .md → convert 10 种目标 → integrations/ → install 12 种工具 | scripts/convert.sh:26,62,65-68；scripts/install.sh:105 |
| `parallel-boundary.png` | 35 | 7 个独立目录并行 + aider/windsurf 共享单文件串行 | scripts/convert.sh:610-632 |
| `pr-gate-flow.png` | 42 | 新增 agent 6 步 + PR 模板 + CI 增量 lint；路径模板 `<division>/<division>-<slug>.md` | CONTRIBUTING.md:29-49,267-286；PULL_REQUEST_TEMPLATE.md |
| `extension-touchpoints.png` | 47 | 新增部门/工具需同步的清单 + 规范漂移 + services | scripts/convert.sh:65-68；scripts/lint-agents.sh:13-27；.github/workflows/lint-agents.yml:5-17 |
| `orchestrator-pipeline.png` | — | 历史图示资产；49 页改为统一角色档案卡后不再引用 | specialized/agents-orchestrator.md:13-170 |
| `nexus-map.png` | 56 | 8 个 agent 并行 → 10 章蓝图；35 周/65 张 tickets；未独立复现口径 | examples/nexus-spatial-discovery.md:1-13；examples/README.md |
| `command-cheatsheet.png` | 59 | convert/install 终端命令 + 三类落点 + 覆盖规则 | scripts/convert.sh:62,610；scripts/install.sh:105,303-518 |

所有图示仅放结构关系与关键数字；完整行号、限定条件与长解释保留在对应页 speaker notes。

## 5. 逐页改版映射（old → new，含 UI consistency 修订）

| 页 | 旧类型 | 新类型 | 处理说明 |
| ---: | --- | --- | --- |
| 02 | bullets | table | 路线图表格：章 / 页 / 核心问题 / 本章产出；notes 保留页序与承诺 |
| 05 | table | image | 4 类资产 repo map（表内事实进图示 + notes） |
| 06 | chart bar | chart line | 按规模降序累计 agent 曲线；caption 说明 83/162=51% |
| 08–20 | bullets（多数） | table（11 页）+ image（11/16） | 13 个名册页统一标题公式、3 列名册表、末行汇总、caption/source；11/16 保留图示形态 |
| 22 | table | image | agent .md 解剖图（frontmatter + 两段式 + 覆盖口径） |
| 25 | bullets | two_column | OpenClaw 匹配规则 vs 约定与副作用；notes 改 block scalar 修复截断 |
| 26 | table | table | 保留 4 条 lint 规则表 |
| 27 | bullets | statement | 断言「默认检查不覆盖全部 162 个 agent」+ 三个边界一行版 |
| 28 | bullets | quote | 引用 CONTRIBUTING.md:215-217 真实原文；notes 保留 schema/规则 |
| 30 | bullets | image | convert→integrations→install 单向数据流 |
| 31 | bullets | table | 6 个逐 agent 单文件目标的路径与 frontmatter 差异；notes 改 block scalar 修复截断 |
| 32 | bullets | table | 4 个多文件/聚合目标的输出形态与机制；notes 改 block scalar 修复截断 |
| 35 | bullets | image | --parallel 7 个并行 / 2 个串行边界图 |
| 41 | bullets | quote | 引用 CONTRIBUTING.md:246 真实原文；标题改为「每个 PR 只改一个 .md…」 |
| 42 | bullets | image | 新增 agent 6 步 + PR/CI 门禁图；图示路径模板改 `<division>/<division>-<slug>.md` |
| 44 | table | chart bar | 默认 149 个文件 55 条警告 vs 补扫 162 个文件 65 条警告对比；y_label=缺失警告数 |
| 45 | bullets | big_number | 149/162 扫描覆盖比例 + 补扫命令 |
| 46 | bullets | table | 5 条设计原则 + 示例/落地；避免清单进 caption |
| 47 | bullets | image | 部门/工具同步清单 + 规范漂移 + services |
| 49 | bullets | two_column | Orchestrator 角色档案卡：定位/适用场景/边界/触发 + 关键数字 |
| 50 | bullets | two_column | 交付物/规则/指标/人设 |
| 51 | bullets | two_column | Deal Strategist 角色档案卡：定位/适用场景/边界/触发 + 关键数字 |
| 52 | bullets | two_column | 交付物/规则/指标/人设；路径补 `sales/` |
| 53 | bullets | two_column | Accessibility Auditor 角色档案卡 + 30% / 70% 关键数字 |
| 54 | bullets | two_column | 交付物/规则/指标/人设 |
| 56 | bullets | image | nexus 8 个 agent → 蓝图产出图；保留「仓库记录、未独立复现」 |
| 57 | bullets | statement | 协作三要素断言 + 自检三问；与 27 共用 statement 组件 |
| 59 | bullets | image | convert/install 命令与落点速查 |

其余页保持原类型（封面 1、section 3/21/29/40/48、closing 60、two_column 4/24、table 7/33/38/39/55、chart 23、bullets 34/36/37/43/58），仅继承新的 theme token 与 caption/source 规范。

## 6. 类型分布（before → ui-redesign → ui-consistent）

| 类型 | 改版前 | UI Redesign | 当前（ui-consistent） |
| --- | ---: | ---: | ---: |
| bullets | 40 | 8 | 5 |
| table | 9 | 15 | 21 |
| two_column | 2 | 10 | 9 |
| chart | 2 | 3 | 3 |
| image | 0 | 11 | 10 |
| statement | 0 | 2 | 2 |
| big_number | 0 | 2 | 1 |
| quote | 0 | 2 | 2 |
| section | 5 | 5 | 5 |
| title | 1 | 1 | 1 |
| closing | 1 | 1 | 1 |
| **合计** | **60** | **60** | **60** |

**低密度预算（已接受方案）**：低密度内容锚点页 = statement 2 + quote 2 + big_number 1 = 5/60 = 8.3%（≤10%）；结构页 = title 1 + section 5 + closing 1 = 7/60 = 11.7%，作为 60 页 5 章课程骨架固定成本单列；全 deck 低密度页合计 12/60 = 20%，记录为已接受的最终预算与理由（见 `DESIGN.md`）。视觉多样性保留：table 21 / image 10 / two_column 9 / bullets 5 / chart 3 / 锚点 5 / 结构 7。

## 7. 验证记录

- `deckkit check`：通过，0 error / 0 warning（60 页 ≤ max_slides 60；notes 必填全部满足；bullet/table/title/contrast 检查通过）
- `FONTCONFIG_FILE=/opt/homebrew/etc/fonts/fonts.conf deckkit render`：生成 60 张 PNG；`rm -f dist/agency-agents-deck.pdf` 后重新渲染
- `python3 scripts/verify_notes.py`：60/60 页 notes 与 PPTX notesSlide 文本逐页一致；notes 全部为 `notes: |` block scalar；25/31/32 截断修复
- 目检：全部 60 页 + 图示逐张检查（无溢出、无裁切、表格无孤字行、标题无 1–4 字孤行/词内断行、图示文字可读）
- 导出：仅复制新文件到主工作区 `dist/agency-agents-deck-consistent.pptx`、`.pdf` 与 `dist/png-consistent/`，历史文件与预览哈希保持不变
