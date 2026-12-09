---
name: frontend-code-standards
description: 编写或评审前端代码时使用。覆盖 HTML、CSS、JavaScript、TypeScript、React、Vue，以及命名、目录结构和代码评审。用于在 Google 风格指南、Vue 官方风格指南与 React 官方文档口径冲突时裁定，并在已有项目格式化配置与官方建议之间做取舍。
---

# 前端代码设计规范

写、改、评审前端代码时使用本技能。先按下面的决策顺序做选择，再在 `references/` 里核对细则。不要把不同来源的格式偏好直接混用；遇到冲突，先读本文件的裁断规则，细节以 `references/sources-and-conflicts.md` 为准。

本文件是操作摘要，不是官方文档的镜像。正式条文以各官方链接为准，更新后以官网为准。

## 何时使用

- 写或修改 HTML、CSS、JavaScript、TypeScript
- 写或评审 React / Vue 组件、钩子、组合式函数
- 统一命名、文件结构和组件 API
- 做前端代码评审（正确性、类型、可访问性、状态处理）
- 官方指南或同事用了互相打架的写法，需要裁定

不用于后端架构、数据库设计、全语言风格扫荡，也不代替项目里已经生效的 ESLint / Prettier / vue-tsc 配置。不去套用「去 AI 模板味」的视觉禁令来改代码风格。

## 查阅顺序

先用本文件做决策，再按需打开对应表。

| 需要 | 打开 |
| --- | --- |
| 各源角色、冲突对照与裁断理由 | `references/sources-and-conflicts.md` |
| HTML 语义、CSS 命名与格式 | `references/html-css.md` |
| TypeScript / JavaScript 语言层 | `references/typescript-javascript.md` |
| Vue 3 官方风格与 `<script setup>` | `references/vue.md` |
| React 组件拆分、Hooks、数据流 | `references/react.md` |
| 命名、目录、评审清单 | `references/naming-structure-review.md` |

## 决策顺序

每写一个组件或改一段前端代码，按这个顺序检查。后一项不得吞掉前一项。

1. **先服从本仓库已有约定。** 已生效的 formatter、linter、tsconfig、目录习惯优先。Google 自己的 HTML/CSS 指南也写过：新代码要像周围已有代码，而不是另起一套。
2. **定框架边界。** Vue 文件按 Vue 官方风格指南；React 文件按 React 官方文档；与框架无关的 `.ts` / `.js` / 裸 HTML/CSS 再走语言层指南。
3. **语言层默认。** 新的 TypeScript / JavaScript 以 [Google TypeScript 风格指南](https://google.github.io/styleguide/tsguide.html) 为参考；[Google JavaScript 风格指南](https://google.github.io/styleguide/jsguide.html) 已停止更新，Google 建议迁移到 TypeScript 并改看 TS 指南。
4. **结构先于样式。** HTML 只用语义标签承载结构；表现进样式表；行为进脚本。React / Vue 里把展示、状态和数据获取分开。
5. **类型与数据当外部输入处理。** props、函数签名、API 响应要有类型；外部数据在校验前视为未受信；优先 `unknown` 而不是 `any`。
6. **状态与副作用放对位置。** 能派生的不要存一份会过期的副本。Vue 用计算属性；React 先问是否真的需要 Effect。
7. **可访问性与完态。** 图片有有意义的 `alt`；交互可键盘到达；必须处理 loading、empty、error、disabled、submitting，不要交出空白或破裂界面。
8. **再做格式打磨。** 引号、分号、缩进交给项目 formatter。没有 formatter 的新仓库，再采用本技能的默认格式。

## 日常必须守住的规则

**多词组件名。** Vue 官方 Priority A：用户组件名必须是多个单词（根组件 `App` 除外），以免和未来的 HTML 元素冲突。React 组件使用 PascalCase。

**列表必须有稳定 key。** Vue：`v-for` 必须配合 key，且不要把 `v-if` 和 `v-for` 写在同一个元素上，应先用计算属性过滤，或把 `v-if` 放到容器 / `<template>` 上。React：列表同样需要稳定 key，不要用会随渲染变化的随机值。

**Hooks / 组合式 API 只在约定位置调用。** React：只在函数组件或自定义 Hook 的顶层调用 Hook，不要放进条件、循环、嵌套函数、事件处理或 `try/catch`。自定义 Hook 以 `use` 开头；不以 `use` 命名普通工具函数。Vue：组合式函数以 `use` 开头，只在 `setup` / `<script setup>` 中调用。

**类型写清楚。** Vue：提交代码里的 props 至少要写类型，不要长期停留在 `defineProps(['status'])`。TypeScript：不要为了消错而滥用 `@ts-ignore` / `@ts-nocheck`。

**样式要有范围。** Vue 应用里，除顶层 `App` 和布局组件外，组件样式应当 scoped（`scoped` 属性、CSS Modules 或 BEM 均可）。组件库更宜用可读的类名策略，便于覆盖。颜色、间距、字号不要在业务里散落硬编码，应走设计 token 或项目变量。

## 术语冲突与裁断

完整对照见 `references/sources-and-conflicts.md`。日常按这七条执行：

1. **格式（引号、分号、缩进、行宽）**：以本仓库 formatter / linter 为准。没有工具时，HTML/CSS 默认 [Google HTML/CSS 风格指南](https://google.github.io/styleguide/htmlcssguide.html)（2 空格、小写、CSS 用单引号）；TypeScript 默认 Google TS 指南（单引号等）。
2. **Vue 专有规则**以 [Vue 官方风格指南](https://vuejs.org/style-guide/) 为准，优先级按官方的 A（防错，必须遵守）> B（强烈建议）> C（推荐，求一致）> D（慎用）。
3. **React 专有规则**以 [React 官方文档](https://react.dev/) 为准，尤其是 [Rules of Hooks](https://react.dev/reference/rules/rules-of-hooks) 和 [Thinking in React](https://react.dev/learn/thinking-in-react)。
4. **语言层 TypeScript / JavaScript**以 Google TS 指南为默认参考。该指南写明：它从 Google 内部指南删减而来，部分建议主要适用于准备导入 Google 的代码，外部项目不必全盘照搬内部约束。
5. **Google 内部色彩较重、外部宜放宽的条目**：禁止 `#private` 字段、几乎禁用 `@ts-expect-error` 等。非 Google 目标的项目，按 tsconfig 和团队约定即可；不要因为本摘要而禁止现代 TypeScript 的 `#private`。
6. **函数声明 vs 箭头函数**：Google TS 对具名函数优先用 function 声明；React 官方同时接受 `function Component()` 和 `const Component = () =>`。裁断：React / Vue 组件按该框架生态常见写法，与文件内已有风格保持一致；非组件的具名工具函数优先 function 声明。
7. **JavaScript 旧指南让路。** 不要再用已停止更新的 JS 指南去压 TS 指南或框架官方文档。

## 常见错误

- 为了「统一风格」而格式化掉整个仓库与现行 Prettier 相反的引号或分号
- 把 Vue 的 Options API 示例直接贴进 `<script setup>` 项目，或把 React Class 组件写法当默认
- 用 `any`、关闭类型检查、或大面积 `@ts-ignore` 来消编译错误
- 在同一元素上写 `v-if` 和 `v-for`
- 在条件或早返回之后调用 Hook
- 把数据获取写进纯展示组件，或把所有状态塞进全局 store
- 只做成功态，忘记加载、空、失败和禁用
- 用 `div` + 点击冒充链接或按钮，牺牲语义和键盘访问

## 官方入口（不要整站镜像）

- [Google Style Guides 总入口](https://google.github.io/styleguide/)
- [Google HTML/CSS](https://google.github.io/styleguide/htmlcssguide.html)
- [Google TypeScript](https://google.github.io/styleguide/tsguide.html)
- [Google JavaScript（已停止更新）](https://google.github.io/styleguide/jsguide.html)
- [Vue Style Guide](https://vuejs.org/style-guide/)
- [Vue Priority A](https://vuejs.org/style-guide/rules-essential.html) · [Priority B](https://vuejs.org/style-guide/rules-strongly-recommended.html) · [Priority C](https://vuejs.org/style-guide/rules-recommended.html)
- [Thinking in React](https://react.dev/learn/thinking-in-react)
- [Rules of Hooks](https://react.dev/reference/rules/rules-of-hooks)
- [You Might Not Need an Effect](https://react.dev/learn/you-might-not-need-an-effect)
