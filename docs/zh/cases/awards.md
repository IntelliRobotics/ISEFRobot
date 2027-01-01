---
title: 2025–2026 获奖对照
description: 从获奖名单和官方摘要判断哪些机器人项目使用仿真，区分整机任务、控制模型、实物测试和相邻方法。
---

# 2025–2026 年，哪些仿真研究获了奖？

两届都有使用仿真的获奖项目。**能否确认整台机器人只在仿真里运行就获奖了？** 在本站选录的 22 项获奖研究中，公开资料还不足以确认这样的先例。摘要能说明作者报告了哪些测试，通常无法还原展位上的全部材料。

[查看这两届的 22 项获奖记录](index.md?year=2025-2026&award=winner){ .md-button .md-button--primary }
[查看以仿真为主的案例](index.md?type=sim){ .md-button }

## 两届分别有哪些记录？ { #award-counts }

| 年份 | 学科奖 | 仅专项奖 | 项目数 |
| --- | ---: | ---: | ---: |
| [2025](index.md?year=2025&award=winner) | 9 | 1 | 10 |
| [2026](index.md?year=2026&award=winner) | 10 | 2 | 12 |
| 合计 | 19 | 3 | 22 |

按项目计数。同一项目同时获两类奖时只记一次，归入学科奖。所选项目涉及机器人和相关方法，不能用这些数量计算 ISEF 的获奖率。[筛选说明](index.md#method) · [官方获奖名单](../resources.md#awards)

按公开的验证方式划分，15 项[包含实物](index.md?year=2025-2026&award=winner&type=hybrid)，4 项侧重[部件或控制模型](index.md?year=2025-2026&award=winner&type=part)，3 项适合借鉴[实验方法](index.md?year=2025-2026&award=winner&type=method)。这些是本站的阅读分类。

## 2025 年，先看控制和部件 { #year-2025 }

- **[ROBO045 · MyoAssist](https://abstracts.societyforscience.org/Home/FullAbstract?projectId=27005)，机器人学科一等奖。** 研究用神经肌肉力学模型测试外骨骼助力控制。阅读时分开标出模型此前经过什么验证、本次控制器又做了什么测试。摘要未交代是否制造了整台外骨骼。
- **[ROBO074T · AID](https://abstracts.societyforscience.org/Home/FullAbstract?projectId=27409)，机器人学科三等奖。** 研究让强化学习算法修改桨叶几何，用流体仿真评估气动表现。适合参考如何设置初始设计和约束。结论范围是桨叶，整机飞行表现仍需另测。

!!! tip "读原始数字时，先核对工况"
    AID 摘要给出改进后升力 14.44 N、阻力约 2.76 N，另报升阻比 2.3。若前两项对应同一工况，相除约为 5.23。摘要不足以解释差异。引用前应核对原表、计算定义和测试条件，不宜自行改写作者报告的数值。

[2025 学科奖名单](https://www.societyforscience.org/press-release/regeneron-isef-2025-full-awards/) · [2025 专项奖名单](https://www.societyforscience.org/press-release/regeneron-isef-2025-special-awards-winners/)

## 2026 年，先看轨迹和重复试验 { #year-2026 }

- **[ENBM094 · 三维耳部模型中的机器人运动](https://abstracts.societyforscience.org/Home/FullAbstract?projectId=28842)，利哈伊大学和西湖大学专项奖。** 可参考如何同时报告路径偏差、关节速度波动与平滑性。项目还涉及扫描与建模，现有记录不足以确认所有环节都在仿真里完成。
- **[SFTD007 · CLEAR](https://abstracts.societyforscience.org/Home/FullAbstract?projectId=27668)，软件设计四等奖。** 作者在不同通信条件下为每个配置使用 10 个随机种子。可借鉴这种对照方法。题目研究的是多智能体通信，10 次也不是竞赛规定。
- **[ROBO046T · 四足机器人](https://abstracts.societyforscience.org/Home/FullAbstract?projectId=28504)，机器人学科四等奖。** 项目把训练过的步态转移到其他仿真器和实体机器人。摘要的 5.6% 速度跟踪误差对应 MuJoCo，引用时应注明平台。

[2026 学科奖名单](https://www.societyforscience.org/press-release/regeneron-isef-2026-full-awards/) · [2026 专项奖名单](https://www.societyforscience.org/press-release/regeneron-isef-2026-special-awards-ceremony/)

## 如果成果就是可运行的虚拟机器人 { #virtual }

**想学实验设计**，先看 [DroneSuite](drone-suite.md) 如何分开统计任务完成率与碰撞率，以及 [CEDA](ceda.md) 如何把同一策略交给飞控软件。两项均入围 2026 年总决赛，所查国际获奖名单未列出这两项。

**想找更早的获奖先例**，可以读 2023 年的 [ROBO055 · 模拟精确着陆](index.md#p-24172) 和 [ROBO003 · 虚拟场景导航](index.md#p-23219)。这两项分别获机器人学科一等奖和四等奖。核心任务在仿真中检验，展位是否有其他实物仍属未知。[2023 官方名单](https://www.societyforscience.org/press-release/regeneron-isef-full-awards-2023/)

[设计自己的对照实验](../guide/testing.md) · [核对参赛资格](../rules/index.md) · [核对展板和离线演示要求](../rules/display.md)
