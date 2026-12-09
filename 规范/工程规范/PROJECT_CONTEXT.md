# 项目事实与执行命令

状态：未适配。UNSET 是未确认事实，不是让 Agent 自行补造的业务需求。
本文件由已有 PRD、ProjectIR、仓库配置及实际执行证据初始化；无需重做已批准的需求分析。

## 项目边界
| 项目项 | 当前值 | 证据位置 |
| --- | --- | --- |
| 项目目的和最小交付 | UNSET | PRD / issue / 用户本轮要求 |
| 已批准需求 / ProjectIR | UNSET | 文件路径或任务标识 |
| 本阶段不做的内容 | UNSET | 已批准范围 |
| 语言与运行时版本 | UNSET | 实际依赖清单 / 工具链文件 |
| 前后端框架、数据库、队列 | UNSET | 实际清单或明确决策；不存在填 N/A |
| 包管理器与锁文件 | UNSET | 不能仅按文件夹名称猜测 |
| 操作系统与 Shell | UNSET | 分开记录开发机和 CI；Windows 写明 PowerShell / Bash |
| 默认分支与代码托管 | UNSET | 实际仓库配置；不默认 GitHub 或 GitLab |
| CI 平台与部署目标 | UNSET | 实际配置或已批准决策 |
| 业务模块与外部集成边界 | UNSET | 架构文件、目录和接口 |
| 数据敏感性与租户模型 | UNSET | 数据所有者确认 |
| 负责人和高风险审批人 | UNSET | 团队约定 |

## 命令注册表
每行写出真实工作目录、命令、前置条件和验证证据；无此任务填 N/A + 原因。
“发现命令”不等于“已执行成功”；权限禁止执行时写 NOT_RUN。

| 任务 | 工作目录 | 实际命令 | 前置条件 | 状态/证据 |
| --- | --- | --- | --- | --- |
| 安装 / 同步依赖 | UNSET | UNSET | UNSET | NOT_RUN |
| 本地开发启动 | UNSET | UNSET | UNSET | NOT_RUN |
| 格式检查（只读） | UNSET | UNSET | UNSET | NOT_RUN |
| Lint | UNSET | UNSET | UNSET | NOT_RUN |
| 类型 / 编译检查 | UNSET | UNSET | UNSET | NOT_RUN |
| 单元测试 | UNSET | UNSET | UNSET | NOT_RUN |
| 集成 / 契约测试 | UNSET | UNSET | UNSET | NOT_RUN |
| 端到端关键路径 | UNSET | UNSET | UNSET | NOT_RUN |
| 构建 / 打包 | UNSET | UNSET | UNSET | NOT_RUN |
| 密钥扫描 | UNSET | UNSET | UNSET | NOT_RUN |
| 依赖 / 许可证扫描 | UNSET | UNSET | UNSET | NOT_RUN |
| 架构边界检查 | UNSET | UNSET | UNSET | NOT_RUN |
| 本地测试库迁移 | UNSET | UNSET | 仅隔离测试数据库 | NOT_RUN |

## 项目级预算与约束
| 项目项 | 当前值 |
| --- | --- |
| 受影响模块的超时/并发/队列容量 | UNSET：需按真实下游容量确定，不填通用“100并发” |
| 重试责任层、最大尝试次数和总时限 | UNSET：应用配置、SDK 默认重试及编排器一起核对 |
| 单次 Agent Run 成本/Token/耗时上限 | 非 Agent 项目填 N/A；否则 UNSET |
| 自动修复建议起点 | 首次失败后最多 2 次有针对性的修复；不是行业标准，可记录理由调整 |
| 发布审批、回滚/前向修复路径 | UNSET |
| 门禁例外 | 默认无；必须引用 `templates/exception.md` 格式的已审批记录 |

## 规范例外与已知基线
记录规则 ID、理由、负责人、批准证据和到期时间。不要静默覆盖团队规定。
