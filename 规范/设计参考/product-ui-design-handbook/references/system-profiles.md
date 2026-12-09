# 各官方体系适用画像

选体系时用这一页，不要「每种借一点」。

## Material Design 3（Google）

适合消费级 Android / 跨平台应用，以及明确要跟 Material 组件走的产品。强项是颜色角色、动态配色、组件状态和自适应布局。2020 年代后期的 Expressive 方向更强调形状、动效和情感化，但企业中后台若已用 Ant / Fluent，不要只为了「更新」而换一套。

入口：[m3.material.io](https://m3.material.io/)

## Apple Human Interface Guidelines

适合只做或主要做 Apple 平台的产品与游戏壳层。字体、热区、安全区、系统材料（含 Liquid Glass 等平台特性）、Dynamic Type 都以它为准。网页产品不要把 iOS 17 pt 正文当桌面后台默认。

入口：[Human Interface Guidelines](https://developer.apple.com/design/human-interface-guidelines/)

## Fluent 2（Microsoft）

适合 Microsoft 系或需要跨 Windows / Web / 移动且希望接近系统语言的产品。字阶、4 网格间距、12 列和官方断点表都很可执行。在 Apple 或 Android 上，Fluent 自己也会改用平台字体。

入口：[fluent2.microsoft.design](https://fluent2.microsoft.design/)

## Ant Design（蚂蚁）

适合中文及国际企业级中后台。价值观是自然、确定性、意义感、生长性。可执行的是 14/22 字体、8 网格、24 栅格、克制用色、7:1 文本对比，以及分层阴影。React 为官方实现，Vue / Angular 等为社区实现，设计规范本身跨实现可用。

入口：[设计介绍](https://ant.design/docs/spec/introduce-cn/)

## TDesign（腾讯）

适合已经或准备采用 TDesign 组件库的腾讯系及同类中后台。价值观公开表述为包容、多元、进化、连接；用 Design Token 和明暗主题做品牌扩展。设计专题页需打开官网核对当时的字体与色板细则，不要用 Ant 的 14/22 冒充 TDesign 官方字阶。

入口：[tdesign.tencent.com/design](https://tdesign.tencent.com/design)

## Semi Design（字节跳动）

适合需要「默认质量高、又要深度主题化」的企业应用。原则是不变与多变：先有稳定默认，再通过大量 Design Token 做全局或组件级定制，并自动支持暗色（含局部暗色）。国际化、RTL 是公开能力。当前官方实现以 React 为主。

入口：[semi.design 介绍](https://semi.design/zh-CN/start/introduction)

## Arco Design

同样面向复杂中后台，价值观是清晰、一致、韵律、开放。强调减少判断次数、信息层级清楚，并在可配置范围内适应复杂业务。与 Semi 不要混用组件和 token。

入口：[设计价值观](https://www.arco.design/docs/spec/values-of-arcodesign)

## HarmonyOS 设计

适合鸿蒙多设备应用。重点不是再抄一套色板，而是多端连续：手机 / 折叠屏 / 平板 / 电脑 / 座舱 / 穿戴 / 智慧屏的布局改排、挖孔与折痕避让、热区 40vp、系统手势冲突、深色模式、分屏与悬浮窗。做鸿蒙就按华为开发者文档验收，不要只用 Material 或 HIG 代替。

入口：[设计门户](https://developer.huawei.com/consumer/cn/design/) · [UX 体验建议](https://developer.huawei.com/consumer/cn/doc/harmonyOS-guides/experience-suggestions-ux)

## 没有指定体系时

1. 先问产品形态：消费级 App、Apple 原生、Windows 原生、中文中后台、鸿蒙，还是营销落地页。
2. 中文中后台默认建议从 Ant Design、TDesign、Semi、Arco 里选一个与技术栈匹配的，不要自创第三套 14 档色板。
3. 消费级 Android 先看 Material 3；Apple 原生先看 HIG；跨 Microsoft 产品先看 Fluent 2。
4. 营销落地页如果要避免模板味，再配合已有的去模板味技能，而不是把本手册的中后台克制风格硬套到品牌展示页上。
