# 字体

选定体系后再用对应字阶。不要混表。

## 跨体系原则

- 先定正文，再定有限几级标题。Ant Design 建议在一个系统里（展示页除外）字阶控制在 3–5 种，字重多数时候只需 400 与 500（英文加粗可用 600）。
- 大标题行高约 1.2 倍字号，正文约 1.5 倍，是 Material 对大字号 / 小字号的建议；若体系另有官方行高表，用官方表（Ant 14/22，Fluent 各档有固定行高）。
- 表格、时钟、排行榜等会跳动的数字，用等宽数字（`tabular-nums` / tabular figures）。Material 与 Ant Design 都明确提过。
- 尽量少混字体家族。Apple 还指出：即便高度定制，混太多字体也会打乱层级。
- 避免过细字重。Apple：系统字体里优先 Regular / Medium / Semibold / Bold，避免 Ultralight / Thin / Light，尤其是小字。
- 文本缩放时，优先放大用户真正要读的内容，不必让所有装饰性标签一起变。Apple 用游戏里的对话 vs 飘字伤害作例子。

## Material 3 角色

五类角色，各有 Large / Medium / Small：

- **Display**：最短、最强调，适合大屏短数字或短句；可用更有表现力的字体。
- **Headline**：较小屏幕上的短强调文本。
- **Title**：中等强调的短标题，如栏目标题、App bar。表现型字体要谨慎。
- **Body**：长文阅读。不要用装饰字体做正文。
- **Label**：组件内文本或极小说明；按钮常用 label large。

超链接在表面色上默认用 primary（也可用 tertiary 降低强调），并且必须有下划线。

## Fluent 2 Web 字阶（Segoe UI）

官方 Web 表（Name / Size / Line-height）包括：Caption 2 10/14、Caption 1 12/16、Body 1 14/20、Subtitle 2 16/22、Subtitle 1 20/26、Title 3 24/32、Title 2 28/36、Title 1 32/40、Large Title 40/52、Display 68/92。重量以 Regular / Semibold / Bold 区分同级的 Strong 变体。

其他平台不要套 Web 这一列：Windows 用 Segoe UI Variable 且档位更少；macOS / iOS 用 SF；Android 用 Roboto。见 [Fluent Typography](https://fluent2.microsoft.design/typography)。

Fluent 文案用 sentence case，不要靠全大写制造强调。

## Ant Design

- 字体家族优先系统界面字体，并给出跨平台回退栈（`-apple-system, BlinkMacSystemFont, 'Segoe UI', Roboto, ...`）。
- 主字体 14，行高 22。
- 字阶受五声音阶与自然律启发，共 10 档；具体每一档的展示以官网字体页为准，不要凭记忆补一张完整 px 表。
- 颜色层级要满足其 7:1 建议。

## Apple HIG 默认 / 最小字号

| 平台 | 默认 | 最小 |
| --- | --- | --- |
| iOS, iPadOS | 17 pt | 11 pt |
| macOS | 13 pt | 10 pt |
| tvOS | 29 pt | 23 pt |
| visionOS | 17 pt | 12 pt |
| watchOS | 16 pt | 12 pt |

系统字体家族是 San Francisco（SF Pro 等）。支持 Dynamic Type 时，用系统文本样式，并在更大辅助功能字号下检查不要裁切或重叠。游戏文字也要按平台测试可读性，必要时加衬底，不要把过小字直接叠在场景上。

## 中文产品补充

中文正文的行长不要过宽；Ant / 多数中后台把内容区放在栅格里，而不是拉满 1920。中英文混排时，跟所选体系的字体栈，不要另外塞第三套展示字体，除非品牌规范明确要求。
