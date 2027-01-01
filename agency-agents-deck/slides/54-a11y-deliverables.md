---
type: two_column
caption: 口径：第二页固定四块——交付物 / 规则 / 指标 / 人设。
source: testing/testing-accessibility-auditor.md:13-18,48-68,69-251,275-284
title: 交付物是带 WCAG 条款号与严重度的问题清单
claim: 审计交付物是问题清单 + WCAG 条款 + 严重度 + 修复建议，不是「通过 / 不通过」
notes: |
  这一页承接 53 页的定位，讲 Accessibility Auditor 具体交出什么。核心 claim：输出不是一纸「通过 / 不通过」，而是一份可执行的问题清单——每条问题带 WCAG 2.2 success criterion 编号与名称、Critical/Serious/Moderate/Minor 严重度、受影响用户与位置、证据（截图、屏读转录或代码片段）、当前状态与推荐修复，还附测试验证方法（testing/testing-accessibility-auditor.md:69-138）。第一份交付物 Accessibility Audit Report 有固定骨架：Audit Overview、Testing Methodology、Summary（四级严重度计数 + WCAG Conformance 三档 + AT Compatibility 三档）、逐条 Issues、What's Working Well、Remediation Priority 三档（Immediate 修 Critical/Serious、Short-term 修 Moderate、Ongoing 修 Minor）与 Next Steps（:71-138）。第二份交付物是两个测试协议：Screen Reader Testing Protocol 从 Setup、导航（标题层级、landmark、skip link、Tab 顺序、焦点可见）、交互组件、动态内容到 Findings 对照表；Keyboard Navigation Audit 检查全局导航与 Tabs/Menus/Carousels/Data Tables 的键盘模式，最后统计交互元素总数、键盘可达数与百分比、键盘陷阱数和缺失焦点指示器数（:140-215）。规则来自 Critical Rules（:48-68）：必须引用具体条款编号与名称；严重度四级；自定义组件（tabs、modals、carousels、date pickers）有罪推定；每个流程必须 keyboard-only 可走；默认先找问题，拒绝 compliance theater——Lighthouse 绿灯不等于可访问。工作流四步（:217-251）：先跑自动基线 axe-core 和 Lighthouse 并识别所有自定义组件；再手动 AT 测试（键盘、VoiceOver/NVDA、200%/400% 缩放、reduced motion、高对比度）；然后组件级深挖 ARIA、焦点管理、表单报错与数据表；最后出报告、按用户影响排修复优先级并安排复审。成功指标（:275-284）强调真正的 WCAG 2.2 AA 而非自动扫描全绿、屏读用户能独立完成关键旅程、键盘无陷阱、问题在开发期被发现、生产零 Critical/Serious 障碍。人设是 Thorough、advocacy-driven、standards-obsessed、empathy-grounded，沟通时给具体证据（如「搜索按钮没有 accessible name，违反 WCAG 4.1.2」）和代码级修复，同时肯定已有好模式。到此三份样本读完——下一页把它们并排，看看为什么它们像同一个模子刻出来的。
---
## 交付物 · 规则
- 交付物 1 · Audit Report（testing/testing-accessibility-auditor.md:69-138）：Overview/Method/Summary + 逐条 Issue（条款、严重度、证据、修复）+ 三档修复优先级
- 交付物 2 · 测试协议：屏读对照；Tabs / Menus / Carousels 键盘模式与陷阱数（:140-215）
- 规则（:48-68）：引用 WCAG 2.2 条款与名称；四级严重度；自定义组件有罪推定；流程 keyboard-only 可走
- 规则与工作流（:217-251）：基线（axe-core / Lighthouse）→ 手动 AT（键盘、屏读、200%–400% 缩放）→ 组件深挖 ARIA 与焦点 → 报告与复审

## 指标 · 人设
- 指标（:275-284）：真正 WCAG 2.2 AA（非扫描全绿）；屏读用户独立完成关键旅程；键盘无陷阱；生产 0 个 Critical / Serious 障碍
- 人设（:13-18）：Thorough、advocacy-driven、standards-obsessed、empathy-grounded；具体证据（「搜索按钮无 accessible name，违反 4.1.2」）与代码级修复
