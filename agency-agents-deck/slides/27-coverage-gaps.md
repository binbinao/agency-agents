---
type: statement
title: 默认检查不覆盖全部 162 个 agent：三个边界并存
claim: zk-steward YAML 瑕疵、lint 全量漏 13 个、CI 漏 academic——读源码并实跑才能发现
notes: |
  这一页讲仓库现状里的三个边界，不是攻击仓库，而是告诉你「默认检查通过」不等于「全部 162 个文件都被验证过」。第一个边界在 specialized/zk-steward.md 第 3 行：description 里写了 Default perspective 加冒号再跟 Luhmann，冒号后带空格却没加引号，严格 YAML 解析器会报错，所以 162 个文件里只有 161 个能严格解析（第 23 页图表的分母就是 161）；但 scripts/convert.sh 第 88–94 行的 get_field 用 awk 按行匹配「字段名加冒号空格」取值，绕开 YAML 解析器，所以转换实测仍产出 162 个产物。第二个边界在 scripts/lint-agents.sh 第 13–25 行：AGENT_DIRS 只列 11 个部门目录，缺 academic（5 个）和 sales（8 个），全量 lint 实测只扫 149 个文件，漏 13 个。第三个边界在 .github/workflows/lint-agents.yml 第 4–17 行：pull_request 的 paths 与获取变更文件的 glob 都列了 sales 却漏了 academic，而且只 lint PR diff 里变更的文件，不做全量巡检。实测基线是 ./scripts/lint-agents.sh → 0 error(s)、55 warning(s)、149 files——这个「通过」只覆盖 149/162。最后落到方法：这些问题 README 不会写，只有读 convert.sh、lint-agents.sh 和 workflow 源码并实跑才能发现；本 deck 如实记录仓库现状，不粉饰也不擅自修改源仓库。第 4 章会用 3 页把 lint 覆盖盲区展开，这里先记住「三个边界」。
---
① zk-steward 的 description 含未加引号冒号：严格 YAML 解析失败（161/162），awk 仍转出 162 个；② lint 只列 11 个目录：149/162，漏 academic 5 个 + sales 8 个；③ CI paths 含 sales 缺 academic，且只查 PR diff。
