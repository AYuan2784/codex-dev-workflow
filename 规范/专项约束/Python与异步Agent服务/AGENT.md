# AGENT.md — AI 辅助开发工程规范 (Python / FastAPI + LangChain + LangGraph)

> 强制性约束，非建议。违反本文档的产出视为不合格。Code Review 时逐条对照。

---

## 一、核心原则

1. **可运行 ≠ 可交付** — 代码能跑只是起点，必须达生产级质量
2. **可读性是底线** — 命名见名知意，注释解释"为什么"而非"做了什么"
3. **输入默认恶意** — 所有外部输入（HTTP/文件/MQ/环境变量/DB 读出/用户 Prompt/LLM 输出）在验证前均视为有害
4. **并发是默认前提** — 服务端代码从第一行起假设多协程并发，不存在"先同步后加锁"
5. **依赖是债务** — 优先标准库 > 主流库 > 禁止引入边缘库
6. **LLM 不可信** — 模型输出本质是概率生成，必须结构化解析 + 校验 + 边界兜底，禁止把 LLM 原始输出直接落库或透传给下游

---

## 二、架构

- **五层分层**（单向依赖，依赖倒置）：
  1. **Interface**（FastAPI Router）— HTTP/WebSocket 入口，认证、限流、请求/响应模型、流式 SSE 推送
  2. **Application**（Use Case / Orchestration）— 业务用例编排，调用 Agent 层完成 AI 任务，组装领域对象，事务边界
  3. **Agent / AI**（LangGraph + LangChain）— AI 编排核心，见下"Agent 编排层"专节
  4. **Domain**（Entity / Value Object）— 纯业务模型与规则，零框架依赖
  5. **Infrastructure**（Repository / 外部 API / LLM Provider / Vector Store / Checkpointer）— 对接 DB、Redis、第三方 API、LLM、向量库、状态持久化
- Domain 层零框架依赖（不 `import` FastAPI / SQLAlchemy / Pydantic / LangChain）；Infrastructure 层实现 Domain / Agent 层定义的接口（依赖倒置）
- 模块间通过接口通信，不共享数据库表，零循环依赖
- 技术选型：标准库能做就不用依赖；必须引入时记录 ADR

### Agent 编排层（LangGraph + LangChain）

- **LangGraph 负责编排，LangChain 负责组件** — LangGraph 画图（StateGraph），LangChain 提供 LLM / Retriever / Tool / Output Parser / Prompt 等原子能力
- **图即业务流程** — 每个 Agent / 工作流用一个 `StateGraph` 描述，节点（node）是纯函数，边（edge）显式声明流转；复杂分支用 `add_conditional_edges`
- **State 强类型** — 图状态用 `TypedDict` 或 Pydantic model 定义，禁止 `dict` 无类型裸传；状态变更通过返回 partial dict 合并，不在节点内 mutate 共享对象
- **节点单一职责** — 一个节点只做一件事（调 LLM / 检索 / 工具调用 / 路由判断 / 持久化）；节点函数 ≤30 行，复杂逻辑下沉到 Application 或 Infrastructure
- **LCEL 组装链** — 简单线性流程用 LangChain Expression Language（`prompt | llm | parser`）；有循环/条件/多步状态机才上 LangGraph，禁止用 LangGraph 画一条直线
- **工具定义** — `@tool` 装饰器定义工具，描述即契约（docstring 必须清晰说明入参/出参/副作用）；工具入参用 Pydantic 校验；工具内禁止直接操作外部资源，统一走 Infrastructure 接口
- **Checkpointing** — 需要中断恢复 / human-in-the-loop / 多轮记忆的图必须配置 `Checkpointer`（Redis/Postgres），checkpoint key 含 `thread_id` + `user_id` 隔离，禁止跨用户串状态
- **流式输出** — 长任务用 `graph.astream` / `astream_events` 推送 token 级流，FastAPI 用 `StreamingResponse` (SSE) 透传；流必须可被客户端中断取消（`asyncio.CancelledError` 处理）
- **人机协作** — LangGraph `interrupt` 节点用于需人工审批的危险操作（发邮件/改数据/扣款），审批结果通过 `Command(resume=...)` 注入，审批记录落库

---

## 三、安全（零容忍）

- **输入验证**：所有外部输入用 Pydantic model 校验；SQL 用 SQLAlchemy 参数化（禁止拼接）；文件上传校验 MIME + 大小（`python-multipart` + `filetype`）
- **认证授权**：API 默认需认证（FastAPI Depends 注入）；权限校验在 Application 层；禁止硬编码密钥
- **攻击防护**：SQL 注入（参数化）、XSS（`bleach` / 模板引擎自动转义 + CSP）、CSRF（Token + SameSite）、SSRF（URL 白名单 + 内网 IP 过滤）、路径穿越（`os.path.realpath` 规范化）、限流（`slowapi` / 令牌桶）
- **依赖安全**：引入前 `pip-audit` / `safety check`；禁止 12 个月无更新的依赖
- **Prompt 注入防护**：用户输入与系统指令物理隔离（system / user message 分离，不字符串拼接进 system prompt）；工具调用结果同样视为不可信，不可直接拼回 system；对 LLM 输出的"指令性"内容做关键词/正则过滤
- **工具调用安全**：所有 `@tool` 默认只读；有副作用的工具（写 DB / 调外部 API / 发消息）必须在 Application 层二次授权 + 审计日志；工具白名单按用户角色动态裁剪，禁止把全量工具集暴露给低权限用户
- **输出校验与脱敏**：LLM 输出必须经 OutputParser + Pydantic 校验后再使用；禁止把模型原始输出直接落库 / 直接返回前端 / 直接执行；结构化输出优先用 `with_structured_output`（function calling 模式）而非正则解析
- **密钥与凭据**：LLM API Key / 向量库凭据 / 第三方 Token 一律走 `pydantic-settings` 从环境变量/Secret Manager 读取，禁止入代码/入日志/入 checkpoint
- **数据最小化**：送入 LLM 的上下文只含必要字段，禁止把整行用户记录/PII 原文塞入 prompt；确需时先脱敏（手机号/身份证/银行卡/邮箱掩码）

---

## 四、并发与性能

- 无共享可变状态；可变状态必须加锁（`asyncio.Lock`）或使用 `queue.Queue`
- DB/Redis/HTTP Client（`httpx.AsyncClient` / `SQLAlchemy async engine`）必须配置连接池（上限 + 超时 + 空闲回收）
- 所有 I/O 操作接受超时；异步任务必须有明确的 `asyncio.Task` 生命周期管理，禁止泄漏
- FastAPI 默认 async 端点避免阻塞事件循环；CPU 密集操作用 `run_in_executor`
- **数据库**：每个查询有索引覆盖（`EXPLAIN ANALYZE` 验证）；禁止 `SELECT *`；禁止 `OFFSET` 大偏移量分页（用游标/`keyset`）；大批量操作分批（≤1000 行/次）
- **LLM 调用**：所有 LLM 调用必须设 `timeout` + `max_tokens` + `max_retries`；并发请求用信号量（`asyncio.Semaphore`）限流，避免打爆 provider 配额；流式调用必须处理中途断流
- **检索性能**：向量检索 top_k 有上限（≤50），结果与结构化过滤（metadata pre-filter）组合，禁止全库暴力 ANN 后再过滤；embedding 调用批量化（单批 ≤100 条）
- **图执行**：LangGraph 节点间无阻塞 sleep；长耗时节点拆分以支持 checkpoint 恢复；图的递归/循环必须配 `recursion_limit`，禁止无限循环

---

## 五、错误处理与韧性

- **三原则**：不吞错误（除非有降级 + 日志）；向上游传递时包装上下文（`raise NewError from original`）；返回用户时脱敏（使用 FastAPI exception handler）
- **异常边界**：FastAPI 全局 `exception_handler` / MQ Consumer / 定时任务入口 / **LangGraph 节点入口**设统一 error handler
- **韧性模式**：外部 API 调用用 `tenacity` 熔断+重试；瞬时故障指数退避；非核心功能降级；突发流量限流 + 排队
- **LLM 韧性**：模型调用失败/超时/限流/内容审核拦截，按策略降级（备用模型 / 缓存结果 / 友好兜底文案）；重试仅针对瞬时错误，内容审核拦截不重试
- **图错误传播**：LangGraph 节点抛错默认终止整图，关键节点用 `try/except` 包裹并写入 state.error，由专门"错误处理节点"统一兜底；禁止在节点内 `except: pass`

---

## 六、可观测性

- **日志**：`structlog` JSON 结构化（trace_id + timestamp + level + message + context）；关键节点必打（请求进出、DB 操作、外部调用、LLM 调用、工具调用、错误）；禁止记录密码/Token/身份证/银行卡/手机号/完整 Prompt 中的 PII
- **Metrics**：`prometheus-fastapi-instrumentator` 暴露 RED（Rate/Errors/Duration）+ USE（CPU/内存/磁盘/网络）+ 业务指标
- **链路追踪**：OpenTelemetry SDK（`opentelemetry-instrumentation-fastapi`）注入 trace_id，跨服务传递；**LangGraph 节点调用用 span 包裹**，节点名/工具名/模型名作为 span 属性
- **健康检查**：`/health`（存活）、`/ready`（就绪，含 LLM provider / 向量库连通性）、`/metrics`（Prometheus）
- **LLM 可观测性**：记录每次模型调用的 model / token 用量（prompt+completion）/ 延迟 / 成本 / 是否命中缓存；可选接入 LangSmith / Langfuse 做 trace 全链路可视化；Agent 决策路径（节点流转、工具调用、中间 thought）必须可回溯
- **成本监控**：按用户/租户/用例聚合 token 成本并设阈值告警，防止单次请求 token 爆炸

---

## 七、测试

- **金字塔**：大量单元测试 → 中量集成测试 → 少量 E2E
- **覆盖率**：Domain 90%+ / Application 80%+ / Infrastructure 70%+ / Interface 60%+ / **Agent 层节点函数 80%+**
- **工具**：`pytest` + `pytest-cov` + `pytest-asyncio`；HTTP 测试用 `httpx.AsyncClient` 或 `TestClient`；DB 集成测试用 `testcontainers` / `pytest-postgresql`
- **用例设计**：等价类划分 + 边界值 + 异常路径（依赖失败/超时/数据不存在/并发冲突）；一个测试只测一件事
- **LLM 测试**：单测中用 `FakeListChatModel` / `FakeChatModel` 替身，禁止单测打真实模型；用例覆盖正常输出 / 空输出 / 格式错误 / 工具调用失败 / 拒答；OutputParser 校验逻辑必须有独立测试
- **图测试**：用替身模型跑完整 `StateGraph`，断言节点流转路径与最终 state；条件分支每条边至少一个用例；human-in-the-loop 中断/恢复路径必须有测试
- **回归基线**：对关键 prompt 建立离线评测集（输入+期望行为），CI 中跑替身模型回归 + 周期性真模型抽检，prompt 变更必须更新基线

---

## 八、代码规范

- **命名**：变量/函数 `snake_case`，类 `PascalCase`，常量 `UPPER_SNAKE`；见名知意禁止缩写；布尔用 `is_`/`has_`/`can_`/`should_` 前缀；函数动词开头
- **函数**：≤30 行；≤4 参数（超过用 `dataclass` 或 Pydantic model）；圈复杂度 ≤10；禁止 `boolean` flag 参数
- **类型注解**：所有公开函数必须带完整类型注解；用 `mypy --strict` 检查；**LangGraph state 与节点函数签名必须完整类型注解**
- **注释**：必须写——设计决策理由、非显而易见算法、已知限制/TODO、公开 API docstring（Google 或 NumPy 风格）。禁止——废话注释、注释掉的代码、用 `print`/`logger` 替代注释
- **CI 必须包含**：`black`（Formatter）+ `ruff`（Linter）+ `mypy`（类型检查）+ `pip-audit`（安全扫描）
- **Prompt 资产化**：Prompt 模板作为独立文件/对象管理（不硬编码在节点函数里），版本化、可 diff、可单独测试；模板变更走 review

---

## 九、数据架构

- **ORM**：SQLAlchemy 2.0 async + Alembic 迁移脚本；所有 schema 变更走版本化迁移，禁止手动改库
- 每张表有主键（优先 UUID）；WHERE/JOIN/ORDER BY 涉及列必须有索引；生产环境禁外键（应用层维护）；NOT NULL 字段设默认值
- **数据增长**：<10万单表+索引 / 10-100万分区+归档 / 100-1000万读写分离+缓存 / >1000万分库分表
- **缓存**：`redis-py` / `aiocache`；穿透（空值短 TTL 缓存）；击穿（`asyncio.Lock` 互斥加载）；雪崩（TTL 加随机偏移）；一致性（Cache Aside：先更新 DB 再删缓存）
- **向量库**：向量数据与业务数据分离存储；向量库只存 `id + embedding + metadata(filter)`，业务字段回查主库；embedding 模型版本必须随向量一起记录（`model_name` + `dimension`），换模型必须全量重建索引；索引类型按量级选（小：Flat / 中：HNSW / 大：IVF-PQ）
- **Checkpoint 存储**：LangGraph checkpoint 落 Redis（热）或 Postgres（持久），按 `thread_id` 分片，配 TTL 自动清理过期会话，禁止无限增长

---

## 十、依赖与许可证

- **禁止**：无许可证、AGPL、SSPL、BUSL。**需审查**：GPL/LGPL。**推荐**：MIT、Apache 2.0、BSD、ISC
- 用 `pip-tools`（`requirements.in` → `requirements.txt`）或 Poetry（`pyproject.toml` + `poetry.lock`）管理依赖；锁定文件必须提交；版本精确锁定（`==1.2.3`），禁止范围（`>=1.2.3,<2.0.0`）
- AI 生成代码标注 `# Portions generated with AI assistance. Reviewed by: [姓名]`，人工审查后方可合入
- **LangChain 生态锁定**：`langchain` / `langgraph` / `langchain-core` / `langchain-{community,openai,...}` 版本必须相互兼容并统一锁定，禁止混用大版本；LangChain 破坏性变更频繁，升级必须有回归测试 + ADR 记录
- **模型 SDK**：LLM provider SDK（`openai` / `anthropic` 等）与 LangChain 集成版本对齐，provider 侧变更需验证

---

## 十一、文档与协作

- **必须存在**：`README.md`（简介+快速启动）、`ARCHITECTURE.md`（架构图+模块+ADR）、`API.md`（或 FastAPI 自动生成的 OpenAPI `/docs`）、`DEPLOY.md`
- **Code Review 清单**：逻辑正确+边界处理 / 输入验证 / 错误脱敏 / 并发安全 / 索引覆盖无 N+1 / 日志 metrics / 测试覆盖 / 许可证 / 风格规范（black/ruff/mypy 通过）/ 无硬编码
- **Onboarding**：`git clone` → `poetry install` / `pip install -r requirements.txt` → `docker-compose up -d` → `pytest` → 30 分钟内完成一个 good first issue
- **Agent 文档**：每个 `StateGraph` 在 `ARCHITECTURE.md` 中配图（节点+边+条件分支）+ 状态字段说明 + 工具清单 + 失败兜底策略；prompt 模板单独目录归档并标注版本

---

## 十二、Agent 行为约束

**必须做**：先读上下文再写代码 / 遵循项目已有风格 / 交付前自检 / 不确定时询问 / 提供替代方案 trade-off / 标注已知限制

**禁止做**：生成无验证代码 / 使用废弃 API / 引入未审查依赖 / 忽略错误处理 / 假设数据量小 / 硬编码配置 / 生成无注释复杂逻辑 / 把 LLM 原始输出直接落库或透传 / 在节点内裸 `except: pass`

**交付前自检清单**：
```
□ Pydantic 验证            □ SQLAlchemy 参数化      □ 并发安全(锁/连接池/async)
□ 错误处理+脱敏            □ 索引覆盖               □ structlog 关键日志
□ pytest 测试              □ 许可证合规             □ 无硬编码配置
□ mypy 通过                □ black+ruff 通过
□ LLM 输出结构化校验       □ 工具副作用已授权+审计  □ 图 recursion_limit 已设
□ State 强类型             □ checkpoint 隔离+TTL    □ prompt 资产化+版本化
```

---

## 附录：ADR 模板

```markdown
# ADR-{序号}: {标题}
## 状态
[提议 | 已接受 | 已废弃 | 被 ADR-XXX 取代]
## 背景
为什么要做这个决策？
## 决策
决定做什么。
## 考虑的替代方案
- 方案 A：为什么不选
- 方案 B：为什么不选
## 后果
正面 / 负面 / 风险
```
