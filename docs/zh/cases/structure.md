# 同一结构能实现两种目标形变吗？

**2025 · ROBO008T · Alexander Reimer 与 Matteo Friedrich**<br>
[阅读完整项目故事](../projects/2025-robo008t.md) · [ISEF 摘要](https://abstracts.societyforscience.org/Home/FullAbstract?projectId=26107) · [作者图解](https://alexreimer.de/en/projects/mnns/summary/) · [开源仿真代码](https://github.com/Alexander-Reimer/Simulation-of-MNNs) · [早期德文论文](https://github.com/Alexander-Reimer/Simulation-of-MNNs/blob/paper/2024/JuFo_bundesweit/main.pdf)

## 为什么适合机械设计团队？ { #value }

团队研究机械神经网络。弹簧连接成重复结构，调整各弹簧的刚度后，希望同一组参数在不同外力下表现出不同的目标形变。这与设计柔性夹爪有相似问题。夹爪要在给定载荷下改变形状，同时保持另一种工况下的性能。

作者在摘要中明确说新发现仍需实体验证。这是结构级仿真的真实先例，不能当作已经验证整台机器人的证据。项目入围 ISEF，在 [2025 学科奖](https://www.societyforscience.org/press-release/regeneron-isef-2025-full-awards/) 和 [专项奖](https://www.societyforscience.org/press-release/regeneron-isef-2025-special-awards-winners/) 名单中未查到该项目。

## 怎样读作者的图？ { #figures }

1. 先打开 [作者展示的前后对照图](https://alexreimer.de/en/projects/mnns/summary/)，在同一目标下比较未优化和优化后的结构。
2. 再跨目标比较，检查同一配置能否在两种受力方式下同时接近目标。
3. 打开仓库说明，核对误差定义。作者用均方误差评价形变与共振表现，也比较了不同优化方法。
4. 留意摘要中的负面结果。有一种优化算法的表现显著低于文献预期。这个差距给出了需要进一步检查的软件或模型问题。

## 可以迁移到机器人项目的检查 { #application }

在柔性机构设计中，保存基准结构和优化结构的参数表。两者采用相同的边界条件和输入力，在一致的坐标尺度上叠加目标与变形轮廓。验证时增加未参与优化的载荷，观察误差是否放大。没有实测时，将结论限定为模型预测的响应。

[案例记录](index.md#p-26107) · [验证模型假设](../guide/model.md#validation)
