# 传统学科公式库二 · 在其他学科寻找同构问题

下列迁移只解释怎样形成一个可测的改动，原文献不背书目标应用。先检查给定数据是否能识别公式所需的量。

## 资源、协作与决策

**库存管理 · 报童模型。** [MIT 15.760，库存决策](https://ocw.mit.edu/courses/15-760b-introduction-to-operations-management-spring-2004/a6608e17a8ec8957ab797240629d9d6a_lec6_invntry.pdf#page=20)。一次决策，需求 $D$ 未知，短缺和剩余的单位损失为 $c_u,c_o>0$。最小化 $E[c_u(D-q)_++c_o(q-D)_+]$ 得 $q^*=F_D^{-1}(c_u/(c_u+c_o))$，取广义分位数。把平均预留长度换成分位数预算。只改变两类代价比，预测预算应单调变动。若历史记录被硬截断，先处理需求的删失。

**排队论 · Little 定律。** [Little 原文](https://fisherp.scripts.mit.edu/wordpress/wp-content/uploads/2015/11/ContentServer.pdf)。稳定系统长期平均在系统数量 $L=\lambda W$，其中 $\lambda$ 是有效到达率，$W$ 是平均逗留时间。用在途请求数和完成率校核推理系统的均值延迟。对齐系统边界、丢弃规则和采样窗口。不能从均值等式推出尾延迟或因果机制。

**合作博弈 · Shapley 值。** [Hajek，合作博弈](https://hajek.ece.illinois.edu/Papers/GameTheoryDec2017.pdf#page=113)。在均匀随机排列中，令 $P_i$ 为成员 $i$ 之前的集合，$\phi_i=E[v(P_i\cup\{i\})-v(P_i)]$。将一次删模块消融改为不同上下文的平均边际贡献。检查两个可替代模块是否被单次消融同时低估。先定义合法的缺失模块行为，再讨论排列平均能否按对称性合并。

**组合优化 · 次模覆盖。** [Vondrák，贪心近似](https://theory.stanford.edu/~jvondrak/data/submod-tutorial-1.pdf#page=42)。若集合函数归一化、非负、单调且边际收益递减，在基数上限 $k$ 下每步取最大边际增益，最终 $f(S)\ge(1-1/e)f(S^*)$。用可见面元并集选择重建视角。若必须双视角共同出现才产出深度，收益可能互补，先用两个视角检查次模性再引用保证。

## 观测、估计与诊断

**抽样调查 · Horvitz–Thompson 估计。** [Penn State，非等概率抽样](https://online.stat.psu.edu/stat506/Lesson03)。有限总体中每项入样概率 $\pi_i>0$ 已知，$\hat T=\sum_{i\in S}y_i/\pi_i$ 无偏估计总量。优先评估难例时，用入样概率校正总体错误数。把一次抽取的概率与最终入样概率区分开。确定性截断使部分概率为零，无法由此恢复总体。

**地质统计 · 普通克里金。** [Cornell，Kriging Theory](https://css.cornell.edu/faculty/dgr2/soils/_static/files/ov/KrigingTheory_Handout.pdf#page=46)。未知常数均值，协方差矩阵 $C$、目标与样本间协方差 $c$ 已知。以 $Cw+\lambda\mathbf1=c,\ \mathbf1^\top w=1$ 求最小方差线性无偏插值。用来估计缺测局部特征。与反距离加权比较，固定距离而改变采样聚集度。错误的平稳性假设会跨边界抹平信号。

**心理物理学 · 信号检测。** [Claremont，敏感度定义](https://wise.cgu.edu/wise-tutorials/tutorial-signal-detection-theory/signal-detection-d-defined-2/)。在等方差高斯模型下，$d'=\Phi^{-1}(H)-\Phi^{-1}(F)$，其中 $H,F$ 是命中率、虚警率。用于区分拒答阈值移动与区分能力改变。扫阈值检验估计是否稳定，极端比例须报告有限样本处理法。模型不成立时结合完整 ROC。

**工业质量控制 · 累积和。** [NIST，CUSUM](https://itl.nist.gov/div898/handbook/pmc/section3/pmc323.htm)。单侧偏移用 $S_t=\max(0,S_{t-1}+x_t-\mu_0-k)$，超过 $h$ 报警。将单步阈值改为连续小偏差累积。匹配误报率后比较一次尖峰与持续漂移的检测延迟。自相关强时用正常轨迹重新校准阈值。

## 物理模型与几何

**统计力学 · 正则系综。** [Styer，Statistical Mechanics 第四章](https://www2.oberlin.edu/physics/dstyer/StatMech/book.pdf#page=117)。有限状态概率 $p_i=e^{-\beta E_i}/Z$。若同一能级有 $g_i$ 个不同微观态，能级总权重正比于 $g_i e^{-\beta E_i}$。研究候选数量如何改变总质量。若仅令 $E_i=-s_i$，这就是温度 softmax。先区分真实多样性与重复副本，参见[截断反例](retrieval.md)。

**几何光学 · 费马原理。** [Princeton，Fermat’s Principle](https://www.princeton.edu/~rvdb/307/lectures/lec1.pdf#page=5)。两均匀介质间路径时间为 $T=\ell_1/v_1+\ell_2/v_2$，平面界面内点驻值给出 $\sin\theta_1/v_1=\sin\theta_2/v_2$，角度从法线量起。将跨区域路径按局部代价加权，比较代价突变前后的最优穿越点。若代价还依赖方向或历史，标量速度模型不足。

**地图制图学 · Tissot 变形椭圆。** [Snyder，第 4 节](https://pubs.usgs.gov/pp/1395/report.pdf#page=32)。在两侧度量对应的正交基中求局部微分的主伸长率 $a\ge b>0$。面积比 $ab$ 与轴比 $a/b$ 分别反映面积和方向失真。用于检查潜空间的形变正则。具体检索和反例见[主动搜索示范](search.md)。
