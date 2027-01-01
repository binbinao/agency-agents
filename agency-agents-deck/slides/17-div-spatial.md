---
type: table
caption: 口径：spatial-computing/ 目录 6 个 agent；每行一个角色。
source: README.md:242-247；spatial-computing/ 目录（2026-12-21）
title: spatial-computing：6 个 agent 覆盖 XR 与 Metal
claim: spatial-computing 聚焦空间计算与 Apple 原生栈：XR、visionOS、Metal 与终端集成
notes: |
  第十站 spatial-computing，6 个 agent，与 project-management、support 同为 6 个，在 13 个部门里偏小。它们都在 convert.sh 的 13 个 AGENT_DIRS 里会被一起分发，lint-agents.sh 的 11 个目录也包含 spatial-computing，所以这 6 个文件会被自动检查。结构记法：1 个空间交互架构 + 2 个 Apple 原生渲染与 visionOS 工程师 + 1 个 WebXR 开发者 + 1 个座舱交互专才 + 1 个终端基础设施专才。最值得讲的是 XR Interface Architect：examples/nexus-spatial-discovery.md 里 8 个并行协作 agent 之一，独立负责第 9 节 Spatial Interface Architecture——数据朝用户流动的 3D 节点拓扑、120 度 Focus Arc、三层景深与 7 种 agent 状态；跨 agent 共识中主张「调试是空间计算的杀手级用例、语音是空间计算的命令行」。其余 5 个各守一段：visionOS Spatial Engineer 面向 visionOS 26 的 SwiftUI 体积界面、Spatial Widgets 与 Liquid Glass；macOS Spatial/Metal Engineer 经 Compositor Services 与 RemoteImmersiveSpace 把 macOS 图渲染流到 Vision Pro，硬指标 25k 节点 90fps；XR Immersive Developer 做 WebXR 浏览器与头显兼容；XR Cockpit Interaction Specialist 做固定视角座舱控制与压制晕动；Terminal Integration Specialist 用 SwiftTerm 补终端仿真、SSH 与文本渲染。来源 spatial-computing/ 下 6 个 agent 文件、README 名册第 242-247 行、examples/nexus-spatial-discovery.md 第 9 节与第 815-847 行。第 5 章 nexus 案例会再遇到 XR Interface Architect。
---
| Agent | 职责 / 范围 | 指标 / 边界 |
| :--- | :--- | :--- |
| XR Interface Architect | 空间 UI/UX：HUD、浮动面板与交互区 | touch/gaze+pinch/手柄；舒适区降眩晕；nexus 参与者 |
| visionOS Spatial Engineer | visionOS 26 体积界面、SwiftUI WindowGroup | Liquid Glass、RealityKit、VoiceOver 无障碍 |
| macOS Spatial/Metal Engineer | Swift + Metal、Compositor Services | 25k 节点 90fps 流向 Vision Pro |
| XR Immersive Developer | WebXR：Three.js、A-Frame、Babylon.js | 手部追踪与物理；Quest / Vision Pro / HoloLens |
| XR Cockpit Interaction Specialist | 3D 网格座舱控件与仪表盘 | 坐姿锚定与约束驱动控制压制晕动 |
| Terminal Integration Specialist | SwiftTerm：VT100/xterm、UTF-8 | 嵌入 SwiftUI；桥接 SSH；VoiceOver |
