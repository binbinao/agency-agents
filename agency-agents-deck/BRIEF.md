# Brief

> 这份文件由 `/grill-with-brief` 维护。先填清楚，再开始做页面。
> 状态：访谈完成（2026-12-21），frontier 已清空，等待用户确认共同理解后进入 `/to-deck-spec`。

## 受众

- 谁在听：**演讲者本人**——用于对 `agency-agents` 仓库做深度学习（Q3，2026-12-21 确认）
- 他们已经知道什么：本人发起本次 deck，正在系统学习该仓库；仓库底账已核实（见「已确认事实」）
- 他们关心什么：能讲清仓库设计、格式规范、分发流水线、质量门槛与典型 agent 的业务价值

## 场合与目标

- 场合：自学 / 深度学习场景（Q3 确认）
- 演讲时长：**120 分钟 = 105 分钟正文 + 15 分钟回顾/自测**；页数上限 **60 页**（第 2 轮 Q2 确认）
- deck 定位：**纯自学 digest**（第 2 轮 Q1 确认）——只给自己看，学完能向别人讲清仓库设计，并能自己新增一个 agent、加一个工具适配
- 结束时希望听众记住的一句话（throughline，第 3 轮 Q1 确认）：
  > **一个 Markdown 仓库如何变成 11+ 种工具里可用的 162 个专家：格式、流水线、质量门槛**
- 希望听众采取的行动：**学完后能独立走通 新增 agent → lint → convert → install**（第 2 轮 Q1 确认）

## 约束

- 模板或品牌规范：沿用 `theme.yaml` 默认主题（Noto Sans CJK SC，已通过 `FONTCONFIG_FILE=/opt/homebrew/etc/fonts/fonts.conf deckkit render` 验证可用）；无企业品牌模板（Q6 确认）
- 语言与术语要求：**中文正文**（Q6 确认）；无保密或禁用表述限制（Q6 确认）
- 交付形式：每页 speaker notes（作为自学讲稿），交付 `dist/agency-agents-deck.pptx` + PDF；不做独立 handout（第 2 轮 Q6 确认）
- 版式与密度：沿用 `DESIGN.md` 默认规则——低密度内容锚点页（`statement` 2 + `quote` 2 + `big_number` 1 = 5/60 = 8.3%）≤10%；结构页（`title` 1 + `section` 5 + `closing` 1 = 7/60 = 11.7%）为 60 页 5 章课程骨架的固定成本，不计入内容低密度预算；全 deck 低密度页合计 12/60 = 20%，作为已接受的最终预算（保留 1 页封面 + 5 页章分隔 + 1 页自测 + 5 页停顿锚点，其余为内容页，禁止纯提纲页和大面积空白；第 2 轮 Q5、第 3 轮 Q4 确认，2026-12-21 ui-consistent 校准）
- 证据：关键 claim 用仓库源文件、脚本、README 作来源，标注文件路径（和行号）；允许在 `.scratch/` 真实运行 `convert.sh` / `lint-agents.sh` 取产物，不提交生成文件（第 2 轮 Q4 确认）

## 内容范围

**必须覆盖：**

- A. 仓库总览：定位、162 agents、13 divisions、目录结构
- B. 单个 agent 文件解剖：frontmatter（`name`/`description`/`color`/`emoji`/`vibe`/`services`）+ `Persona` / `Operations` 章节语义
- C. 13 部门全名册速览（每部门一页）
- D. 分发流水线逐段拆解：`convert.sh`（`--tool`/`--parallel`、工具格式差异、Qwen 兼容）、`install.sh`、`lint-agents.sh`
- E. `integrations/` 工具适配细节抽样 3 个（claude-code、cursor、qwen 兼容差异），不逐个展开
- F. 贡献流程与质量门槛：`CONTRIBUTING*.md`、`.github/` CI、一 PR 一文件规则
- G. 案例：`examples/` 多 agent 协作（`nexus-spatial-discovery.md` 等）
- H. `services` 外部依赖声明与安全边界
- **3 个 agents 的业务角度解读**（第 3 轮 Q2/Q3 确认）：

| # | agent | 文件 | 业务职能 |
| --- | --- | --- | --- |
| 1 | Agents Orchestrator | `specialized/agents-orchestrator.md` | 多 agent 研发流水线（Phase 1–4、Dev-QA 循环、失败重试） |
| 2 | Deal Strategist | `sales/sales-deal-strategist.md` | B2B 大单评估与赢单策略（MEDDPICC /40、Deal Verdict、Battlecard） |
| 3 | Accessibility Auditor | `testing/testing-accessibility-auditor.md` | 上线前无障碍/合规审计（WCAG、屏幕阅读器测试、问题分级） |

  每个 agent 2 页（共 6 页）：
  - 第 1 页：业务定位（替什么岗位/流程做什么）+ 适用场景 ≥3 + 不适用/边界 + 如何触发使用
  - 第 2 页：关键交付物模板 + 核心规则 + 成功指标 + 人设/沟通风格
  - 从原文件摘录并以路径标注来源

**明确不覆盖：**

- 162 个 agent 正文逐个精读（只做名册速览 + 3 个业务精读）
- 各宿主工具自身教程（Claude Code / Cursor 等产品用法）
- 上游 fork / 商业内容

## 章节结构（第 3 轮 Q4 确认）

1. **总览与仓库地图**：定位、162 个 agent / 13 个部门、目录结构、README 名册 + 13 个部门各 1 页名册
2. **agent 文件解剖与规范**：frontmatter、Persona/Operations、章节语义、lint 规则、`services`、zk-steward YAML 瑕疵
3. **分发流水线**：`convert.sh` 10 种转换目标与 `--parallel`、`install.sh` 12 种工具、抽样 claude-code / cursor / qwen 差异、README 11 种 vs install 12 种口径
4. **质量门槛与贡献流程**：CONTRIBUTING、`.github/` CI、一 PR 一文件、lint 实测 149 文件 / 55 warnings
5. **业务解读与案例**：3 个 agent × 2 页、`examples/` 多 agent 案例、实操命令、自测清单

最终 60 页，落在 ≤60 内。低密度内容锚点页 = 5 页（8.3%）；结构页 = 1 页封面 + 5 页 divider + 1 页自测（11.7%）；全 deck 低密度合计 12 页（20%，已接受预算，见 `DESIGN.md`「内容密度与低密度预算」）。

## 已确认事实（仓库底账，2026-12-21 核实）

- 主题：介绍当前 `agency-agents` 仓库（Q1 确认）
- 工作区：`agency-agents/agency-agents-deck/`（Q2 确认）
- **162 个 agent** `.md`（带 frontmatter）分布于 **13 个部门目录**：marketing 29、specialized 28、engineering 26、game-development 20、design 8、sales 8、testing 8、paid-media 7、project-management 6、spatial-computing 6、support 6、academic 5、product 5。README 名册链接覆盖全部 162 个
- `scripts/convert.sh`：680 行；`AGENT_DIRS` 13 个部门；支持 10 种转换目标（antigravity、gemini-cli、opencode、cursor、aider、windsurf、openclaw、qwen、kimi、omp）；`--parallel` 并行 7 种独立输出工具，aider/windsurf 串行聚合
- `scripts/install.sh`：664 行；`ALL_TOOLS` 12 种（claude-code、copilot、antigravity、gemini-cli、opencode、openclaw、cursor、aider、windsurf、qwen、kimi、omp）；README「Supported Tools」列 11 种（未列 omp）
- `scripts/lint-agents.sh`：116 行；扫描 11 个部门目录（未含 academic、sales）共 149 个文件；实测 0 errors、55 warnings
- `integrations/`：13 个目录（11 工具产物 + `README.md` + `mcp-memory/`）；生成产物不应手工编辑
- `examples/`：4 个 workflow 示例 + `nexus-spatial-discovery.md`（8 个 agent 协作案例）
- `services` 字段目前仅 `marketing/marketing-carousel-growth-engine.md` 声明（Gemini API、Upload-Post）
- 已知数据瑕疵：`specialized/zk-steward.md` 的 `description` 含未加引号的冒号，严格 YAML 解析失败；`convert.sh` 用 awk 提取字段仍能处理（实测转出 162 个）
- 实测产物：`.scratch/agency-agents/convert-cursor/`（162 个 `.mdc`）；详见 `.scratch/agency-agents/repo-facts.md`

## 成功标准（第 2 轮 Q6 确认）

- [ ] 120 分钟内可讲完，页数 ≤60
- [ ] 每页一个 claim，关键 claim 附来源路径
- [ ] 学完能复述：13 个部门结构、agent 文件规范、`convert.sh`/`install.sh` 流程、贡献与 lint 门槛
- [ ] 每页 speaker notes 可当作自学讲稿
- [ ] `deckkit check`/`build`/`render` 全部通过
