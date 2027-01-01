# Glossary

> 项目专用术语与统一措辞。由 `/narrative-modeling` 维护。

## 术语

| 术语 | 含义 | 不要这样说 |
| --- | --- | --- |
| agent | 一个带 YAML frontmatter 的 Markdown 文件，定义人设、规则、交付物、工作流程与成功指标 | "prompt 模板"、"skill" |
| 专家（口语） | 仅用于封面 / 开场 / throughline / 收尾的口语统称；首次出现后正文一律用 agent，业务页 notes 不用 | 在正文或业务页 notes 用"专家"指代 agent |
| division（部门） | 按职能划分的 13 个顶层 agent 目录：academic、design、engineering、game-development、marketing、paid-media、product、project-management、sales、spatial-computing、specialized、support、testing | "分类"、"目录"（含糊） |
| agent 文件 | `<division>/<division>-<slug>.md`（game-development 走 `<engine>/<slug>.md` 子目录例外） | "prompt 文件"、`division/division-slug.md` |
| Persona / Operations | 正文两大章节分组：Identity & Memory / Communication Style / Critical Rules，与 Core Mission / Technical Deliverables / Workflow Process / Success Metrics / Advanced Capabilities | — |
| frontmatter | agent 文件开头 YAML 块：`name`、`description`、`color`、`emoji`、`vibe`，可选 `services` | — |
| services | frontmatter 可选字段，声明外部服务依赖（name/url/tier） | "插件依赖" |
| convert.sh | 读取 13 个部门目录的 agent `.md`，生成 `integrations/<tool>/` 工具格式的脚本（10 种转换目标） | "构建脚本" |
| install.sh | 12 种工具的交互式安装脚本；10 种读取 `integrations/` 产物，Claude Code / Copilot 直接复制源 `.md` | — |
| integrations/ | 生成产物目录，不应手工编辑；**不是** agent division | "部门" |
| 4 类资产 | 仓库资产口径：agent 定义（13 个部门目录）、分发脚本（`scripts/`）、生成产物（`integrations/`）、入口文档与案例（README/CONTRIBUTING/AGENTS + `examples/` + `strategy/`） | 把生成产物或 `strategy/` 当手写源 |
| agent 数口径 | **162 个** agent `.md`（13 个部门；README 名册全覆盖；convert.sh 实测转换 162 个） | ~~181 个~~、"140+"（README 旧口径） |
| 工具数口径 | README「Supported Tools」列 **11 种**；`install.sh` `ALL_TOOLS` 实装 **12 种**（多 omp）；`convert.sh` 对 **10 种**做格式转换（Claude Code、Copilot 原生 `.md`）；不要单独说"11 种"而不带口径 | 无口径的 "11 种工具" |
| claim-first 标题 | 每页标题写成一句可验证主张，而不是主题标签 | "topic-first 标题" |

## 统一单位 / 数字 / 符号（作者按此改写）

| 对象 | 统一写法 | 禁止 / 替换 |
| --- | --- | --- |
| agent 数量 | `162 个 agent`、`8 个 agent`、`3 个 agent` | `162 agents`、`162 份`（指 agent 数量时）、裸数字 |
| 部门数量 | `13 个部门`；表格/徽标可写 `13 部门`，但表头须为“部门数” | `13 division`、`13 目录` 混用 |
| 部门称呼 | 正文用“部门”；`division` 只出现在路径占位符 `<division>` 或代码名 `division/` 中 | 正文“13 个 division 目录” |
| 工具数 | `README 列 11 种`、`convert 10 种转换目标`、`install 12 种工具`；大标题可用 `11+ 种工具` | 裸 `12 工具`、`7 并行`、`README 11｜convert 10` 无单位 |
| 文件路径模板 | `<division>/<division>-<slug>.md`；game-development 例外 `<engine>/<slug>.md` | `division/division-slug.md` |
| 警告 / 错误 | 正文 `55 条警告`、`0 个错误`；引用脚本输出时才用 `0 error(s) / 55 warning(s)`；表头“缺失警告数” | 中文句中混排 `55 条 WARN` / `warning` / `error` |
| MEDDPICC | `MEDDPICC 8 要素各 1–5 分，满分 /40`；具体分数 `28/40` | `0–5 分` |
| 流程 token | 展示层 `Dev↔QA`；正文链路用 `→`；紧凑徽标可无空格，正文加空格，同一页只用一种 | `Dev-QA`、`->` |
| 箭头 | 正文 `新增 → lint → convert → install`；标题/徽标可紧凑写 `新增→lint→convert→install`，但同页只能一种 | 同一页有/无空格混用 |
| 乘号 / 倍数 | `2×`、`10×` | `10x` |
| 范围 | 行号 / `file:line` 用 ASCII hyphen：`scripts/convert.sh:53-170`；页码 / 数值范围用 en dash：`页 3–20`、`1–5 分`；日期 `2026-12-21` | 同一类型混用 `-` 与 `–` |
| 引号 | 中文正文用「」或“”；英文原文/代码用 ASCII `"` | 中文句中的 ASCII `"零问题"` |
| “专家” | 只保留在封面 / 开场 / throughline / 收尾，首次出现后正文用 agent | 业务页 notes 的“三合一专家”等口语 |
| caption | 只写怎么读 / 口径是什么，不写来源路径；中文句末用 `。`，同族统一 | caption 里塞 `来源：`（图片页例外，见下） |
| source | 只写来源，从仓库根写起（`scripts/…`、`specialized/…`、`examples/…`），多个来源用 `；` 分隔，行号用 ASCII hyphen；渲染器自动加 `来源：` 前缀 | 相对路径缺目录、行号混用 en dash |
| 图片页 source | deckkit 的 `image` 只渲染 `caption`：caption 以 `来源：…` 结尾（supported convention） | 图片页无来源（如旧 11/16） |
| 标题 | 中文 ≤34 全角字符（英文按 0.5 计），最多 2 行；不在语义词中间断行，第二行不留 1–4 字孤字，首行不以 `、`/`，` 收尾 | `一 PR 一 .md`（被读成破折号）、`测/试`、`阶/段` |
| 名册页标题公式 | `<division>：<N> 个 agent <核心结论>` | 只有部门名没有数量；`仅 5 个` 等唯一变体 |
| 业务首屏标题公式 | `<Agent Name>：<业务定位>，<关键边界/数字>` | 偏题标签式标题 |
| speaker notes | 统一 `notes: \|` block scalar（正文行 2 空格缩进）；2–4 个短段：本页讲什么 / 关键证据与数字 / 回扣下一页；普通内容页 500–1000 字符、section 250–550、业务精读 700–1200（极端例外需标注理由） | plain scalar（含 ` ## ` 或 ` #RRGGBB` 会被 YAML 截断）、把来源只藏进 notes |
