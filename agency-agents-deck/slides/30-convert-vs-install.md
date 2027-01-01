---
type: image
image: assets/convert-install-pipeline.png
alt: 单向数据流：13 个部门 162 个 agent .md 经 convert.sh（10 种转换目标）写入 integrations/，再由 install.sh（ALL_TOOLS 12 种）复制到工具配置目录；只有 install 会产生本机副作用
caption: "口径：convert 只写 integrations/（gitignore），install 才分发 12 种工具；只有 install 有本机副作用。\n来源：scripts/convert.sh:26；scripts/install.sh:105"
title: 两个脚本一条单向数据流：convert 只写 integrations/，install 才分发到工具目录
claim: convert.sh 把 13 个部门的 162 个 agent 转成 10 种格式的 integrations/ 产物且从不碰用户配置；install.sh 分发 12 种工具——Claude Code / Copilot 直接复制源 .md，其余工具读取 integrations/ 产物，只有它会产生本机副作用
notes: |
  这一页把分发流水线的职责边界钉死。数据流只有单向两段：agent.md → integrations/ → 工具配置目录。第一段 convert.sh：读 AGENT_DIRS 列出的 13 个部门目录（scripts/convert.sh:65-68），用 awk 解析 frontmatter 与正文，默认写到仓库根 integrations/<tool>/（convert.sh:62），脚本第 26 行注释写明 never touches user config dirs。它覆盖 10 种转换目标：antigravity、gemini-cli、opencode、cursor、aider、windsurf、openclaw、qwen、kimi、omp——Claude Code 和 GitHub Copilot 直接用原生 .md，所以没有转换步骤。输出目录可用 --out 重定向（convert.sh:572），实测转 Cursor 时 --out 指到 .scratch 里，162 个 agent 生成 162 个 .mdc 文件。第二段 install.sh：ALL_TOOLS 12 种（scripts/install.sh:105），启动先 check_integrations()，没有 integrations/ 就报错让你先跑 convert（install.sh:126-131）。容易讲错的细节：其中 10 种确实读 integrations/<tool>/ 产物再复制到本机或当前项目目录；claude-code 和 copilot 的 installer（install.sh:303、321）则直接遍历仓库 13 个部门，拷原始 .md 到 ~/.claude/agents 和 ~/.github/agents + ~/.copilot/agents——因为这两种工具不需要格式转换。所以只有 install 会写 HOME 或 $PWD 下的配置，且会探测已安装工具或弹交互复选框。最后为什么产物不提交：.gitignore 第 69–82 行把 integrations/ 下各工具的生成文件全部排除，只保留 scripts/ 和 integrations/*/README.md，因为产物是 convert 可随时重生成的派生物。于是流程可重复：convert 一次生成全套产物，install --tool 或交互多次分发到多种工具，互不污染源仓库。下一页看这 10 个目标怎么在输出形态上分成 6 + 4。
---
