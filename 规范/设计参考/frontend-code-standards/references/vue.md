# Vue 3

主要依据：[Vue 官方风格指南](https://vuejs.org/style-guide/)、[Priority A](https://vuejs.org/style-guide/rules-essential.html)、[Priority B](https://vuejs.org/style-guide/rules-strongly-recommended.html)、[Priority C](https://vuejs.org/style-guide/rules-recommended.html)，以及 [`<script setup>`](https://vuejs.org/api/sfc-script-setup.html)。

新的 Vue 3 代码默认：`<script setup lang="ts">` + Composition API。除非项目明确要求 Options API，不要把 Options API 当默认。风格指南里的 Options API 示例只用来对照同一条规则。

## Priority A（防错，必须遵守）

- **多词组件名**：用户组件必须是多个单词，根 `App` 除外。模板里 `TodoItem`，DOM 内模板则是 `todo-item`。不要用 `Item`、`Table` 这种单词语。
- **详细的 props 定义**：提交代码至少写类型，不要长期 `defineProps(['status'])`。能写 `required`、合法枚举校验更好。
- **`v-for` 必须有 key**：用稳定、唯一的身份（如 id），不要用会乱序失效的下标除非列表静态且不会重排。
- **不要在同一元素上同时写 `v-if` 与 `v-for`**：`v-if` 优先级更高，迭代变量在 `v-if` 里还不存在。应先用计算属性过滤，或把 `v-for` 放到 `<template>` 上，再在内层 `v-if`。
- **组件样式要有范围**：应用里除 `App` 与布局组件外应当 scoped。实现可以是 `scoped`、CSS Modules 或 BEM。组件库更宜用类名策略，便于使用者覆盖。

## Priority B（强烈建议）

- 有构建系统时，**一个组件一个文件**。
- SFC 文件名在整个项目里**统一** PascalCase 或 kebab-case，不要混用。编辑器自动完成场景优先 PascalCase（`MyComponent.vue`）。
- 基础展示组件用统一前缀：`Base`、`App` 或 `V`（如 `BaseButton.vue`）。它们不应依赖全局业务 store。
- 与父组件紧耦合的子组件，用父名作前缀（`TodoListItem.vue`），不要只靠多层目录叫 `index.vue` / `Item.vue` 来表达关系。
- 模板里组件优先用 PascalCase（在构建系统里）；与 JS 引用一致。
- Prop 在 JS/TS 里用 camelCase，在模板属性上用 kebab-case。
- 自闭合组件在编译模板里应当自闭合。
- 模板中简单的表达式可以内联；复杂的抽到计算属性或方法。计算属性不要藏副作用。
- 非空 HTML 属性值要加引号。
- 指令缩写（`:` / `@` / `#`）在一个项目里要么都用，要么都不用。

## Priority C（推荐，求一致）

- SFC 顶层块顺序在一个项目里保持一致，**`<style>` 放最后**。官方可接受的两种默认是：`<script>` → `<template>` → `<style>`，或 `<template>` → `<script>` → `<style>`。新项目建议前者，与 `<script setup>` 阅读顺序一致。
- Options API 的选项顺序按官方类别：name → 编译选项 → components/directives → extends/mixins/provide → props/emits → setup → data/computed → watch 与生命周期 → methods → template/render。
- 元素属性顺序按官方类别：`is` → `v-for` → `v-if/v-else-if/v-else/v-show` → 渲染修饰 → `id` → `ref`/`key` → `v-model` → 其他属性 → 事件 → `v-html`/`v-text`。

## Composition API 补充（官方 API 文档，不是风格指南 Priority A）

- 组合式函数以 `use` 开头，只在 `setup` / `<script setup>` 中调用。
- 优先 `ref` / `computed` 表达状态；不要为「看起来响应式」而把本可派生的值再存一份。
- `defineEmits`、`defineModel` 把组件契约写清楚。事件名保持项目内一致。
- 共享跨组件状态用 Pinia 或明确的 provide/inject，不要用可变模块单例偷偷共享。
- 与 TypeScript 一起用时，props / emits / 插槽类型写在定义处，不要靠运行时猜。

## 交互状态

必须能处理：loading、empty、error、disabled、submitting。异步请求在 `finally` 里结束 loading，避免界面卡在转圈。
