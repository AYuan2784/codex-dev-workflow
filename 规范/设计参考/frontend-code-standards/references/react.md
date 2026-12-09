# React

主要依据：[Thinking in React](https://react.dev/learn/thinking-in-react)、[Rules of Hooks](https://react.dev/reference/rules/rules-of-hooks)、[Reusing Logic with Custom Hooks](https://react.dev/learn/reusing-logic-with-custom-hooks)、[You Might Not Need an Effect](https://react.dev/learn/you-might-not-need-an-effect)。默认是函数组件 + Hooks，不要把 Class 组件当新代码默认。

## 设计组件：Thinking in React 五步

1. **把 UI 拆成组件层级。** 一个组件只关心一件事；拆分可参照数据模型的形状。
2. **先做静态版本。** 不先加状态。
3. **找出需要成为 state 的最小集合。** 能由已有 props/state 计算出来的，不要再存一份。
4. **确定 state 放在哪。** 放到能把数据传给所有需要它的子组件的最近公共父组件。
5. **反向数据流。** 子组件通过回调通知父组件更新；受控输入的值来自上方。

## Rules of Hooks

- 只在函数组件或自定义 Hook 的**函数体顶层**调用 Hook。
- 不要放进条件、循环、嵌套函数、事件处理、`useMemo` / `useEffect` 内部，或早返回之后。
- 不要在 `try/catch/finally` 里调用 Hook。
- 不要在普通 JS 函数或 Class 组件里调用 Hook。
- 用 [eslint-plugin-react-hooks](https://www.npmjs.com/package/eslint-plugin-react-hooks) 卡住这类错误。

## 命名与自定义 Hook

- 组件：PascalCase。自定义 Hook：以 `use` 开头（如 `useOnlineStatus`）。
- 普通工具函数如果并不调用 Hook，不要用 `use` 前缀，以免误导规则和 lint。
- 列表渲染需要稳定 `key`，优先用身份 id。

## 状态与 Effect

- 先问：这个值是不是可以从现有数据派生？是不是一次事件里就能算完？若是，通常**不需要** Effect。官方专门写了 [You Might Not Need an Effect](https://react.dev/learn/you-might-not-need-an-effect)。
- Effect 用于同步外部系统（订阅、命令式 API），不是用来「把数据从 A 拷到 B」。
- 状态放在合适的层级：局部 UI 用本地 state；真正跨树共享再用 Context 或项目选定的库。不要既深 prop-drilling 又把所有东西塞进全局。

## TypeScript

- 为 props 和公共 Hook 参数写类型。事件处理函数不要轻易 `any`。
- 服务端或客户端拿到的响应先校验，再交给组件。

## 交互状态

与 Vue 相同：loading、empty、error、disabled、pending 必须有可见处理。按钮在提交中要防止重复点击。
