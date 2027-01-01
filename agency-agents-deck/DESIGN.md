# Design

> 视觉系统约定。真正生效的 token 在 `theme.yaml`，这里记录理由与使用边界；完整改版说明与 60 页映射见 `docs/visual-system-redesign.md`。术语与单位统一口径见 `GLOSSARY.md`。

## 视觉概念：可导航的仓库系统

把 deck 做成「在仓库里行走」的界面，而不是一墙要点：

- **Markdown 文件 / frontmatter**：文件卡片、等宽代码片段、规则字段
- **目录树与名册**：game-development 引擎树、repo 4 类资产地图
- **流水线与质量关**：convert → integrations → install 单向流、PR 6 步 + CI 增量 lint
- **终端命令**：convert / install 可复现命令面板
- **数据证据**：统一的表面色、分隔线、风险/通过语义色

## 色彩语义（分类色 vs 风险色）

- **主强调**：靛蓝 `#4338CA` = 手写源、标题装饰条、表头、链接/强调。
- **分类色**（图示分区，不承担图例语义）：青绿 `#0D9488` / 绿 `#059669` / 琥珀 `#D97706` / 紫 `#7C3AED` 用于区分分组、阶段或面板（例如 Operations 分组、项目级安装、并行分支、阶段卡片）；读者不应把分区色当作「通过/失败」图例。
- **风险 / 边界语义**（只在图示中表示状态时使用）：红 = 缺口 / 阻止；琥珀 = 警告 / 边界 / 例外；青绿 = 生成产物 / 通过。若同一页同时使用分类色与风险色，必须在页内文案写明该色含义，不能只靠颜色。
- 图示生成资产与 docs 中的色彩说明同步维护；改色语义时同步全部 11 张图示资产。

## 版式

- 16:9，左右边距 0.7in
- 每页最多一个主视觉；标题控制在两行以内
- 标题硬规则：中文 ≤34 全角字符（英文按 0.5 计），最多 2 行；禁止在语义词中间断行，禁止第二行只剩 1–4 字孤字，首行不以 `、`/`，` 结尾；`一 PR 一 .md` 这类写法改为 `每个 PR 只改一个 .md`，避免被读成破折号。
- 内容页优先用「结构视觉」承载信息：围绕机制页用图示，对比页用双栏，数据页用表格或图表。

## 页面原型（archetype）

| 原型 | slide 类型 | 用途与固定字段 | 使用页 |
| --- | --- | --- | --- |
| 地图 / 流程图 | `image` | 自包含 PNG；caption 写口径并以 `来源：…` 结尾（deckkit 的 `image` 只渲染 caption）；必须写 `alt` | 5, 11, 16, 22, 30, 35, 42, 47, 56, 59 |
| 机制双栏 | `two_column` | 恰好两个 `##` 分栏；每栏 ≤3–4 条，合计 ≤6 条。业务首屏固定四块：`定位 / 适用场景 / 边界 / 触发`（+ 关键数字）；业务第二页固定四块：`交付物 / 规则 / 指标 / 人设`；业务首屏标题公式 `<Agent Name>：<业务定位>，<关键边界/数字>` | 4, 24, 25, 49, 50, 51, 52, 53, 54 |
| 证据表 / 名册 | `table` | ≤7 行（含表头）；≤3 列优先；带 caption/source（渲染器自动拼 `caption · 来源：source`）。名册页统一标题 `<division>：<N> 个 agent <核心结论>`、列头 `Agent / 职责 / 范围 / 指标 / 边界`、一行一个 agent、末行独立 `其余 N 个` 或 `汇总` 行；8+ 角色时用 5 个代表 + 末行汇总 | 2, 7, 8, 9, 10, 12, 13, 14, 15, 17, 18, 19, 20, 26, 31, 32, 33, 38, 39, 46, 55 |
| 数据图 | `chart` | 只放数值表；line 用于累计曲线（页 6），bar 用于分类计数（23、44）；unit / 轴标题 / caption / source 齐全，footer 尽量一行内读完 | 6, 23, 44 |
| 叙述要点 | `bullets` | 仅保留顺序性强、适合讲稿跟随的清单页；≤6 条；`caption`/`source` 写入 frontmatter（当前 deckkit 不渲染 bullets 的视觉 footer，来源另见 notes） | 34, 36, 37, 43, 58 |
| 断言锚点 | `statement` | 大字断言 + 1–3 行 body 汇总证据；27/57 共用同一组件（居中、同字号/字距）；详细行号在 notes | 27, 57 |
| 指标锚点 | `big_number` | value ≤12 字符（如 `149/162`）；label + body 给口径与补扫命令；label 内斜杠两侧加空格 | 45 |
| 原文引述 | `quote` | 只引仓库真实英文原文；attribution 统一 `文件:行号 · 章节名`；完整解释留在 notes | 28, 41 |
| 结构页 | `title` / `section` / `closing` | 保持 1 + 5 + 1 结构；section 统一 `0N 标题 + 两行 subtitle`，均带 `claim`；封面保留左侧色带，60 保留两级自测结构 | 1, 3, 21, 29, 40, 48, 60 |

## Caption / Source 约定

- `caption` 只写“怎么读 / 口径是什么”，不写来源路径；中文句末统一用 `。`（短 caption 同族一致）。
- `source` 只写来源：从仓库根写起（`scripts/…`、`specialized/…`、`examples/…`），多个来源用 `；` 分隔，行号用 ASCII hyphen。渲染器在 `table` / `chart` footer 自动生成 `来源：` 前缀；**不要把 `来源：` 手写进 caption**。
- **图片页例外（supported convention）**：`image` 类型在 deckkit 0.1.0 中只渲染 `caption`，不渲染 `source`；统一把来源放在 caption 末尾，格式为 `<口径>。来源：<paths>`。11 张图示全部遵守，不允许有无来源图片页。
- `bullets` / `two_column`：当前渲染器不绘制 `caption`/`source` footer；frontmatter 仍统一写 `caption` + `source`（供维护与未来渲染器消费），同时在 notes 中保留完整来源。正文首次出现路径给全路径，后续可用短引用（`:209-245`）。
- `table` / `chart` footer 由渲染器合并为一行 `caption · 来源：source`，宽度约 1 行 72 全角字符；caption + source 合计尽量 ≤70 全角字符，避免 `· 来源：` 在行尾被拆开。

## 内容密度与低密度预算

- **最终页型分布（60 页）**：`table` 21、`image` 10、`two_column` 9、`bullets` 5、`section` 5、`chart` 3、`statement` 2、`quote` 2、`title` 1、`closing` 1、`big_number` 1。
- **结构页**（title 1 + section 5 + closing 1 = 7/60 = 11.7%）是 60 页课程骨架的固定成本，不计入内容低密度预算。
- **低密度内容锚点页**（statement 2 + quote 2 + big_number 1 = 5/60 = 8.3%）≤ 10% 内容预算，符合 BRIEF 约束；全部带 body 或完整 notes，不靠留白凑时长。
- 全 deck 低密度页（结构 7 + 锚点 5 = 12/60 = 20.0%）为**已接受的最终预算**：60 页、5 章、120 分钟自学的结构必须保留 1+5+1，且 27/57、28/41、45 是承上启下的停顿点。若未来精简，优先把锚点页改成证据页而不是改 section divider。
- 表格与双栏保持 ≤6 条 bullet / ≤7 行表格；名册页以“代表角色 + 汇总行”控制密度，不把全部 26/29 个角色塞进一页。

## Speaker Notes 约定

- 源文件统一写 `notes: |` block scalar，正文行缩进 2 空格；禁止会在 ` ## ` / ` #RRGGBB` 处被 YAML 截断的 plain scalar。
- 结构：每页 2–4 个短段——本页讲什么 / 关键证据与数字 / 回扣与下一页；开头提示语按页面族统一（封面“开场（90 秒）”；section“第 N 章开场（30 秒）”；内容页“这一页…”；业务页“这一页进入…”）。
- 长度目标：普通内容页 500–1000 字符；section 250–550；业务精读 700–1200；极端例外需在 notes 或维护记录中标注。`notes` 里的数字、路径、术语写法与 slide 正文共用 `GLOSSARY.md`。
- 每次 `deckkit build` 后运行 `python3 scripts/verify_notes.py`：逐页比对源文件 notes 与 PPTX `notesSlideN.xml` 文本，并检查 `notes: |`、claim 不被 YAML 注释截断、标题出现在 slide XML 中。

## 色彩（theme.yaml）

| token | 值 | 对比度 / 用途 |
| --- | --- | --- |
| background | `#FFFFFF` | 页面底色 |
| surface | `#F3F5FA` | 表格斑马纹、分栏/图示面板 |
| text | `#0F172A` | 正文，对白底 17.85:1 |
| muted | `#475569` | caption/source/页脚，对白底 7.58:1 |
| accent | `#4338CA` | 标题装饰条、链接/强调、表格表头；对白底 7.90:1 |
| on_accent | `#FFFFFF` | 表头文字，对 accent 7.90:1 |
| series | `#4338CA` `#0D9488` `#D97706` `#059669` `#7C3AED` | 图表与图示分类/语义色（见上方色彩语义） |

所有文本/背景组合满足 WCAG AA（≥4.5:1，accent 对背景 ≥3:1）。图示内文字按 3000×1074 画布最小 40px，确保缩放到 11.9in 宽后仍可读（正文卡片说明最低 ~22px，已在图示中控制字数；42 页路径模板拆成两行以保证可读）。

## 字体

- 标题与正文统一使用 `Noto Sans CJK SC`；图示内代码/路径用 Menlo，中文用 Noto Sans CJK SC。
- 正文字号不低于 `min_font_pt: 12`；表格 16pt、双栏 16pt、正文 18pt。

## 图片与图表

- 图片为自包含 PNG（3000×1074，2.79:1），与 deckkit `image` 区域等比适配；必须写 `alt` 与 `caption`，caption 写明口径与来源（`来源：…` 结尾）。
- 表格与图表用 `caption` 说明读法，用 `source` 标注数据来源与行号；图表必须标出单位与轴标题，`y_label` 必须与表头指标同名（例如统一为“缺失警告数”）。
- 图示只承载结构性关系与关键数字，完整细节与行号保留在页面 notes 中。
- 表格字号由 `theme.yaml` 的 `sizes.table` 控制（16pt，缺省回退 `sizes.column`）。

## 检查配置

- `deck.yaml` 保持 `require_notes: true`、`max_slides: 60`、`max_bullets: 6`、`max_table_rows: 7`、`max_table_cell_chars: 40`、`max_title_lines: 2`
- 模板/脚本改动后必须跑 `deckkit check`（0 error / 0 warning）与 `FONTCONFIG_FILE=/opt/homebrew/etc/fonts/fonts.conf deckkit render`（60 PNG），再跑 `python3 scripts/verify_notes.py`；改动页需目检。
