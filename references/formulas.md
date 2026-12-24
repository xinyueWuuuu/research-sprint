# 按数学结构选公式

以下原式来自链接所列的传统教材或讲义。目标算法中的对应方式是选题示范，需要按具体问题验证。先比较公式在同一个输入上会作出什么不同决策。

## 控制论 · 同一终点有多条输入轨迹

[Stanford EE263，Reachability，第 9 页](https://ee263.stanford.edu/lectures/contr.pdf#page=9)

令终点净变化为 $d=Ru$，$R$ 为满行秩可达矩阵。最小化 $\|u\|_2^2$ 的精确解是

$$u^*=R^\top(RR^\top)^{-1}d.$$

将每列换成一步干预对最终特征的灵敏度。列的大小可能与当步更新大小相反。让两个时刻的即时更新等大、后续放大率不同，检查该方法与按即时范数分配的区别。秩不足时先检查可达性。实现时解线性系统，避免显式求逆。详见 [控制论案例](control.md)。

## 信号处理 · 同一观测中信号与噪声混合

[MIT 6.011，Wiener Filtering，例 11.1](https://ocw.mit.edu/courses/6-011-introduction-to-communication-control-and-signal-processing-spring-2010/MIT6_011S10_chap11.pdf#page=5)

对加性、不相关、宽平稳的信号和噪声，离线非因果维纳滤波器在总谱为正处满足

$$H(\omega)=\frac{S_s(\omega)}{S_s(\omega)+S_n(\omega)},\qquad \widehat{S}(\omega)=H(\omega)Y(\omega).$$

若多次独立预测共享同一真实残差，组内波动可估计噪声谱。由此把固定残差缩放改为按频段收缩。对照相同总噪声但高低频位置互换的两组输入。若所有频段信噪比相同，就退化成标量缩放。只有一张观测时，两种谱通常不能单独识别。不能直接用非因果滤波器预测未来。

## 经典力学 · 动量导致过冲或振荡

[MIT 8.223，阻尼振子，第 3 页](https://ocw.mit.edu/courses/8-223-classical-mechanics-ii-january-iap-2017/mit8_223_iap17_pset3_sol.pdf#page=3)

$$m\ddot x+c\dot x+kx=0,\qquad c_{\rm crit}=2\sqrt{mk}.$$

将局部二次目标的一个特征方向看成弹簧，曲率 $\lambda$ 对应刚度。对带动量的离散更新，设步长 $\eta>0$、动量 $\beta\ge 0$，误差满足

$$e_{t+1}=(1+\beta-\eta\lambda)e_t-\beta e_{t-1}.$$

令特征多项式判别式为零，在 $0<\eta\lambda\le 1$ 取非负重根，得到 $\beta=(1-\sqrt{\eta\lambda})^2$。这里的重复根条件由离散递推推导。若多个方向曲率不同，单一动量一般无法同时匹配。改变谱宽并记录过冲和收敛速度，检查是否值得分方向处理。

## 通信理论 · 资源固定且边际收益递减

[Boyd 与 Vandenberghe，Convex Optimization，例 5.2](https://web.stanford.edu/~boyd/cvxbook/bv_cvxbook.pdf#page=259)

若信道底噪参数 $\alpha_i>0$，分配总功率 $B$ 使 $\sum_i\log(\alpha_i+x_i)$ 最大，则

$$x_i=(\nu-\alpha_i)_+,\qquad \sum_i x_i=B.$$

把功率换成每个查询的追加检索预算。先从小规模预算扫描拟合各查询组的收益曲线。若为 $w_i\log(\alpha_i+x_i)$，边际收益相等给出 $x_i=(w_i/\lambda-\alpha_i)_+$。离散预算可按下一单位的真实边际增益逐次分配，需收益可分且离散凹。与等分及按难度分配比较。若收益存在突跃或互相依赖，重新考虑目标模型。

## 电路理论 · 邻接关系能否传递局部信息

[Stanford EE263，Node potentials and Dirichlet energy](https://ee263.stanford.edu/lectures/laplacian.pdf#page=15)

固定部分节点的电势。对无向图的正电导边，内部节点零净注入时满足

$$\sum_j c_{ij}(v_i-v_j)=0,\qquad v_i=\frac{\sum_j c_{ij}v_j}{\sum_j c_{ij}}.$$

把电势映射为待恢复的局部置信度，电导映射为非负对称相似度。令 $L$ 为图拉普拉斯矩阵，$U$ 为未知点、$K$ 为锚点，联立得 $L_{UU}v_U=-L_{UK}v_K$。每个待估连通分量需要锚点。与一次邻域平均对照，增大跨类别错误连边，检测何时传播反而扩大偏差。

## 数值分析 · 缓慢迭代是否只剩一个收缩模态

[NIST DLMF，式 3.9.7](https://dlmf.nist.gov/3.9#E7)

$$\widehat x_n=x_n-\frac{(x_{n+1}-x_n)^2}{x_{n+2}-2x_{n+1}+x_n}.$$

若 $x_n=x_*+a\rho^n$，$0<|\rho|<1$ 且分母非零，代入后误差恰好抵消。可用最近三个标量迭代值外推固定点。先用单模态与双模态序列比较，分母接近噪声量级时回退。对向量，先证明选定投影跟踪同一模态，逐坐标外推会依赖基底。

## 如何在两条路线间做选择

以“每步都乘同一个系数”为例。若失败来自测量噪声，维纳公式预测固定灵敏度、提高噪声就应减小该频段的增益。若失败来自后续动力学放大率不同，最小能量控制预测固定噪声、改变终端灵敏度会重新分配输入。先分别改变这两个因素，再决定是否需要联合建模。不要一开始把两条公式相乘。
