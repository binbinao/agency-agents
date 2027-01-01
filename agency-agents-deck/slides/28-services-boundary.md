---
type: quote
quote: "The test: is this agent for the user, or for the vendor? An agent that solves the user's problem using a service belongs here. A service's quickstart guide wearing an agent costume does not."
attribution: CONTRIBUTING.md:215-217 · External Services
title: services 把外部依赖写成边界，但转换后下游看不见它
claim: 仓库为外部服务留了 services 字段，目前仅 1 个 agent 使用，其余 161 个 agent 零外部依赖声明
notes: |
  第 2 章最后一页，讲 services 的定位：它是「声明」，不是「运行时依赖」。仓库在 CONTRIBUTING.md:203-217 给外部服务留了可选字段，但全仓 162 个 agent 里只有 marketing/marketing-carousel-growth-engine.md 一个文件真的写了 services（第 5-11 行声明 Gemini API 和 Upload-Post，两个 tier 都是 free），剩下 161 个 agent 零外部依赖声明。规则有四条：① 用了外部 API/平台/SaaS 就必须在 frontmatter 里声明；② agent 必须能独立成立——把 API 调用剥掉后，底下还得有有用的人设、工作流和专长；③ 不要复制厂商文档，引用而不是复述，agent 文件要像 agent，而不是厂商的 getting-started 指南；④ 优先选带 free tier 的服务，方便贡献者测试。判断标准只有一句：is this agent for the user, or for the vendor? 最后强调一个现状：声明 ≠ 运行时依赖，而且转换器根本不输出 services 字段。convert.sh 的 10 个转换函数没有一个读取或写入 services；以 cursor 为例，convert_cursor（scripts/convert.sh:229-250）只写 description、globs、alwaysApply 三个字段，实测转换 162 个 agent 后，carousel-growth-engine.mdc 的 frontmatter 里已经看不到 services，下游工具只能从正文里看到 Gemini/Upload-Post 的字样，拿不到结构化的 name/url/tier。所以这个字段目前更像仓库内的贡献者约定和自我审计边界，而不是被流水线消费的依赖清单；若想让宿主感知依赖，需要改转换器并同步 10 个目标。第 2 章到此结束：你已解剖完一份 .md，也知道它在哪会被解析、在哪会被放过。下一页进入第 3 章——把这份文件真正送进流水线。
---
