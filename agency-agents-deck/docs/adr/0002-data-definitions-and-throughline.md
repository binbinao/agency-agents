# 0002: 统一 agent 数与工具数口径，throughline 用 "11+ 种工具"

- **Date:** 2026-12-21
- **Status:** accepted

## Context

访谈早期口头口径为 "181 个专家 / 11 种工具"，经仓库核实不准确：

- 实际 **162 个** agent `.md`（13 个部门；README 名册链接覆盖 162=162；`convert.sh --tool cursor` 实测转出 162 个）。早期 181 是把部门内 README 等非 agent md 计入。
- 工具数三套口径并存：README「Supported Tools」列 **11 种**；`install.sh` 的 `ALL_TOOLS` 实装 **12 种**（多 `omp`）；`convert.sh` 对 **10 种**做转换（Claude Code、GitHub Copilot 原生 `.md` 无需转换）。
- `lint-agents.sh` 只扫描 11 个部门（缺 academic、sales），实测覆盖 149 个文件、0 error / 55 warning。

## Decision

- 数字口径固定：**162 个 agent、13 个部门**；页面一律不写 181/140+。
- 工具数按上下文写精确口径：README 11、`install.sh` 12、`convert.sh` 10；需要概括时写 **"11+ 种工具"**。
- Throughline 定为：**"一个 Markdown 仓库如何变成 11+ 种工具里可用的 162 个专家：格式、流水线、质量门槛"**。
- 工具口径差异、lint 扫描缺 2 个部门、zk-steward YAML 瑕疵都作为"仓库现状事实"如实进 deck，不粉饰。

## Consequences

- 后续所有 slide claim 引用数字时以本 ADR 为准；出现新统计需重新实测并更新本 ADR。
- "11+ 种工具" 允许页面中出现 12 种安装目标的说明，不代表夸大。
- 读者（演讲者本人）能学到真实仓库的边界与瑕疵，符合深度学习目标。

## Alternatives considered

- **保留 "11 种工具"**：踩 README 与 install.sh 不一致的坑，未选。
- **写 "12 种工具"**：convert.sh 只做 10 种，也不完全准确，未选。
- **保留 181 个**：与实测不符，未选。
