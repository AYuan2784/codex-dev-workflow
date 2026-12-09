# 来源、许可与冲突裁断

本技能是 2026-12-03（America/Chicago，CST）整理的操作摘要，供 agent 选择和校对前端代码写法。不是官方文档副本。条文更新以官网为准。

## 来源角色

| 来源 | 角色 | 许可 / 使用边界 | 新旧程度 |
| --- | --- | --- | --- |
| [Google HTML/CSS Style Guide](https://google.github.io/styleguide/htmlcssguide.html) | 裸 HTML/CSS 的格式与结构默认参考 | 官方公开风格指南；本技能只摘要可执行要点，不整页照抄 | 持续作为 Google 开源项目风格入口的一部分 |
| [Google TypeScript Style Guide](https://google.github.io/styleguide/tsguide.html) | 语言层 TS/JS 默认参考 | 同上。指南自称从内部版删减而来，部分约束主要为「准备导入 Google 的代码」服务 | 活跃；JS 指南已指向它 |
| [Google JavaScript Style Guide](https://google.github.io/styleguide/jsguide.html) | 历史参考 | 页首写明 **不再更新**，Google 建议迁移到 TypeScript 并改看 TS 指南 | 已停止更新，不作为新代码的主准则 |
| [Vue 官方风格指南](https://vuejs.org/style-guide/) | Vue 专有规则的裁定者 | Vue 文档公开可查阅；摘要规则与优先级，不复制全部示例 | Vue 3 现行官方指南。Composition API 细则还需结合官方 API 文档 |
| [React 官方文档](https://react.dev/) | React 专有规则的裁定者 | 官方公开文档 | 现行；以 Hooks 函数组件为默认 |
| 项目内 ESLint / Prettier / tsconfig | 格式与仓库本地强制项 | 以该仓库为准 | 每个项目不同 |

社区线索（只用来发现，不直接当规范）：掘金 2026 年 Vue 3 中后台组件库选型讨论等，提醒「选了 Ant Design Vue 或 Element Plus 就要把该库的引入和主题变量写进团队约定」，不在本技能里指定某一家组件库。

## 明确不收或降级的材料

- Airbnb JavaScript Style Guide：仍常见于旧文，但维护状态与现代 TypeScript / React 官方口径不完全同步，本轮不作为主准则。
- 低星、许可或质量未核清的 agent skill 整包（如部分 0 star 的 frontend-code-review、前端规范拷贝）。
- 把视觉「去 AI 味」禁令（禁止 Inter、禁止系统字体等）写进代码规范。那是另一类技能；官方系统栈和 Ant Design 字体家族经常就是系统字体。
- 后端、Java、Python、Go 等全语言风格指南。

## 冲突原文对照与裁断

### 1. 格式工具 vs 风格指南

- Google HTML/CSS：2 空格缩进、全小写、CSS 字符串用单引号。
- Google TS：源文件 UTF-8、具名函数优先 function 声明、字符串默认单引号等。
- 社区 Prettier 默认常与上述不完全相同（例如双引号）。
- **裁断**：仓库已有 formatter / linter 时，格式以工具为准。只在绿场且尚未选定工具时，采用 Google 的默认格式。Google HTML/CSS 结尾也强调：先与周围代码保持一致。

### 2. 已停止更新的 JS 指南 vs TS 指南

- JS 指南页首明确不再更新，并指向 TS 指南。
- **裁断**：新代码看 TS 指南；只有维护纯 JS、且团队仍引用 JS 指南时才查阅它，并注明其已冻结。

### 3. Google 内部约束 vs 外部项目

- TS 指南写明：内部 TypeScript 约束与外部不同；该公开版「尤其有助于准备导入 Google 的代码，否则未必适用于你的外部环境」。
- 典型内部色彩较重的条目：不要用 `#private` 字段；不要用 `@ts-ignore` / `@ts-nocheck`；`@ts-expect-error` 基本只在测试里审慎使用。
- **裁断**：非 Google 目标项目，`#private` 与 `private` 按团队 tsconfig 即可。禁止用忽略注释掩盖真实类型错误这一点，外部项目仍然值得遵守。

### 4. 函数声明 vs 组件箭头函数

- Google：具名函数优先 function 声明，不要用函数表达式充当具名函数。
- React 官方示例两种都有。
- Vue `<script setup>` 里用 `function` 或 `const` 都可以，官方更关心 API 契约而不是函数形态。
- **裁断**：文件内已有风格优先。新的 React/Vue 组件与同目录保持一致；非组件工具函数优先 function 声明。

### 5. Vue 风格指南 vs 通用 JS/HTML

- Vue 官方写明：一般不规定分号、HTML 属性用单引号还是双引号；只在 Vue 语境下有用的模式才给例外。
- **裁断**：Vue 专有项（多词组件名、key、v-if/v-for、SFC 块顺序、props 详细定义）听 Vue；通用 HTML/CSS/TS 听第 1–3 条。

### 6. Vue 风格指南对 Composition API 的覆盖

- 官方指南仍同时给出 Options API 与 `defineProps` 示例。社区讨论指出指南对 Composition API 的专门条目还不完整。
- **裁断**：防错级规则（Priority A）对两种写法都有效。新 Vue 3 代码默认 `<script setup>` + TypeScript，细节补看 [`<script setup>`](https://vuejs.org/api/sfc-script-setup.html) 与组合式 API 文档。不要把指南未写到的 Composition API 细节编造为「官方 Priority A」。

### 7. 组件文件名与类名

- Vue B：SFC 文件名在一个项目里统一用 PascalCase 或 kebab-case，不要混用。
- Google HTML/CSS：类名使用小写与连字符。
- React 组件文件在社区与官方示例中多为 PascalCase。
- **裁断**：`.vue` / `.tsx` 组件文件跟框架惯例；CSS 类名默认 kebab-case（BEM 或项目前缀亦可）。不要用 PascalCase 当 CSS 类名，除非 CSS Modules / CSS-in-JS 的局部标识。

## 适用边界

- 面向前端应用与组件库代码，不是设计体系视觉规范（见「前端美术UI设计规范」）。
- 选定 Ant Design、Element Plus 等组件库后，主题 token 和类名覆盖规则要另遵该库文档，本技能不指定默认组件库。
