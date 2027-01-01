# DroneSuite · 无人机在未知环境中导航

**2026 · ROBO040T · Satyaki Maitra 与 Harshil Shah**<br>
[阅读完整项目故事](../projects/2026-robo040t.md) · [ISEF 官方摘要](https://abstracts.societyforscience.org/Home/FullAbstract?projectId=28387) · [参赛当月的作者通讯](https://activeinference.institute/newsletter/2026-may/) · [后续讲解视频](https://activeinference.institute/video/applied-active-inference-symposium-2026-talk-17/)

## 参赛时做到哪一步？ { #evidence }

在无法依靠卫星定位、没有先验地图的场景里，无人机需要边探索边决定往哪里走。参赛摘要报告了两个模拟器的数千轮测试。团队在 2026 年 5 月的研究通讯中提到，MockSim 和 Microsoft AirSim 已经测试，Gazebo 和实体无人机是扩展方向。可在通讯页面搜索 **DroneSuite**。

这是一个与仿真交付很接近的决赛入围案例。作者提到的第一名来自地方赛。在 [2026 学科奖](https://www.societyforscience.org/press-release/regeneron-isef-2026-full-awards/) 和 [专项奖](https://www.societyforscience.org/press-release/regeneron-isef-2026-special-awards-ceremony/) 名单中未查到该展位号。

## 一次决策包含哪些部分？ { #system }

| 环节 | 研究中的做法 | 适合展示的记录 |
| --- | --- | --- |
| 感知 | 利用激光雷达与深度相机观测周围环境 | 原始观测与可通行区域图 |
| 记忆 | 随探索更新空间信息 | 不同时间点的地图变化 |
| 规划 | 在探索未知区域与向目标前进之间选择下一航点 | 候选路径与最终选择 |
| 执行 | 底层控制器驱动虚拟四旋翼 | 实际模拟轨迹、碰撞和耗时 |

## 完成率和碰撞率为什么不相加？ { #results }

| 模拟器 | 任务完成率 | 碰撞率 |
| --- | ---: | ---: |
| Microsoft AirSim | 100% | 2% |
| 自研 MockSim | 约 99% | 7% |

数据来自官方摘要。两个指标衡量不同事件。到达目标并不自动意味着全程没有碰撞，摘要也没有给出逐回合的联合分布。不能从表中直接算出精确的无碰撞完成率。

准备自己的实验时，可以为每个回合单独记录“是否到达”和“是否碰撞”，再统计同时达到两个要求的回合。作者的后续研究名为 **VAMAI**，后续视频不是当年展位录像。

[回到案例库](index.md#p-28387) · [研究指标与空白日志](../guide/testing.md)
