---
name: product-ui-design-handbook
description: 做产品级网页或 App 的视觉与交互规范时使用。用于选择和校对间距、字体、色彩、组件状态与动效，并在 Material 3、Apple HIG、Fluent 2、Ant Design、TDesign、Semi、Arco、鸿蒙设计体系之间裁定，而不是混用 token 或把作品集风格套进产品界面。
---

# 前端美术 UI 设计规范

为产品级网页和 App 做视觉与交互决策时使用本技能。先选设计体系，再按决策顺序写全：字体、色彩、间距布局、组件状态、动效与无障碍。不要把不同官方体系的 token 混在同一个界面里。冲突先看本文件的裁断，细节以 `references/sources-and-conflicts.md` 为准。

本文件是操作摘要，附官方链接，不是整站镜像。实施时仍以所选体系的官网为准。

## 何时使用

- 为网页、后台、SaaS 或 App 制定或执行视觉规范
- 选择字号、行高、色彩、间距、圆角、阴影、栅格
- 设计或评审按钮、表单、导航、对话框、空状态、暗色模式
- 多个设计体系的口径打架，需要裁定
- 把设计稿翻译成可执行的 token 和组件状态

不用于游戏 HUD / 背包 / 技能栏（见「游戏UI设计规范」）。不用于用「去 AI 模板味」去禁掉官方体系指定的系统字体。不是 Dribbble / 站酷作品集临摹手册。

## 查阅顺序

| 需要 | 打开 |
| --- | --- |
| 各体系角色、冲突与裁断 | `references/sources-and-conflicts.md` |
| 字体与字阶 | `references/typography.md` |
| 色彩、对比度、暗色 | `references/color-contrast.md` |
| 间距、栅格、触控热区、响应式 | `references/spacing-layout.md` |
| 组件状态、文案、动效 | `references/components-states-motion.md` |
| 各官方体系的适用画像 | `references/system-profiles.md` |

## 决策顺序

每做一个界面或组件，按这个顺序写清选择。后一项不得吞掉前一项。

1. **先锁定设计体系。** 问清产品已经在用哪一套：Material 3、Apple HIG、Fluent 2、Ant Design、TDesign、Semi、Arco、鸿蒙，还是项目自建 token。没有指定时，按产品类型选一套，并在说明里写明，不要「每种体系借一点」。
2. **字体层级。** 先定正文字号和有限的几级标题，再决定字重与行高。一套界面里字阶要克制（Ant Design 建议通常 3–5 级，展示页除外）。
3. **色彩角色。** 先映射语义色（品牌 / 文本 / 背景 / 成功 / 警告 / 错误 / 禁用），再取具体色值。业务代码引用 token 名，不要散落硬编码。
4. **间距与布局。** 用 4 或 8 的网格做间距；用栅格、边距和分组来表达关系，而不是靠随机的 13px、22px。
5. **触控与指向热区。** 热区按平台最小尺寸执行（见下方裁断），视觉可以略小，但可点区域不能小于下限。
6. **组件状态。** 每个可交互组件至少考虑：enabled、disabled、hover（非触控）、focus、pressed / loading、error。空状态要说明原因并给出下一步。
7. **动效。** 只为反馈、转场或层级变化服务。尊重 `prefers-reduced-motion` / 系统减弱动态设置。
8. **无障碍验收。** 对比度、不只靠颜色传达、键盘焦点可见、语义与文本缩放。对照度以 WCAG 为跨体系地板。

## 日常必须守住的规则

**一个产品，一套体系。** 不要把 Material 的颜色角色直接贴进 Ant Design 页面，也不要用 Fluent 的字阶去改已经按 14 / 22 运行的中后台。

**对比度是地板，不是风格选项。** 普通文本至少 4.5:1，大号文本至少 3:1（WCAG AA；Fluent 与 Material 均采用这一对阈值）。Ant Design 中正文与标题还建议达到 7:1（AAA），在 Ant 项目里按更高标准执行。

**热区大于视觉。** 图标可以是 24，热区仍要达到平台下限。相邻热区之间留出间隙（Material / Google Playables：至少 8 dp）。

**中性色也要能读。** 灰字叠彩色背景、浅灰叠浅底，是最常见的不合格。Ant Design 强调企业级用色要克制，为传信、引导和反馈服务，而不是装饰先行。

## 冲突裁断（日常六条）

完整对照见 `references/sources-and-conflicts.md`。

1. **已选定的官方体系优先。** token、字阶、圆角、阴影都走这一套。其他体系只作对照，不混用。
2. **跨体系的无障碍地板是 WCAG。** 任何体系不得把正文对比度降到 AA 以下。体系有更高要求（如 Ant 的 7:1）时，跟该体系。
3. **触控热区按平台。** Apple：默认 44×44 pt（无障碍表同时给出下限 28×28 pt，常规交互不要按下限做）；Material / Android / Google 相关指南：48×48 dp；Fluent：iOS 与 Web 44×44，Android 48×48；鸿蒙：点击热区不得小于 40vp×40vp。跨平台或未指定的移动端产品，按更严的适用值执行——Android 路径用 48，Apple 原生用 44，不要低于 44。
4. **间距用 4 / 8 网格。** Ant Design 网格基数为 8；Material 以 8 dp 为常用步进；Fluent 全局间距以 4 为基数（并单独收了 2 / 6 / 10 用于图标对齐）。不要为「看起来紧一点」发明网格外的奇数间距，除非该体系 token 已有对应值。
5. **字体跟体系，不跟「反模板」禁令。** HIG 用 San Francisco；Fluent 在 Windows / Web 用 Segoe，在 Apple 平台改用 SF，在 Android 用 Roboto；Ant Design 明确推荐系统字体栈；Material 有自己的类型角色。`unslop-anything` / `slopbane` 这类技能适用于没有指定体系、需要避免通用模板味的营销或展示界面，不能用来禁止官方体系指定的系统字体。
6. **暗色模式跟所选体系的表面色，不要凭感觉用纯黑或纯白。** Material 用基于色调的表面角色，而不是旧的 +1～+5 叠加；Ant Design 的暗色中性色是官方 token（其中布局背景可以是 `#000000`）。不要用一套体系的暗色公式去改另一套。

## 常见错误

- 同一界面混用两套主色和两套字阶
- 用 13px、15px、22px 这种网格外间距「微调到好看」
- 视觉按钮很小，热区也跟着变小
- 只有成功态，没有 hover / focus / disabled / error
- 用颜色单独表示错误或必填
- 把展示型作品集的极繁排版套进要扫读和高效录入的中后台
- 为了避免「AI 味」而扔掉已经选定的设计体系

## 官方入口（不要整站镜像）

- [Material Design 3](https://m3.material.io/) · [字体](https://m3.material.io/styles/typography/applying-type) · [间距](https://m3.material.io/foundations/layout/grids-spacing/spacing) · [颜色](https://m3.material.io/styles/color/overview)
- [Apple Human Interface Guidelines](https://developer.apple.com/design/human-interface-guidelines/)（正文也提供 `.md`，如 [Layout](https://developer.apple.com/design/human-interface-guidelines/layout.md)、[Typography](https://developer.apple.com/design/human-interface-guidelines/typography.md)、[Buttons](https://developer.apple.com/design/human-interface-guidelines/buttons.md)、[Accessibility](https://developer.apple.com/design/human-interface-guidelines/accessibility.md)）
- [Fluent 2](https://fluent2.microsoft.design/) · [字体](https://fluent2.microsoft.design/typography) · [布局](https://fluent2.microsoft.design/layout/)
- [Ant Design 设计介绍](https://ant.design/docs/spec/introduce-cn/) · [价值观](https://ant.design/docs/spec/values-cn/) · [色彩](https://ant.design/docs/spec/colors-cn/) · [字体](https://ant.design/docs/spec/font-cn/) · [布局](https://ant.design/docs/spec/layout-cn/) · [阴影](https://ant.design/docs/spec/shadow-cn/)
- [TDesign](https://tdesign.tencent.com/design)
- [Semi Design 介绍](https://semi.design/zh-CN/start/introduction)
- [Arco Design 价值观](https://www.arco.design/docs/spec/values-of-arcodesign)
- [HarmonyOS 设计](https://developer.huawei.com/consumer/cn/design/) · [应用 UX 体验建议](https://developer.huawei.com/consumer/cn/doc/harmonyOS-guides/experience-suggestions-ux)（该页标注更新于 2026-11-26）
