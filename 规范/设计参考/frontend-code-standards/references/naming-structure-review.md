# 命名、结构与评审

本页把语言层、Vue、React 的命名与结构收成一张可执行表，并给出评审顺序。格式问题仍听仓库 formatter。

## 命名

| 对象 | 约定 | 例子 |
| --- | --- | --- |
| 变量、普通函数 | camelCase | `isLoading`、`formatDate` |
| 类型、接口、枚举、类 | PascalCase | `UserProfile`、`ApiError` |
| React / Vue 组件 | PascalCase（多词） | `UserCard`、`TodoItem` |
| Vue SFC 文件 | 项目内统一 PascalCase 或 kebab-case | `UserCard.vue` |
| React 组件文件 | 与组件名一致的 PascalCase | `UserCard.tsx` |
| CSS 类名 | kebab-case 或 BEM | `user-card`、`c-button--primary` |
| 自定义 Hook / 组合式函数 | `use` + PascalCase 剩余部分 | `useAuth`、`useWindowWidth` |
| Pinia store | `useXxxStore` | `useUserStore` |
| 事件 / emits | 项目内统一；Vue 模板里常用 kebab-case | `update:modelValue`、`item-click` |
| 布尔 props / 变量 | 肯定形式的前缀 | `isOpen`、`hasError`、`canSubmit` |
| 常量 | 项目内统一；模块级可用 CONSTANT_CASE | `MAX_RETRY` |

不要：单词语组件名（`Item.vue`）；用 `use` 给不含 Hook 的工具函数命名；把 CSS 类名叫成随机缩写。

## 目录结构（建议，服从仓库已有结构）

- 按功能或领域收拢，而不是按「所有 components / 所有 utils」无限摊开。一个功能目录里放页面、局部组件、hooks、类型。
- 通用基础组件（Button、Icon）与业务组件分开；Vue 基础组件用 `Base` / `App` / `V` 前缀。
- 与唯一父组件紧耦合的子组件靠近父组件，并用父名作前缀。
- 类型：共享类型放 `types` 或领域内 `model`；不要在页面文件里复制一份会过期的接口。
- 样式变量、主题 token 放一处，业务组件只引用。

## 组件契约

- Props 最小化、含义稳定。能组合就不要加第 12 个布尔开关。
- 受控 / 非受控要明确：需要由父级驱动的值走受控；只在内部用的不要硬改成受控。
- 对外事件和插槽写清楚，避免通过深入子组件改内部状态来「图省事」。

## 评审顺序

按这个顺序看，避免一上来争论缩进：

1. **正确性与边界**：空数据、失败、权限不足、重复提交、竞态（过期响应覆盖新数据）有没有处理。
2. **类型**：props、返回值、API 数据有没有类型；有没有 `any` 或忽略注释在遮丑。
3. **结构**：组件是否过大、是否把数据获取写进纯展示层、是否重复实现已有组件。
4. **框架规则**：Hooks 规则、`v-for` key、`v-if`/`v-for`、计算属性无副作用。
5. **可访问性**：语义标签、键盘、焦点、`alt`、对比度是否明显不合格。详细视觉规则见「前端美术UI设计规范」。
6. **状态与性能**：不必要的 Effect、过大的 Context、列表无稳定 key、明显的重复渲染来源。
7. **安全**：不要在 `v-html` / `dangerouslySetInnerHTML` 里灌未消毒的数据；不要把密钥写进前端。
8. **命名与一致性**：是否与本仓库已有约定一致。

评审意见要落到具体文件与符号，不要只写「注意规范」。
