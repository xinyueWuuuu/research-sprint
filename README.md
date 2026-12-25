#  Research Sprint

一个用于数学推导和科研选题的 Codex Skill。给出研究领域、论文或提案，它会从实际使用的公式中挑出小命题，优先寻找能精确省去的计算。如果只能近似，就推导误差、适用区间与失效反例。

## 直接使用

```text
$research-sprint 我做数据 Agent 的语义层维护。请从常用聚合公式里筛几个小命题，选一个推到底。
$research-sprint 我研究三维高斯时序重建。协方差插值什么时候可以简化成三个标量的插值？什么信息会丢失？
$research-sprint 读这篇论文，从最贵的求和式出发，找出哪些项可以合并，并比较现有实现。
```

默认交付一个主命题的完整数学论证，区分原方法、经典工具、自己推得的结论和未证猜想。不会自动复核实验、跑模型或编排评测。支持主动按数学结构跨学科检索，离线时标明出处缺口。

## 一个具体问题

数据 Agent 想知道每人等权均值 $A$ 是否超过阈值。若已经缓存按观测等权的均值 $B$，可以直接使用吗？

设每人有效样本数为 $n_i$，个人均值为 $x_i$，协方差以人数为分母。由加权和展开可得

$$
B-A=\frac{\operatorname{Cov}(n,x)}{\bar n}.
$$

零协方差时恰好相等，但直接计算协方差又需要个人均值。再问一步，只知道人数、每人的样本量、总均值和数值范围，能否直接判定阈值？[完整推导](references/aggregation.md)从全变差界推到分数背包，给出可实现的上下界和无法判定的情形。

## 数学参考

- [从领域筛选命题](references/discovery.md) · [主动跨学科检索](references/search.md)
- [十类公式化简](references/reductions.md) · [概念与几何](references/concepts.md)
- [传统数学公式一](references/formulas.md) · [传统数学公式二](references/fields.md)
- [三维高斯与黎曼几何](references/geometry.md) · [扩散引导](references/control.md) · [估计融合](references/fusion.md) · [检索截断](references/retrieval.md)

## 安装

解压后将包含 [SKILL.md](SKILL.md) 的文件夹命名为 `research-sprint`，保留 `agents/` 和 `references/`。放入 `~/.codex/skills/`，Windows 默认目录为 `%USERPROFILE%\.codex\skills\`。如设置了 `CODEX_HOME`，使用其下的 `skills` 目录。新对话中输入 `$research-sprint`。
