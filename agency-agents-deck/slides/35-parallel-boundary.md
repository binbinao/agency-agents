---
type: image
image: assets/parallel-boundary.png
alt: convert.sh --parallel 的并发边界：antigravity、gemini-cli、opencode、cursor、openclaw、qwen、omp 共 7 个各写独立目录可并行；aider 的 CONVENTIONS.md 与 windsurf 的 .windsurfrules 共享单文件必须串行
caption: "口径：输出路径是否共享决定并发边界；7 个独立目录工具并行，aider / windsurf 共享单文件串行；日志写 mktemp 后按序 cat。\n来源：scripts/convert.sh:610-632"
title: --parallel 只并行 7 个独立目录工具，aider/windsurf 共享单文件必须串行
claim: 并行边界由输出路径是否共享决定：7 个各写独立目录的工具可并行，2 个单文件聚合工具只能串行
notes: |
  这一页讲 convert.sh 的 --parallel 到底并行什么、不并行什么。容易误解为 --parallel 让 10 个目标全都同时跑，其实脚本里写死了一份并行名单（convert.sh:610）：antigravity、gemini-cli、opencode、cursor、openclaw、qwen、omp，共 7 个，每个工具写到 integrations/<tool>/ 下自己的独立目录，进程之间没有共享写入路径，所以可以用 xargs -P 并发调用脚本自身 --tool <t> --out <out>。aider 和 windsurf 不在名单里，因为它们是单文件聚合格式：把所有 agent 依次追加到同一个 CONVENTIONS.md 或 .windsurfrules（convert.sh:453-454,481-519），并发写同一个文件会交错、丢内容，所以主流程在并行批次结束后用串行 for 循环按 aider、windsurf 顺序跑（convert.sh:622-632），最后统一 cp 到输出目录（convert.sh:660-670）。第二层是日志：7 个子进程的 stdout/stderr 各自重定向到 mktemp -d 下的 <tool> 文件（convert.sh:612-617），父进程等全部结束后按列表顺序 cat（:618-620），终端输出不交错，最后 rm -rf 临时目录。注意并行分支不聚合转换总数，结尾提示 total conversions not aggregated（:673-674），因为这个计数只来自串行的 aider/windsurf。并行度由 --jobs 控制，默认调用 parallel_jobs_default（:567）：先试 nproc，再试 sysctl -n hw.ncpu，都拿不到就回退 4（:77-82）。最后一个容易忽略的点：并行分支条件是 use_parallel 且 tool == all（:608），所以 --tool cursor --parallel 并不会并发，而是走 else 串行循环（:633-658），因为只有一个目标可跑。结论就是安全边界：输出各写各的目录才能并行，共享同一个单文件就必须串行。下一页往上游退一步：convert.sh 扫哪些文件、怎么读 frontmatter？
---
