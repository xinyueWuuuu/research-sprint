# 用配对实验判断异常值是否值得处理

## 先找反例

假设要用 9 次独立测量估计固定位置 0，正常测量带有标准正态噪声。均值对每次测量给相同权重。若某次读数发生任意大的偏移 M，均值也会偏移 M/9。极端例子是 8 个零和一个 90，均值为 10，中位数为 0。

候选改法是将最小化平方误差之和改为最小化绝对误差之和。对 9 个排好序的数，目标函数在第 5 个数左侧递减，右侧递增，故取样本中位数。样本均值本身并不要求正态分布，这里检验的是单次大偏移的影响。中位数属于已有方法，此例只演示验证流程。

## 做出可证伪的预测

主指标为估计值与真实位置的绝对误差，越低越好。预测给一个读数加 20 后，中位数的平均误差更小。若此时平均误差没有降低，则该预测未获支持。另测无偏移时的代价，避免用两种条件混合后的均值做决定。

将下段保存到实验工作区的 demo.py，使用 Python 3.8 或更高版本运行，无需第三方库。

```python
import csv
import random
from statistics import fmean, median

with open("pairs.csv", "w", encoding="utf-8", newline="") as out:
    writer = csv.writer(out)
    writer.writerow(["condition", "unit", "baseline", "variant"])
    for seed in range(200):
        rng = random.Random(seed)
        x = [rng.gauss(0, 1) for _ in range(9)]
        for condition, shift in [("clean", 0), ("offset", 20)]:
            y = x.copy()
            y[0] += shift
            writer.writerow([condition, seed, abs(fmean(y)), abs(median(y))])
```

从实验目录执行以下命令，将 SKILL_DIR 换成该 Skill 的实际目录。

```sh
python demo.py
python "SKILL_DIR/scripts/paired_summary.py" pairs.csv --better lower
```

## 这次实验的判断

200 组随机输入的实测平均绝对误差如下。改善量等于均值法的误差减去中位数法的误差。

| 条件 | 均值法 | 中位数法 | 平均改善量 |
| --- | ---: | ---: | ---: |
| 正常 | 0.264 | 0.314 | −0.050 |
| 单次偏移 20 | 2.225 | 0.366 | +1.859 |

偏移组支持预测，正常组有代价。按本次点估计，若真实数据只含这两类情况，约 2.6% 的测量组出现这种偏移时，两种方法的平均误差相当。下一步先估计真实偏移频率和幅度，再判断是否替换均值法。这个分界值只适用于本例的设定。

## 换成自己的实验

每个 CSV 只放一个指标。每行按 condition（条件）和 unit（独立单元编号）唯一配对，baseline 和 variant 使用同一输入。指标越大越好时用 `--better higher`。若出现失败运行，单独记录条件、数量与原因，说明对比较的影响，不要把缺失值填成零。

输出中 gain 为改善量，正数始终代表改进。gain_sd 是配对改善量的样本标准差，只有一对时为空。wins、ties、losses 按原始分数严格比较。脚本做描述统计，不判断显著性。

若只在偏移条件获益，可用目标任务中出现这种偏移的频率 p 估算平均改善量，即 (1−p) × 正常组改善量 + p × 偏移组改善量。只有在两组能代表真实分布、目标是降低平均误差时才使用这项估算。
