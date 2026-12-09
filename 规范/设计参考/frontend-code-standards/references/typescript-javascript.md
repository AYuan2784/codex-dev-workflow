# TypeScript 与 JavaScript

主要依据：[Google TypeScript Style Guide](https://google.github.io/styleguide/tsguide.html)。该指南覆盖 TS 与 JS。 [Google JavaScript Style Guide](https://google.github.io/styleguide/jsguide.html) 已停止更新，仅作历史参考。

## 语言底线

- 用 `const` / `let`，不要用 `var`。一次声明一个变量。
- 用模块（`import` / `export`），不要用 `namespace` 组织新代码。
- 不要用 `eval`、`with`、`debugger` 提交、修改内建对象原型。
- 用 `===`，避免隐式强制转换。抛出真正的 `Error` 对象，用 `new Error(...)`。
- 字符串：指南默认单引号；与项目 Prettier 冲突时听 Prettier。
- 文件编码 UTF-8。

## 类型

- 通过类型检查；不要用 `@ts-ignore`、`@ts-nocheck` 掩盖问题。`@ts-expect-error` 不要作为常规手段。
- 优先 `unknown` 而不是 `any`；拿到 `unknown` 后再收窄。
- 对象类型优先 `interface`，而不是 type 字面量别名（指南建议）。
- 数组写成 `T[]`。能推断的局部类型不必处处手写；导出 API 和复杂返回值应写清楚。
- `null` 与 `undefined` 要有意识地建模，不要混用到无法阅读。
- 对外部输入（网络、存储、路由参数）先校验再当已类型化数据使用。

## 函数与类

- 具名工具函数优先 function 声明。回调优先箭头函数，以避免 `this` 混乱。
- 组件函数的形态见 `sources-and-conflicts.md` 第 4 条。
- 类字段能 `readonly` 就 `readonly`。不要靠直接改 `prototype` 来扩展类。
- `#private`：Google 指南出于内部原因不推荐；外部项目可按团队约定使用，不必当作全球禁令。

## 命名（语言层）

详见 `naming-structure-review.md`。摘要：

- 变量、函数：`camelCase`
- 类型、类、枚举、React/Vue 组件：`PascalCase`
- 模块级常量：`CONSTANT_CASE` 或项目已有惯例
- 自定义 Hook / 组合式函数：`useXxx`
- 不要用无意义的单字母（循环下标除外），不要用下划线当「私有」前后缀作为默认风格（项目若已用 `_` 前缀，保持一致）

## 异步与错误

- 优先 `async/await`。
- `catch` 的错误类型当 `unknown` 处理再收窄。
- 不要空的 `catch`；必须吞掉时写明原因。
