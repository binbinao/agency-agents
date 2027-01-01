---
type: table
caption: 口径：engineering/ 目录 26 个 agent；末行为其余 21 个专才。
source: README.md 名册；engineering/ 目录（2026-12-21）
title: engineering：26 个 agent 覆盖软件生命周期主干
claim: engineering 是第三大部门，26 个 agent 覆盖架构、实现、安全、运维与文档的软件生命周期主干
notes: |
  第三站 engineering：26 个 agent，13 个部门里排第三（仅次于 marketing 29、specialized 28），来源是 engineering/ 目录下 26 个带 frontmatter 的 .md。前 5 条是软件生命周期的骨架：Software Architect 负责系统设计与 DDD，要求每个决策写明 trade-off；Backend Architect 管数据库架构、API 与云基础设施；Frontend Developer 做 React/Vue/Angular 的 UI 与性能优化；Security Engineer 做威胁建模、漏洞评估、安全代码审查与安全架构；SRE 用 SLO、错误预算、可观测性与混沌工程守住线上可靠性。重点是第 6 条：剩下 21 个不只是通用开发角色，还有大量领域专才——嵌入式固件（ESP32/RTOS）、Solidity 合约（EVM/gas）、微信小程序、飞书集成、威胁检测、AI 数据修复、Filament 后台优化等，把 engineering 从「写代码」延伸到具体硬件、链上、平台生态与安全运营。对应文件如 engineering/engineering-software-architect.md、engineering-backend-architect.md、engineering-frontend-developer.md、engineering-security-engineer.md、engineering-sre.md。下一页 game-development：它会给「目录结构」这个主题一个意外。
---
| Agent | 职责 / 范围 | 指标 / 边界 |
| :--- | :--- | :--- |
| Software Architect | DDD、架构模式与系统设计选型 | 每个决策写明 trade-off |
| Backend Architect | 数据库架构、API 与云基础设施 | 撑起后端与微服务骨架 |
| Frontend Developer | React / Vue / Angular UI 与性能优化 | 响应式、可访问、易维护 |
| Security Engineer | 威胁建模、漏洞评估与安全审查 | 串成上线前防线并响应事件 |
| SRE | SLO、错误预算、可观测性与混沌工程 | 可靠性是特性，持续减 toil |
| 其余 21 个 | Code Reviewer；Database Optimizer；DevOps 等 21 个专才 | 嵌入式固件、Solidity、小程序、飞书集成等 |
