---
type: image
image: assets/repo-map-assets.png
alt: 仓库 4 类资产地图：agent 定义与分发脚本为手写入链资产，convert.sh 生成 integrations/ 产物，再由 install.sh 分发到工具目录；文档与案例为手写但不入链
title: 仓库 4 类资产：只有 agent 定义与脚本属于转换流水线
claim: 仓库 = agent 定义 + 分发脚本 + 生成产物 + 文档/案例 4 类；除生成物外均手写，但只有前两类属于转换流水线
caption: "口径：4 类资产中只有 agent 定义与脚本入链，生成物 gitignore。\n来源：AGENTS.md:11-40,67；.gitignore:66-82；CONTRIBUTING.md:263-266"
notes: |
  仓库地图的第一层：不要把所有目录当成同一种东西。拿「会不会进入 convert 构建链路」这把尺子，仓库分成 4 类资产：agent 定义、分发脚本、生成产物、文档/案例；除生成物外都是手写内容，但只有前两类进入流水线。逐行看：① agent 定义是 13 个部门目录里的 162 个 .md，提供人设、规则、交付物和指标，是 convert 唯一的内容输入；② scripts/ 只有 3 个 Bash 脚本（convert.sh 680 行、install.sh 664 行、lint-agents.sh 116 行），负责转格式、安装、校验，是仓库里唯一的手写代码；③ integrations/ 是 convert 的生成物，仓库只保留 11 个工具目录的 README、mcp-memory 和顶层 README，生成文件写在 .gitignore:69-79 里，不要手改也不要提交；④ 文档/案例分入口文档与案例手册：README、CONTRIBUTING.md、CONTRIBUTING_zh-CN.md、AGENTS.md（AGENTS.md:11-40 给目录树，:40 明确 integrations/ 生成文件不应手改，:67 要求 PR 不带转换产物），以及 examples/（4 个 workflow 示例 + nexus-spatial-discovery.md + README）和 strategy/（16 个文件：nexus-strategy、7 个 playbooks、4 个 runbooks、2 个 coordination 模板、EXECUTIVE-BRIEF、QUICKSTART）；它们都是手写资料，但 convert.sh:65-68 的 AGENT_DIRS 只列 13 个部门，所以不参与转换。生成物为什么不留库：AGENTS.md:58-67 说明它可随时重建，入库只会带来产物与源不同步、diff 噪音和合并冲突；CONTRIBUTING.md:263-264 把 committed build output（_site/、转换后的 agent 文件）列入「always close」。注意两个口径：integrations/ 是 11 个工具目录 + mcp-memory + README；examples/ 是 4 个 workflow + 1 个 nexus 案例 + README，不是 5 个 workflow。第 3 章会反复回到「源 → 产物 → 安装」这条边界。
---
