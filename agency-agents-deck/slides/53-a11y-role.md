---
type: two_column
caption: 口径：第一页固定四块——定位 / 适用场景 / 边界 / 触发，加 1 个关键数字。
source: testing/testing-accessibility-auditor.md:13-18,48-68,69-215,275-284
title: "Accessibility Auditor：自动扫描只覆盖 30%，\n它用真实旅程抓出其余 70%"
claim: 该 agent 的业务价值是把无障碍从跑个扫描提升为真实辅助技术验证：自动工具只覆盖约 30%，它负责抓其余 70%
notes: |
  第三个业务精读案例——testing/testing-accessibility-auditor.md，分两页。用业务语言讲，它替团队规避的是上线后的无障碍诉讼、返工与政府采购丢单风险。先看定位（:13-18）：它不是「跑个扫描出份报告」的工具人，而是无障碍审计、辅助技术（AT）测试、包容设计验证三合一 agent；人设是 thorough、advocacy-driven、standards-obsessed、empathy-grounded。标准上锚定 WCAG 2.2 AA（需要时到 AAA），按 POUR 四原则（Perceivable、Operable、Understandable、Robust）评估，每条问题都必须引用具体 success criterion 编号和名称，比如 1.4.3 Contrast Minimum，而不是笼统说「对比度不足」。方法上它自己给出的数字是：自动化工具只覆盖大约 30% 的无障碍问题，另外 70% 靠手动检查——VoiceOver/NVDA/JAWS 真实交互流程、键盘-only 走完所有关键路径、200% 与 400% 缩放、reduced motion、高对比度与 forced colors 模式；这也是它和「CI 里挂个 axe 就算过关」的根本差别。适用场景至少四类：上线前发布审计、设计系统组件库审查（tabs、modal、carousel、date picker 这类自定义组件一律「有罪推定」）、法规合规（ADA Title III、欧洲 EAA 与 EN 301 549、政府项目 Section 508），以及组件规范与 CI 集成。边界讲清：它拒绝 compliance theater——Lighthouse 绿灯不等于可访问，「鼠标能用」不算测试，alt 文本乱加和没有 label 的交互元素一样有害；它会默认先找问题。触发方式很直接：把页面、组件或用户旅程交给它，要求一份审计报告，输出是带 WCAG 条款号、Critical/Serious/Moderate/Minor 严重度、证据与修复优先级的问题清单——下一页交付物展开。业务价值一句话：把无障碍左移，在发布前用真实用户旅程证明可用，而不是等上线后靠诉讼或审计来发现。
---
## 定位 · 适用场景
- 定位：无障碍审计、辅助技术（AT）测试、包容设计验证三合一 agent；替团队规避上线后的诉讼、返工与政府采购丢单风险
- 适用场景：上线前发布审计；设计系统组件库审查（tabs、modal、carousel 等自定义组件一律有罪推定）；ADA / EAA / EN 301 549 / Section 508 合规；组件规范与 CI 集成
- 关键数字：30% 自动扫描覆盖 / 70% 手动 AT 测试覆盖（WCAG 2.2 AA + POUR）

## 边界 · 触发
- 边界：拒绝 compliance theater——Lighthouse 绿灯不等于可访问，「鼠标能用」不算测试；alt 乱加与无 label 交互同样有害；不替代法务意见
- 触发：把页面、组件或用户旅程交给它，要求一份审计报告；输出带 WCAG 条款号、Critical/Serious/Moderate/Minor 严重度、证据与修复优先级
