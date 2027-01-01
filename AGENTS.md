# AGENTS.md

本文件为 AI 编码智能体（Claude Code / Cursor / OpenCode 等）在本仓库工作时提供指导。

## 项目概述

The Agency（agency-agents）是一个 AI Agent 人设库：收录了 140+ 个精心设计的专业智能体定义（Markdown 文件），覆盖工程、设计、营销、销售、产品、项目管理、测试、支持、空间计算、游戏开发、学术等 12 个部门（Division）。每个 agent 是一个带 frontmatter 的 `.md` 文件，包含人设（Identity/Personality）、核心任务、关键规则、技术交付物、工作流程和成功指标。

仓库本身不包含可运行的应用代码——它是一个纯内容仓库，核心"代码"是各分类目录下的 agent 定义文件，以及用于向其他 AI 编码工具（Cursor、Aider、Windsurf、Gemini CLI、Kimi Code 等 11 种）转换和安装这些 agent 的 Bash 脚本。

## 仓库结构

```
agency-agents/
├── academic/            # 学术部门（人类学家、历史学家、叙事学家等）
├── design/              # 设计部门（UI/UX、品牌、视觉叙事等）
├── engineering/         # 工程部门（前后端、移动端、DevOps、安全等）
├── game-development/    # 游戏开发（跨引擎 + Unity/Unreal/Godot/Blender/Roblox 子目录）
├── marketing/           # 营销部门（中外各平台策略师）
├── paid-media/          # 付费媒体部门（PPC、投放、追踪等）
├── product/             # 产品部门（产品经理、趋势研究等）
├── project-management/  # 项目管理部门
├── sales/               # 销售部门
├── spatial-computing/   # 空间计算（visionOS、WebXR、Metal 等）
├── specialized/         # 特殊专家（MCP 构建、合规、供应链等）
├── support/             # 支持部门（客服、财务、法务合规等）
├── testing/             # 测试部门（未在首次扫描中完整列出，见 README roster）
├── examples/            # 多 agent 协作示例（如 nexus-spatial-discovery）
├── integrations/        # 各工具的转换输出与说明（claude-code/cursor/aider/…）
├── scripts/             # 核心脚本
│   ├── convert.sh       # 将 agent 转换为各工具格式（支持 --parallel / --tool）
│   └── install.sh       # 交互式安装器，自动检测已装工具并安装（支持 --tool / --no-interactive / --parallel）
├── .github/             # CI 工作流、Issue/PR 模板
├── README.md            # 项目主文档 + 完整 agent 名册
├── CONTRIBUTING.md      # 贡献指南（英文）
├── CONTRIBUTING_zh-CN.md# 贡献指南（中文）
└── AGENTS.md            # 本文件
```

注意：`integrations/` 内除各工具 README 外，大部分转换产物由 `scripts/convert.sh` 生成，**不应手工编辑生成文件**；用户在本地运行 convert 后的输出已被 gitignore。

## 命名与文件约定

- Agent 文件名格式：`<category>/<category>-<agent-slug>.md`，如 `engineering/engineering-code-reviewer.md`；游戏子目录例外，直接放在 `game-development/<engine>/` 下。
- 每个 agent 文件必须包含 YAML frontmatter：`name`、`description`、`color`、`emoji`、`vibe`（一行人设钩子），可选 `services`（声明外部服务依赖，含 name/url/tier）。
- Agent 正文的章节顺序与分组有语义意义：**Persona**（Identity & Memory、Communication Style、Critical Rules）与 **Operations**（Core Mission、Technical Deliverables、Workflow Process、Success Metrics、Advanced Capabilities）分开组织。`convert.sh` 依赖这些章节标题将 agent 拆分为工具特定格式，**修改章节标题需谨慎**，会影响转换脚本的解析。

## 核心工作流

### 新增 agent

1. 在对应分类目录创建 `.md` 文件（新分类需先开 Discussion 讨论）
2. 遵循 CONTRIBUTING.md 中的模板结构（frontmatter + Persona/Operations 章节分组）
3. 至少包含 2-3 个具体代码/模板示例、可度量的成功指标、步骤化工作流
4. 在本地用真实场景测试
5. 提交 PR：分支命名 `add-agent-name`，commit 格式 `Add [Agent Name] specialist`

### 修改 agent 或脚本后重新生成分发文件

```bash
./scripts/convert.sh                    # 串行重新生成全部工具格式
./scripts/convert.sh --parallel         # 并行（更快，输出顺序不定）
./scripts/convert.sh --tool cursor      # 只重新生成某个工具
./scripts/install.sh                    # 交互式安装到本机已检测的工具
```

注意：转换产物不应提交进仓库（已被 gitignore），PR 中不要包含生成文件。

### 脚本规范

- 脚本为 Bash（`scripts/*.sh`），macOS/Linux 兼容，注意 `--parallel` 时使用 `nproc`/`sysctl -n hw.ncpu` 或默认 4 个 job。
- 有 lint 脚本 `scripts/lint-agents.sh`，修改 agent 后可运行校验格式。

## 贡献规则要点

- 一个 PR 的最佳粒度是**一个 Markdown 文件**（新增或改进单个 agent）。
- 批量修改既有 agent、新增目录/脚本/CI/站点生成器等架构级变更，必须先开 GitHub Discussion 达成共识，否则会被关闭。
- 提交生成产物（`_site/`、转换后的 agent 文件）的 PR 会被直接关闭。
- Agent 设计要求：窄而深的专长、鲜明的个性与语气、具体可运行的代码示例、可度量指标；避免"通用助手"式人设。
- 声明外部服务依赖时，agent 剥离 API 调用后仍应是有用的完整人设；不要把厂商文档复制进 agent 文件。
- Qwen Code 兼容性：正文支持 `${variable}` 模板；Qwen 只使用 `name`/`description` frontmatter 字段。

## 文档语言

README 与 agent 文件以英文为主；`CONTRIBUTING_zh-CN.md` 为中文版贡献指南。新增内容默认使用英文，面向中国市场的 agent（如 Baidu SEO、WeChat、Xiaohongshu 相关）内容可包含中文平台术语，但结构章节保持英文。

## Git 约定

- 分支命名：`add-agent-name`（新增 agent）；修复类可用 `fix-<topic>`
- Commit 信息：`Add [Agent Name] specialist` 格式
- PR 标题：`Add [Agent Name] - [Category]`，并使用 `.github/PULL_REQUEST_TEMPLATE.md` 模板填写动机与测试情况
