# 来源、许可与冲突裁断

本技能是 2026-12-03（America/Chicago，CST）整理的操作摘要。只提炼可执行要点并附官方链接，不镜像站点，不打包引擎工程或商业 UI kit。

## 来源角色

| 来源 | 角色 | 许可 / 使用边界 | 新旧程度 |
| --- | --- | --- | --- |
| [Unity 官方博客：Video Game UI Basics](https://unity.com/blog/video-game-ui-ux-basics) | 入门流程、HUD / 菜单 / 提示 / 反馈、四种界面位置、通用可用性原则 | Unity 官方公开文章（2026-10-23） | 新，且与本轮日期接近 |
| [Apple HIG 游戏相关](https://developer.apple.com/design/human-interface-guidelines/designing-for-games.md) | Apple 平台上的开场、默认设置、通过玩来教、可感知性；控件热区与按下态 | Apple 版权；引用数值并链接官方 `.md` | 现行；游戏排版示例也写在 Typography 页 |
| [微信小游戏设计指南](https://developers.weixin.qq.com/minigame/design/) | 微信环境的稿基准、传播与留存、互推与分享红线、创收方式边界 | 微信开放文档，公开可查阅 | 标注最后编辑 2026-07-04 |
| [Google Playables 设计最佳实践](https://developers.google.com/youtube/gaming/playables/certification/best_practices_design) | 画布缩放、清晰渲染、48 dp 热区、按钮状态、键盘 Esc、暂停 / 结束 / 教程 | Google 官方公开文档 | 页内 Last updated 2026-10-26 UTC |
| [Roblox Creator 文档：UI and UX](https://create.roblox.com/docs/en-us/production/game-design/ui-ux-design) | 信息层级、注意力、上下文按钮切换、低摩擦流程 | 官方公开文档 | 现行 |
| [Game Accessibility Guidelines Basic](https://gameaccessibilityguidelines.com/basic/) | 跨项目的无障碍基本项 | 公开指南；Playables 与 Unity 均指向它 | 现行基本级 |
| [HarmonyOS UX 体验建议](https://developer.huawei.com/consumer/cn/doc/harmonyOS-guides/experience-suggestions-ux) | 鸿蒙设备上的热区、挖孔、分屏等，若游戏发鸿蒙则要看 | 华为公开文档（2026-11-26 更新） | 现行 |

补充线索，**不作为与官方平级的裁定者**：

- SkillHub / [gamedev-skills 的 game-ui-ux](https://skillhub.360.com/skills/gamedev-skills/awesome-gamedev-agent-skills/game-ui-ux)（Apache 2.0 仓库中的引擎中立操作建议：锚点、安全区、手柄焦点、用事件驱动 HUD）。本轮没有把整个 79 项游戏 skill 大包搬进目录，避免变成完整平台式工具包，只吸收与官方一致的操作点。
- 微信指南里的拇指热区图是官方建议的一部分，但页面以图为主，本摘要不凭空重绘分区坐标。设计时打开原文图对照。

## 明确不收

- 原画、场景概念、收费 UI kit、来路不明的 HUD 贴图包
- 需要自行部署的完整游戏制作平台
- 把产品级 Ant Design / Material 组件审美直接当战斗 HUD 规范

## 冲突对照

### 参考分辨率

- 微信：多数用户为 9:16（指南引用 2019-07 数据），建议设计稿基准 4.7 寸的 750×1334，再等比兼容，刘海屏单独方案。
- 通用 PC / 主机实践（含 game-ui-ux 的操作建议）：常以 1920×1080 为参考，再定义 contain / expand 与超宽的锚点策略。
- Playables：必须适应画布尺寸与方向；不能完整响应时用 letterbox / pillarbox，避免画布内部出现意外滚动条。
- **裁断**：按发行平台选基准。微信小游戏不要改用 1080p 横屏当唯一稿；主机不要用 750 竖屏当唯一稿。多端则准备至少两套锚点方案。

### 热区

- Apple 游戏控件：常用 ≥ 44×44 pt，次要（如菜单）≥ 28×28 pt。
- Playables / Material：≥ 48×48 dp，间距 ≥ 8 dp；视觉 24 也可以，用 padding 补足热区。
- 鸿蒙应用：≥ 40vp×40vp。
- **裁断**：见 SKILL。不要把 Apple 的 28 pt「次要下限」用在开火、跳跃、确认等高频键上。

### 字号

- Apple 平台表：iOS 默认 17 / 最小 11 pt，tvOS 默认 29 / 最小 23 pt 等，游戏文字也要在各平台测试，过小就要放大或加衬底。
- Playables：小于 18pt（粗体小于 14pt）的文字对比度至少 4.5:1，其余至少 3:1；并要求字号能随分辨率缩放或让玩家调节。
- game-ui-ux 作为社区操作建议曾提到：电视 / 主机 1080p 下默认文字不宜小于约 26 px，PC 约 18 px，且可放大到 200% 而不丢内容。这不是 Apple 原文，仅当电视可读性的额外检查，不能覆盖 tvOS 的 29 pt 默认建议。
- **裁断**：先满足平台官方默认 / 最小和 WCAG 对比度，再按观看距离加大。

### 中心清空 vs 上下文切换

- Unity：中心留给玩，常驻信息靠边缘。
- Roblox：按当前任务切换按钮与信息，避免小屏堆满。
- 二者兼容：常驻的是少数关键状态；其余按上下文出现。不要理解成「屏幕上什么都可以一直放在边上」。
