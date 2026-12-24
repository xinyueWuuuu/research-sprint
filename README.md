# Research Sprint

**一个从数学概念出发寻找科研切入点的 Codex Skill。** 给它一篇论文、一段代码或一组反常结果，它会找出原方法依赖的假设，跨学科寻找合适的数学工具，推导改法，并设计一个能推翻该想法的小实验。

[快速开始](#快速开始) · [三维高斯案例](#三维高斯案例) · [数学概念库](references/concepts.md) · [跨学科检索方法](references/search.md) · [运行实验](#运行实验)

## 快速开始

1. 在 GitHub 点击 **Code → Download ZIP**，解压后将包含 `SKILL.md` 的目录改名为 `research-sprint`。
2. 将整个目录放进 Codex 的技能目录。默认位置为 `~/.codex/skills/research-sprint/`，Windows 用户可在资源管理器中打开 `%USERPROFILE%\.codex\skills`。若设置了 `CODEX_HOME`，请使用该目录下的 `skills`。
3. 确认 `research-sprint/SKILL.md` 能直接找到，保留同级的 `agents/`、`references/` 和 `scripts/`。在 Codex 新对话中输入 `$research-sprint`。若技能列表尚未更新，重启 Codex。

第一次使用可以直接复制这段话，无需准备数据或模型。

```text
$research-sprint 两帧三维高斯的形状相同，方向不同。
逐元素平均协方差会让中间帧变胖。请从两种数学视角解释这个现象，
推导一个修正方法，再构造一个能让它失败的例子。只用 CPU 验证。
```

## 三维高斯案例

点坐标只能告诉我们中心在哪里。[三维高斯](https://repo-sam.inria.fr/fungraph/3d-gaussian-splatting/)还用协方差表示局部范围与方向。现在考虑一个新的时序问题，给定同一个高斯在两帧中的协方差，怎样生成中间帧？

取 $A=\operatorname{diag}(9,1,1)$ 和 $B=\operatorname{diag}(1,9,1)$。直接平均得到 $\operatorname{diag}(5,5,1)$，固定马氏半径的椭球体积膨胀了约 67%。如果希望两端体积相同时，中途也保持体积，可以试试[正定矩阵流形上的仿射不变测地线](https://arxiv.org/pdf/2109.05768#page=13)。

$$
P_t=A^{1/2}(A^{-1/2}BA^{-1/2})^tA^{1/2}
$$

**保住体积，是否就恢复了运动？** 让椭球绕 z 轴匀速正转 90°，用已知的 45° 中间帧作真值。仓库中的 [Python 实验](scripts/geometry_check.py) 给出以下结果。

| 中间帧构造方式 | 相对初始体积 | 与真值的矩阵误差¹ |
| --- | ---: | ---: |
| 逐元素平均 | 1.667 | 5.657 |
| 仿射不变测地线 | 1.000 | 6.325 |
| 使用已知旋转方向的刚体运动 | 1.000 | 0.000 |

¹ 误差为协方差之差的 Frobenius 范数。最后一行使用了额外的运动信息，仅作为参考。

测地线保住了体积，却把细长椭球变得更圆，误差反而增大。只看两个端点，也无法区分正转和反转 90°。接下来值得研究的是**增加哪一种廉价观测，能区分刚体旋转与真实形变？**

[阅读完整推导、反例和下一步实验](references/geometry.md)。这是合成案例，尚未验证真实重建效果或研究新颖性。

## 换一个学科看问题

开放选题时，Skill 会先去掉模型名，把问题改写为对象、约束和需要保留的性质。在允许联网且有检索工具时，它会到内置目录之外查找原始论文或教材，再回到目标领域检查已有方法。离线时会标明哪些结论仍待核实。

| 研究中的困惑 | 可以借用的数学视角 | 最便宜的检验 |
| --- | --- | --- |
| 潜空间局部面积没变，近邻却被拉长 | [地图制图学的变形椭圆](references/search.md) | 比较面积相同、轴比不同的线性映射 |
| 扩散采样每一步都应该用相同的引导强度吗 | [控制论的最小能量输入](references/control.md) | 改变各阶段的终点灵敏度，再故意估错方向 |
| 重复检索结果挤掉了有用信息 | [截断与可恢复性](references/retrieval.md) | 构造截断后完全相同、正确答案不同的两组候选 |
| 两路预测简单平均何时会吃亏 | [统计估计与逆方差加权](references/fusion.md) | 固定噪声水平，交换两路估计权重 |

还可以按问题查阅 [15 个数学概念](references/concepts.md)、[控制与信号等经典公式](references/formulas.md)、[其他学科的公式与条件](references/fields.md) 和 [如何淘汰套路选题](references/discovery.md)。

## 用自己的材料提问

**读论文找选题**

```text
$research-sprint 读我上传的论文，定位一个值得怀疑的数学假设。
请到其他学科找两个不同的解释，给出原始出处和变量对应关系。
用最强的简单基线挑战你的首选方案，说明哪种结果会让你放弃它。
```

**在现有代码上做小实验**

```text
$research-sprint 检查仓库中的迭代更新，找出导致振荡的条件。
先用已有日志和 CPU 验证，不训练模型。把推导落实到具体函数，
分别报告正常条件和失效条件下的结果、运行成本与复现命令。
```

如果材料涉及未公开的研究，可明确要求离线分析，或仅允许用抽象数学术语检索。

## 运行实验

从仓库根目录执行。三个小实验只用 Python 标准库，无需训练或下载模型。

```bash
python scripts/control_check.py
python scripts/fusion_check.py
python scripts/retrieval_check.py
```

三维几何实验需要 NumPy。建议在独立的 Python 环境中运行。

```bash
python -m pip install numpy
python scripts/geometry_check.py
```

已有实验结果时，按[配对实验示例](references/paired-example.md)准备含 `condition,unit,baseline,variant` 四列的 CSV 文件。每个条件下，同一独立样本只占一行。

```bash
python scripts/paired_summary.py pairs.csv --better lower
```

误差类指标使用 `lower`，准确率类指标使用 `higher`。输出中的 `gain_mean` 为正表示改进。脚本提供描述统计，不能单独判定显著性。

## 如何判断一个提案值得继续

优先看三件事。经典公式的前提在目标问题里是否成立？新方法能否与简单调参或已有方法区分？一次小实验能否改变下一步决策？

完整的研究流程见 [SKILL.md](SKILL.md)。
