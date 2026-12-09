---
name: game-ui-design-handbook
description: 设计或评审网页游戏、手游、小游戏的 HUD、菜单、背包、技能栏、活动弹窗和反馈时使用。用于按平台裁定触控热区、安全区、参考分辨率和可读性，区分界面所在位置（非叙事 / 叙事 / 空间 / 元界面），并避免把原画或产品级 App 导航套进游戏界面。
---

# 游戏 UI 设计规范

为网页游戏、手游、小游戏做 HUD 和菜单决策时使用本技能。先定平台和输入方式，再按决策顺序写全：信息优先级、界面所处位置、锚点与安全区、热区、状态与反馈、无障碍。不要把产品级 App 的导航习惯或原画概念图直接当成 HUD 规范。

本文件是操作摘要，附官方链接，不是引擎 API 教程，也不镜像整站。

## 何时使用

- 设计或返修 HUD、血条、小地图、技能栏、快捷栏
- 做背包、商店、活动弹窗、暂停 / 设置、引导
- 适配手机安全区、刘海、横竖屏、超宽屏或电视
- 裁定 44 / 48 热区、750×1334 或 1080p 等参考尺寸
- 检查反馈、暂停态、结束态和可访问性

不用于角色原画、场景概念图、三渲二角色美术。不用于引擎组件怎么拖（UGUI / UI Toolkit / Cocos，那是实现层）。产品官网或 App 的企业级视觉走「前端美术UI设计规范」。

## 查阅顺序

| 需要 | 打开 |
| --- | --- |
| 各源角色、冲突与裁断 | `references/sources-and-conflicts.md` |
| HUD 分区、锚点、安全区、信息优先级 | `references/hud-and-layout.md` |
| 触控、手柄、键盘与热区 | `references/touch-and-input.md` |
| 背包、菜单、弹窗、反馈、引导 | `references/inventory-menus-feedback.md` |
| 无障碍底线 | `references/accessibility.md` |
| 微信小游戏、Apple、Playables 等平台差异 | `references/platform-notes.md` |

## 决策顺序

每做一个界面，按这个顺序写清选择。

1. **平台与输入。** 微信小游戏、Apple、Android、网页 Playable、主机 / 电视，还是多端？输入是拇指、手柄、键鼠还是都要？参考分辨率和热区都由此决定。
2. **列出输入与输出。** 玩家必须做的事（移动、攻击、暂停、用物品）和游戏必须告诉他们的事（生命、目标、危险、冷却）。这是 Unity 官方入门流程的第一步。
3. **按重要性与变化频率排序。** 关键且常变的信息放在容易看到的位置；少用的放进菜单。能按上下文切换的，不要常驻占屏。
4. **决定界面住在哪里。** 非叙事 HUD、叙事性（世界内）、空间（3D 空间里但非世界物）、元界面（全屏闪红等）。大多数游戏会混合；全叙事很难，要早规划。
5. **锚点、缩放与安全区。** 用边、角、中心锚点和容器排版，不要写死单一分辨率的 x,y。关键 HUD 必须让开安全区；装饰可出血。
6. **热区与操作分区。** 常用操作放在拇指或手指能稳定按到的区域，毁坏性或付费操作远离误触区。热区按平台下限执行。
7. **状态与即时反馈。** 每个输入都要在极短时间内有可见反馈，最好加上声音或振动。写全按钮状态、暂停态、结束态、弹窗关闭方式。
8. **减法和试玩。** 能用条就不要常驻一长串数字；能在低血时再出现的，就不要一直挡视野。看别人玩，找出犹豫点。

## 日常必须守住的规则

**屏幕中央留给玩。** Unity 明确建议：关键 HUD 靠近边缘，中央留给动作。不要把活动入口、广告和互推塞进主视觉区。

**热区与视觉分开。** Apple 游戏控件：常用控件至少 44×44 pt，次要如菜单至少 28×28 pt，并且要有看得见的按下态（手指挡住按钮时仍能通过发光等感知）。Material / Playables：48×48 dp，间距至少 8 dp。

**信息不要只靠一种通道。** 颜色、形状、文字或图标至少两种；必要信息不能只靠声音。这是 Game Accessibility Guidelines 的基本项，也被 Unity 和 Apple 游戏指南采用。

**暂停就是暂停。** 菜单要立刻停下游戏，并明确写出「已暂停」和如何继续，避免玩家以为卡死。Playables 与 Unity 都强调这一点。

## 冲突裁断（日常六条）

1. **平台官方指南优先于通用口诀。** 微信小游戏用 750×1334（9:16）作为设计稿基准并做刘海适配；Apple 用各平台字号和 44 pt 热区；Playables 用画布自适应和 48 dp。不要把微信的稿基准套到电视 HUD 上。
2. **热区按平台，跨平台就上取严。** Apple 原生常用 44，Android / Playables 用 48。多端手游按 48 更安全，但 Apple 审核与 HIG 仍以 44 为常用默认。
3. **字号按观看距离。** 手机、显示器、电视不是同一套 px。Apple 给了平台默认 / 最小字号（电视默认 29 pt）。不要把手机字号直接放到电视上。
4. **安全区和拇指热区同时成立。** 既不能让血条钻进刘海，也不能把常用技能键放到拇指够不到或系统手势冲突的位置。
5. **产品 App 的底部标签栏不是游戏 HUD 模板。** 游戏优先上下文切换和边缘锚点；不要为了「像 App」把战斗中的视野做成常驻多 Tab。
6. **运营与变现不能压过可读和误触。** 微信指南禁止强迫分享、禁止互推占据主视觉或大面积诱导点击。奖励型广告可以设计，但不能让关闭按钮难找。

## 常见错误

- 为了「把端游的信息都塞进手机」而缩小所有按钮
- 背包拖拽没有吸附和误操作确认，贵重物品一滑就丢掉
- 只在中央堆 UI，或只在刘海里放血条
- 没有按下态，技能是否点到全靠猜测
- 手柄打开菜单后没有默认焦点，或焦点逃出模态
- 用桌面键盘提示给手柄玩家
- 引导是一长段规则说明，而不是边玩边学

## 官方入口

- [Unity：Video Game UI Basics](https://unity.com/blog/video-game-ui-ux-basics)（2026-10-23）
- [Apple HIG：Designing for games](https://developer.apple.com/design/human-interface-guidelines/designing-for-games.md) · [Game controls](https://developer.apple.com/design/human-interface-guidelines/game-controls.md) · [Typography](https://developer.apple.com/design/human-interface-guidelines/typography.md)
- [微信小游戏设计指南](https://developers.weixin.qq.com/minigame/design/)（页面标注最后编辑 2026-07-04）
- [Google Playables 设计最佳实践](https://developers.google.com/youtube/gaming/playables/certification/best_practices_design)（页内标注 Last updated 2026-10-26 UTC）
- [Roblox：UI and UX design](https://create.roblox.com/docs/en-us/production/game-design/ui-ux-design)
- [Game Accessibility Guidelines（Basic）](https://gameaccessibilityguidelines.com/basic/)
