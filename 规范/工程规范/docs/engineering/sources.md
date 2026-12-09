# 已核实来源与模板选型

核实日期：2026-09-20。只核实页面、README 和指定文件的内容；未对这些第三方仓库执行完整安装、CI 或生产验证。
“存在、可访问”不等于成熟、无风险或具有持续维护承诺；不以 README 的生产级宣传代替独立证据。
本包规范为原创建议，不是下列来源的官方合并版本。

## 官方行为与机制
- [S1] AGENTS.md 开放格式：https://agents.md/ 。规范文件是 Markdown，不要求固定标题；文件命名和作用域仍应看具体工具实现。
- [S2] OpenAI Codex 指令加载：https://developers.openai.com/codex/guides/agents-md 。当前链接重定向到官方学习文档；核实目录发现和默认 32 KiB 合并限制。
- [S3] Claude Code memory / AGENTS.md：https://code.claude.com/docs/en/memory 。核实原生 AGENTS.md 条件、@import、Windows symlink 注意点与上下文加载方式。
- [S4] Pi coding-agent 上游 README：https://github.com/badlogic/pi-mono/blob/main/packages/coding-agent/README.md 。核实上下文文件加载，不假设 Claude 配置与 Pi 互通。
- [S5] GitHub 分支保护：https://docs.github.com/en/repositories/configuring-branches-and-merges-in-your-repository/managing-protected-branches/about-protected-branches 。必需检查、审查和绕过权限要实际配置。
- [S6] GitHub Actions 安全：https://docs.github.com/en/actions/reference/security/secure-use 。最小权限、不可信 PR 执行和完整提交 SHA 固定。
- [S7] Stripe 幂等请求实例：https://docs.stripe.com/api/idempotent_requests 。这是特定供应商行为示例，不把其具体键保存时长等设为所有系统的标准。

## 可借鉴的模板与规范库
| 来源 | 已核实内容 | 采用建议 |
| --- | --- | --- |
| https://github.com/creatyvin/project-template | AGENTS.md / CLAUDE.md、README 列 26 份 Python-first 规范 | 主题覆盖参考；不可无审查照搬 Python、JWT、测试比例等技术决策 |
| https://github.com/vpdiogo/agentic-dev-template | CLAUDE.md、分主题 rules、架构与决策目录；入口大量待填写说明 | 轻量组织骨架；不能当作所有规则已完成 |
| https://github.com/mjvacas/claude_code_template | 原生配置、记忆/交接、安全工具与采纳流程；README 标 beta | Claude 专项环境参考；先审查 hooks、权限和自动安装行为 |
| https://github.com/ivogabriel19/git-github-workflow-skill | Git/PR/分支保护/CI 专项技能与资产模板 | 补 Git/CI，不替代应用架构、并发和数据规范 |
| https://github.com/github/awesome-copilot | GitHub 组织下的社区贡献 instructions、skills、agents 等资源 | 按主题/语言补充；社区贡献不是逐条官方担保，Copilot 路由元数据需按工具适配 |

可直接查看的内容：
- https://github.com/creatyvin/project-template/blob/main/AGENTS.md
- https://github.com/vpdiogo/agentic-dev-template/blob/main/CLAUDE.md
- https://github.com/github/awesome-copilot/blob/main/instructions/github-actions-ci-cd-best-practices.instructions.md

采用第三方文本或代码前确认其许可证与归属要求；不要仅因为能在 GitHub 看到就无条件复制。
本次没有对其他 awesome 合集逐个审计，所以不评价其条目完整性和维护状态。
