# HTML 与 CSS

主要依据：[Google HTML/CSS Style Guide](https://google.github.io/styleguide/htmlcssguide.html)。格式与仓库 formatter 冲突时，formatter 优先，见 `sources-and-conflicts.md`。

## 文档与语义

- 用 `<!doctype html>`，让文档处于 no-quirks 模式。
- 尽量写合法 HTML；用语义元素做它本来的工作：标题用标题、段落用 `p`、链接用 `a`，不要用可点击的 `div` 冒充链接或按钮。
- 结构、表现、行为分开：模板里只放结构，样式进样式表，行为进脚本，并尽量减少文档里链接的样式表和脚本数量。
- 嵌入资源优先 HTTPS。
- 编码用 UTF-8（无 BOM）；HTML 里用 `<meta charset="utf-8">`，样式表不要再声明 charset。

## 无障碍底线（HTML 层）

- 图片、视频、canvas 等多媒体必须提供替代内容。图片用有意义的 `alt`；视频/音频在可能时提供字幕或文本记录。
- 装饰图用空 `alt`，不要把说明写进文件名却不写 `alt`。

## 格式默认（无 formatter 时）

- 2 空格缩进，不用 Tab，不混用。
- HTML 元素名、属性名、属性值（除非是文本 / CDATA）、CSS 选择器和属性名均小写。
- 十六进制颜色用小写：`#e5e5e5`，不要 `#E5E5E5`。
- 去掉行尾空白。
- 每个块级、列表、表格子元素换行并缩进。
- CSS 属性选择器和属性值用单引号；`url()` 里不要加引号。`@charset` 是例外，必须双引号。

## CSS 写法

- 写合法 CSS。类名要说明「是什么」，用连字符分隔的小写，如 `user-card`、`nav-link`。不要用乱七八糟的缩写或纯表现式名称当唯一约定（若项目已用 BEM，按 BEM：`c-button--primary`）。
- 不要用类型选择器或 ID 选择器作为主要样式挂钩，除非重置或确实需要。
- `0` 后面不要带单位。十六进制能缩写就缩写。慎用 `!important`。
- 规则与规则之间空一行。

## 与组件框架的交接

- Vue 应用组件用 scoped / CSS Modules / BEM 限制范围，见 `vue.md`。
- 设计 token（颜色、间距、字号、圆角）不要在业务 CSS 里散落魔法数字；没有 token 时先在项目变量文件里建，再引用。
- 响应式优先流式布局（flex/grid）和项目已定义的断点，不要假设单一桌面宽度。
