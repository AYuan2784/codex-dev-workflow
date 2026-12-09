# 通用 AI 编码工程规范包

版本：1.0 · 核实日期：2026-09-20 · 默认语言：中文
定位：用于新代码仓库的工程约定，不是业务脚手架、官方标准或“复制后自动上线”的系统。
规范为本次需求原创整理；外部项目仅作评估和参考，未整包复制它们的规则或代码。

## 如何放进新项目
1. 将本包内容放到项目根目录。已有同名文件必须人工/Agent 逐段合并，不能覆盖；本包故意不用 README.md 作为说明文件名。
2. 把 PRD、ProjectIR 和现有代码交给编码 Agent；使用另外提供的 `初始化提示词.md` 初始化项目事实和命令。
3. 保留 AGENTS.md 主入口与 CLAUDE.md 兼容入口；不要为 Windows 创建符号链接。
4. 根据任务读取主题规范。没有前端、数据库或 LLM 的项目不加载对应文件；无需创建不存在的架构。
5. 验证规则是否实际被工具加载；具体方式见 `docs/engineering/adoption.md`。

## 包含什么
- AGENTS.md：通用底线、命令查找、按任务读取路由、验证与交付约定。
- CLAUDE.md：通过 `@AGENTS.md` 引入同一份主入口。
- PROJECT_CONTEXT.md：需要从实际仓库识别的事实与命令，不预设技术栈。
- docs/engineering：Git、解耦、并发、测试、CI/CD、安全、API、数据、依赖配置、可观测性、前端、Agent 工作流与采纳说明。
- docs/adr、templates：决策记录、PR 描述和规范例外模板。
- tools：可选、仅依赖 Python 3.11+ 标准库的门禁命令运行器及自测；业务代码无需使用 Python。
- templates/ci：未启用的 GitHub Actions / GitLab CI 示例。启用前填真实工具链、安装命令和固定依赖引用。

## 哪些可直接用，哪些需要适配
文档中的通用安全与工程约定可以立即采用；项目命令、运行时、性能预算、部署地址不能由通用模板替你决定。
主题文档的“建议默认”允许有依据地调整；非适用项记录 N/A，别为了模板增加基础设施。

门禁运行器不等于 lint、测试或安全扫描器：它只执行你配置的真实检查工具，传播失败并限制运行时间。
它不是沙箱，也不能验证审查人身份，不能自动配置分支保护，不能阻止有权限的人修改门禁本身。
将门禁配置、脚本、CI 和权限规则纳入独立审查；服务端保护措施必须在托管平台另外启用。

## 可选门禁接入
在已有可用 Python 3.11+ 的开发/CI 环境中：

```text
python -m unittest discover -s tools -p test_engineering_gate.py -v
```

这只测试附带运行器，不是项目业务测试。
将 `templates/quality-gates.example.json` 复制为根目录 `quality-gates.json`，填实际检查命令，再运行：

```text
python tools/engineering_gate.py --validate-only
python tools/engineering_gate.py
```

配置中空命令会失败，不会显示“全部通过”。`--validate-only` 只校验配置，不执行业务检查。
PowerShell 中使用已安装并指向 Python 3.11+ 的 `python` 或 `py -3.11`；不自动更改执行策略或系统 PATH。
无需门禁运行器时可以不采纳 tools；用已有任务运行器实现同样要求即可。

## 已验证范围
见 `docs/engineering/validation.md`。本包没有连接或修改你的仓库、CI、分支保护、生产环境。
外部模板核实与官方工具行为见 `docs/engineering/sources.md`。
