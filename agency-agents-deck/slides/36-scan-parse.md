---
type: bullets
caption: 口径：AGENT_DIRS 13 个部门；awk get_field/get_body 解析，不做 YAML 校验。
source: scripts/convert.sh:65-68,88-106,527-555；.scratch/agency-agents/repo-facts.md
title: 扫描只看 13 个部门，解析用 awk 而非 YAML parser
claim: 转换范围与解析方式都是显式约定：固定目录清单 + awk 字段提取，不做自动发现，也不校验 YAML
notes: |
  这一页讲 convert.sh 的两个底层约定：扫哪些文件、怎么读 frontmatter。第一，范围写死：AGENT_DIRS 数组只列 13 个部门目录（scripts/convert.sh:65-68），所以 strategy/、examples/、docs/ 里的 Markdown 永远不会进入转换流程——不是靠排除规则，而是根本不在清单里。好处是行为可预测；代价是清单只此一份不够，lint-agents.sh 和 CI 的 paths 各自又写了一份目录清单，才出现页 27 讲的 149/162 盲区与 CI 漏 academic。第二，扫描顺序：每个部门内用 find -name "*.md" -type f -print0 配合 sort -z 按路径排序（convert.sh:555），保证每次输出顺序一致、可 diff。准入只做两条检查：head -1 必须是 ---，否则跳过 QUICKSTART.md 这类非 agent 文档；再用 get_field 取 name，取不到就跳过，两条都过才 count++（convert.sh:531-539）。第三，解析不是 YAML parser：get_field 用 awk 在第一个 frontmatter 块里匹配行首的 "<field>: "，打印冒号后的整行后 exit，只取首个匹配、不处理续行、缩进或引号（convert.sh:88-94）；get_body 用 awk 数 --- 分隔线，跳过第一个块并丢弃所有 --- 行，把正文原样打印（convert.sh:98-100），不做转义或重写。第四，slugify 把 name 转小写、非字母数字压成单个连字符、去掉首尾连字符（convert.sh:104-106），例如 "Frontend Developer" 变成 frontend-developer，决定所有逐文件产物的文件名。最后讲取舍：不做严格 YAML 解析换来容错——specialized/zk-steward.md 的 description 里有未加引号的冒号，严格解析器会报错，但 awk 照样能提取，实测 convert.sh --tool cursor 转出全部 162 个（见 .scratch/agency-agents/repo-facts.md）；代价是脚本不校验 frontmatter 合法性，字段拼错、YAML 坏掉都会被静默接受，下游工具接管时才发现问题。这正是简单解析换容错、把校验责任留给 lint 的现状。下一页看两个根本不走转换的工具。
---
- AGENT_DIRS 硬编码 13 个部门目录（scripts/convert.sh:65-68）；strategy/、examples/、docs/ 不在清单内，永远不被扫描，新增部门必须手动入表
- 扫描顺序：逐部门 find -name "*.md" -type f -print0 | sort -z 按路径排序，输出可复现（scripts/convert.sh:527-555）
- 准入两条：首行必须是 ---（跳过 QUICKSTART.md 等文档），且 get_field name 非空，否则跳过不计入 count（scripts/convert.sh:531-539）
- get_field 在首个 frontmatter 块内匹配行首 field: ，取冒号后整行即退出；get_body 跳过 --- 行，正文原样输出（scripts/convert.sh:88-100）
- slugify：转小写、非字母数字压成单个 -、去首尾 -；"Frontend Developer" → frontend-developer，决定输出文件名（scripts/convert.sh:104-106）
- 取舍：不解析 YAML 换来容错（zk-steward 含未加引号冒号仍转出，实测 162 个）；代价是不校验合法性，坏字段静默通过
