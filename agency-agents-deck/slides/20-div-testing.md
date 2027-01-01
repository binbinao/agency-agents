---
type: table
caption: 口径：testing/ 目录 8 个 agent；末行为其余 3 个汇总。
source: README.md 名册；testing/ 目录（2026-12-21）
title: testing：8 个 agent 专做验证与质量判断
claim: testing 的 8 个 agent 用无障碍审计、API 与性能测试、视觉证据和结果分析充当上线前的质量闸门，而不是交付业务功能
notes: |
  最后一站 testing，8 个 agent，共同点很鲜明：都不写业务代码，只做验证与质量判断，而且多数默认带着怀疑态度开工。前三个是专项测试：Accessibility Auditor 按 WCAG 2.2 AA 与 POUR 四原则审计，自动扫描之外必做 VoiceOver/NVDA/JAWS 屏幕阅读器与键盘导航手测，违规引用具体成功准则——它是第 5 章第 3 个精读对象（页 53–54）；API Tester 覆盖端点功能、性能、安全与契约测试，指标 95%+ 端点覆盖、90% 测试进 CI/CD、全量套件 15 分钟内跑完；Performance Benchmarker 用 k6 建基线、压 10× 负载，盯 LCP<2.5s、FID<100ms、CLS<0.1。后两个是证据型 QA，也是这个部门最有辨识度的人设：Evidence Collector 的 vibe 是「截图至上」，默认首批实现至少 3–5 个问题，「零问题」和 A+/98 分被视为幻想报告的红旗，每个结论要 Playwright 截图（桌面/平板/手机）与 test-results.json 佐证；Reality Checker 是最后一道防线，默认结论 NEEDS WORK，没有压倒性跨设备截图与用户旅程证据不签 production ready，并交叉复核 QA 结论与实现。最后三个偏分析与流程：Test Results Analyzer 把结果转成缺陷趋势与 go/no-go；Tool Evaluator 用加权评分、TCO/ROI 与安全性评估选工具；Workflow Optimizer 用 Lean/Six Sigma 消瓶颈并自动化流程。8 个文件都在 testing/ 下。到这里 13 个部门名册翻完：你已经有了一张 162 个 agent 的地图。下一页合上地图、拿起解剖刀——先问：一份 .md 到底由什么构成，谁在解析它？
---
| Agent | 职责 / 范围 | 指标 / 边界 |
| :--- | :--- | :--- |
| Accessibility Auditor | WCAG 2.2 AA 与 POUR 审计；屏读/键盘手测 | 违规引用具体成功准则并分级 |
| API Tester | 端点功能、性能、安全与契约测试 | 95%+ 端点覆盖；90% 测试进 CI；15 分钟内跑完 |
| Performance Benchmarker | k6 建基线、压 10× 负载，盯 Core Web Vitals | LCP < 2.5s、FID < 100ms、CLS < 0.1；95% 达 SLA |
| Reality Checker | 上线前最后防线；交叉复核 QA 与实现 | 默认判 NEEDS WORK；无压倒证据不签 production ready |
| Evidence Collector | 首批实现默认 3–5 个问题；Playwright 截图佐证 | 「零问题」与 A+/98 是幻想报告红旗 |
| 其余 3 个 | Test Results Analyzer；Tool Evaluator；Workflow Optimizer | 缺陷趋势；TCO/ROI；Lean/Six Sigma 自动化 |
