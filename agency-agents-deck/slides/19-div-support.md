---
type: table
caption: 口径：support/ 目录 6 个 agent；每行一个角色。
source: README.md 名册；support/ 目录（2026-12-21）
title: support：6 个 agent 管客服、分析、财务与法务
claim: support 是面向业务运营的支持部门，6 个 agent 把客服、财务、法务、报告与基础设施拆成各自的专职角色，远不止客服
notes: |
  第十二站 support，6 个 agent，最容易被误读成纯客服。真正管一线客服的只有 Support Responder：覆盖邮件、聊天、电话、社媒与应用内消息，目标首响 <2 小时、85% 一次解决，按 P1–P4 分级路由与升级；它也出现在 examples/nexus-spatial-discovery.md 的 8 agent 协作案例里，负责第 6 节 Customer Support Blueprint——定义 Explorer/Builder/Command 三档 SLA（首响 48 小时到 30 分钟、P1–P4 分级），并把产品自身的 AI 能力做成空间工作区内的产品内支持节点。其余 5 个分别管：数据分析与 KPI 报告（Analytics Reporter）、预算与现金流（Finance Tracker）、多法域合规与合同（Legal Compliance Checker）、高管 3 分钟摘要（Executive Summary Generator）、99.9%+ 可用性的基础设施运维（Infrastructure Maintainer）。换句话说，support 覆盖的是后台运营与支持职能：让公司的账、法务、数据、汇报与系统稳定运行。来源：support/ 目录下 6 个 agent 文件。名册只剩最后一站 testing。
---
| Agent | 职责 / 范围 | 指标 / 边界 |
| :--- | :--- | :--- |
| Support Responder | 邮件/聊天/电话/社媒/应用内消息支持 | 首响 <2 小时；85% 一次解决；P1–P4 升级 |
| Analytics Reporter | 实时 KPI 仪表盘、归因与预测模型 | 数据质量校验；可执行建议 |
| Finance Tracker | 预算/差异分析、季度预测、现金流与 ROI | 合规校验与审计轨迹；职责分离 |
| Legal Compliance Checker | GDPR / CCPA / HIPAA / SOX 合规 | 多法域校验；跨境数据传输与审计准备 |
| Executive Summary Generator | SCQA/金字塔原理压缩长材料 | 5 段式摘要；高管 3 分钟抓住要点 |
| Infrastructure Maintainer | 监控告警、备份灾备、IaC 与成本优化 | 99.9%+ 可用；最小权限与 MFA |
