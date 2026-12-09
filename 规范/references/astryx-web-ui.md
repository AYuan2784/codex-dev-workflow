# Astryx：gstack 网页开发的可选 UI 基础库

用户于 2026-11-13 确认：gstack 组织开发流程，Astryx 提供界面组件、主题与模板；网页开发可选用 Astryx，让同一产品的界面更统一。此文件是组件库接入资料，不是另一套开发工作流。

## 选用范围

- React 19+ 与 React DOM 的 Web 页面，包括网站、后台、仪表盘、SaaS 和 AI 工具界面。先检查实际项目的 React 版本和既有 UI 体系，在 gstack 的设计阶段将 Astryx 纳入候选，合适时优先采用。
- 既有项目已有组件库或用户已指定另一方案时，延续有效约束；不要为接入 Astryx 自动迁移整个项目或升级 React。Vue、原生微信/抖音小程序、React Native 和小说创作不直接套用其 React DOM 组件。
- 选定后统一使用该项目确定的主题、设计 token、字体层级、间距与组件，避免在同一业务页面混搭多套视觉体系。具体视觉方向由 gstack 设计流程和用户的产品要求决定。

## 全局工具

- CLI：`~/AppData/Roaming/npm/astryx.cmd`。
- npm 包：`@astryxdesign/cli`；安装时版本为 0.7.15，以 `astryx --version --json` 的实际输出为准。
- 同版本 `@astryxdesign/core` 已安装在 CLI 旁边，供全局查询读取真实组件资料；这不替代业务项目自己的依赖。
- 维护全局工具时同时更新 CLI 与 Core 到同一个稳定发布版本，避免只升级 CLI 后再次依赖本机无法保存的 release cache；不自动切换到 canary。
- 官方来源：https://github.com/meta/astryx 。全局与项目安装说明：https://github.com/meta/astryx/blob/v0.7.15/packages/cli/README.md 。

在 PowerShell 中使用 `astryx.cmd`，或上面的绝对路径：

```powershell
astryx.cmd --version --json
astryx.cmd search "data table" --json
astryx.cmd component --list --json
astryx.cmd component Button --json
astryx.cmd template --list --json
astryx.cmd theme list --json
astryx.cmd docs theme
astryx.cmd docs tokens
```

先查询真实 API、参数、示例与模板，再编写界面；不要猜参数名。需要某个模板时先查询列表，再查询其准确名称。项目有本地 CLI 时，全局入口会优先交给该项目的版本；检查响应中的 `meta.answeredBy` 确认资料对应的 CLI/Core 版本。

## 在实际项目中采用

- 只有选用 Astryx 的项目才添加依赖。Core、CLI 和主题包保持项目所用的同一 Astryx 发布版本，并安装所需的 StyleX peer dependency；React 和 React DOM 满足 >=19。
- 运行样例以安装时的 0.7.15 为例，实际接入时使用项目匹配的版本，后续升级不直接照抄旧版本号：

```powershell
npm install @astryxdesign/core@0.7.15 @astryxdesign/theme-neutral@0.7.15 @stylexjs/stylex
npm install -D @astryxdesign/cli@0.7.15
```

- 按对应版本官方文档配置 CSS 导入顺序与 Theme provider。neutral 是示例主题，产品采用哪个主题由设计阶段决定。
- 如需运行项目级 `astryx init`，先检查它将写入的项目规则，保留已有 gstack 约定、项目约束和有效内容。Astryx 的组件资料不能取代 gstack 的需求、设计、实现、评审、QA 和交付流程。
- 不运行 `astryx init --user` 来覆盖本次接入方式。官方独立全局技能的自动写入已通过 `%APPDATA%/astryx/settings.json` 中的 `computerAgentText.install=false` 关闭；Codex 从全局 AGENTS.md 发现此工具。

