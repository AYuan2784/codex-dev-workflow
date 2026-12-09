# 来源、许可与冲突裁断

本技能是 2026-12-03（America/Chicago，CST）整理的操作摘要。官方设计体系仍归各公司所有；这里只提炼可执行要点并附链接，不镜像站点、不附官方 UI kit 源文件。

## 来源角色

| 来源 | 角色 | 许可 / 使用边界 | 新旧程度 |
| --- | --- | --- | --- |
| [Material Design 3](https://m3.material.io/) | Google 开放设计体系；消费级移动与跨平台产品的默认对照 | 公开规范；摘要要点，不复制整库 token | 现行 M3，含 Expressive 更新（颜色与对比度档位等持续迭代，站点在 2026 年仍为官方入口） |
| [Apple HIG](https://developer.apple.com/design/human-interface-guidelines/) | Apple 平台（iOS/iPadOS/macOS/tvOS/visionOS/watchOS）的布局、字体、热区与无障碍 | Apple 版权文档；只引用可执行数值并链接官方 `.md` | 2026 年仍在更新（如 Accessibility 页 2025-03 修订，Layout / Accessibility 文档 Last-Modified 可见 2026-12-01） |
| [Fluent 2](https://fluent2.microsoft.design/) | Microsoft 跨平台产品的字阶、间距、栅格与断点 | 公开设计体系；摘要表中的官方数值并链接 | 现行 Fluent 2 |
| [Ant Design 设计文档](https://ant.design/docs/spec/introduce-cn/) | 中文企业级中后台的默认对照（价值观、色板、14/22 字体、8 网格、阴影层级） | 公开设计文档；组件库代码为开源，设计文档勿整页照抄 | 现行；品牌色文档记为 `#1677ff` |
| [TDesign](https://tdesign.tencent.com/design) | 腾讯企业级设计体系 | 公开站点。本轮其设计价值观专题页为前端渲染，完整正文未稳定抓取；价值观与部分 token 来自官方站可访问页面 | 现行（组件概览页曾出现 2026-11-26 更新时间） |
| [Semi Design](https://semi.design/zh-CN/start/introduction) | 字节跳动企业级体系：稳定默认 + 主题化（不变与多变） | 公开文档；组件实现另有开源许可 | 现行 |
| [Arco Design](https://www.arco.design/docs/spec/values-of-arcodesign) | 字节跳动另一套中后台体系：清晰、一致、韵律、开放 | 公开文档 | 现行。与 Semi 不要混称为「同一套 token」 |
| [HarmonyOS 设计](https://developer.huawei.com/consumer/cn/design/) 与 [UX 体验建议](https://developer.huawei.com/consumer/cn/doc/harmonyOS-guides/experience-suggestions-ux) | 鸿蒙多设备布局、热区与系统特性适配 | 华为公开开发者文档 | UX 建议页标注更新 2026-11-26；设计门户同时介绍 HarmonyOS 7 多设备指南 |
| WCAG（对比度阈值被 Material、Fluent、Ant、Playables 等引用） | 跨体系无障碍地板 | 公开标准 | 2.1/2.2 的对比度阈值在各体系中仍被采用 |

社区线索（只发现、不下载）：掘金等关于 Ant Design Vue 与 Element Plus 的选型讨论，结论是「选定后把该库主题变量写进规范」，不在本手册里指定默认组件库。站酷 / Dribbble / Behance 作品集不当规范。

## 明确不收

- 整站镜像、官方 Figma/Sketch UI kit、收费套件
- 把 `unslop-anything`、`slopbane`、SkillHub 上 Frontend Design Pro / 前端设计 这类「反 AI 模板味」手册再复制一份。目录里已有去模板味技能；本手册管官方体系的可执行规范
- 用个人作品集截图充当间距或色彩标准

## 冲突对照

### 触控热区

- Apple HIG Buttons：一般规则，按钮命中区域至少 44×44 pt；visionOS 为 60×60 pt。
- Apple HIG Accessibility 表：iOS/iPadOS 默认 44×44、最小 28×28；macOS 默认 28×28、最小 20×20；visionOS 默认 60×60、最小 28×28；watchOS 默认 44×44、最小 28×28。常规产品交互按「默认」做，不要把最小尺寸当设计目标。
- Material / Google Playables：至少 48×48 dp，目标之间至少 8 dp。视觉可以小于热区。
- Fluent Layout：为满足最小热区，iOS 与 Web 44×44，Android 48×48。
- 鸿蒙 UX 建议：点击热区不得小于 40vp×40vp。
- **裁断**：见 SKILL 第 3 条。给鸿蒙原生用 40vp 是官方下限，但不要用它去降低 iOS 的 44 或 Android 的 48。

### 正文字号

- Ant Design：主字体从 12 升到 14，对应行高 22；数字推荐 `tabular-nums`。
- Fluent Web：Body 1 为 14px / 20px。
- Apple：iOS/iPadOS 默认 17 pt、最小 11 pt；macOS 默认 13 pt、最小 10 pt；tvOS 默认 29 pt、最小 23 pt；visionOS 默认 17 pt、最小 12 pt；watchOS 默认 16 pt、最小 12 pt。
- Material：用 display / headline / title / body / label 五类角色，各有大中小，不提供「唯一正文 px」当作跨产品常量。
- **裁断**：跟所选体系。不要把 iOS 的 17 pt 当成中后台网页默认，也不要把 Ant 的 14 套进 iOS App。

### 对比度

- Material：小字 4.5:1，大字 3:1；超链接还要下划线。
- Fluent：标准文本至少 4.5:1；大号文本（约 18.5px 粗体或 24px 常规以上）至少 3:1。
- Ant Design：正文、标题与背景保持 7:1 以上（AAA）。
- **裁断**：AA（4.5 / 3）是地板；做 Ant Design 产品时按 7:1。

### 暗色与「不要纯黑」

- 不少经验文章和去模板味技能会写「暗色不要用 `#000`」。
- Ant Design 官方中性色表里，暗色布局背景可以是 `#000000`，文本用带透明度的白。
- Material 3 不再用旧的 elevation +1～+5 表面色，改用基于 tone 的表面角色，并且调整过浅色表面 tone 与暗色表面。
- **裁断**：听所选体系的表面 token，不要用口诀覆盖官方色表。

### Semi 与 Arco

二者都来自字节跳动系，但价值观与实现不同：Semi 强调「不变的默认基础 + 多变的主题化」；Arco 强调「清晰、一致、韵律、开放」。不要把两套组件和 token 混在一个产品里。

### TDesign 文档完整度

TDesign 设计专题页本轮未能稳定抽取与 Ant Design 同等详细的字体表。已核实的公开信息包括价值观「包容、多元、进化、连接」，以及组件文档中可见的品牌色与「行高 = 字号 + 8」等标记。细则以官网当场页面为准，不要用其他体系的表去填空白。
