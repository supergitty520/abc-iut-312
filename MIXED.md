# 同一有理素数上混合好坏约化时，两个计算可以直接区分

## 一　问题和可核查的假设

本篇结果对 [LANA 的 literal 具体模型](https://github.com/lana-agents/iut/blob/f1d9708eefeb26de1c79638a944c658bce1b605a/Iut/Concrete/Literal.lean) 逐个输入成立，尚未用 Lean 检查本篇证明。应用到望月时，明确列出所用的原文理解。固定 $`\ell\ge5`$ 素数，$`m=(\ell-1)/2`$，$`k=F_{\rm mod}`$。写 $`w_u=[k_u:\mathbb Q_p]/[k:\mathbb Q]`$，以此为 $`u\mid p`$ 的概率分布。$`X(u)=\max(0,-\nu_p(J))/(2\ell)`$ 限于选中坏位，其余取 0。$`\nu_p(p)=1`$。令 $`Q_p=\mathbb E_p X\log p,\ a=\sum Q_p>0`$。推论的下界是 $`-a`$。

需要的两个包含条件是

1. 固定 $`p,j`$、有序元组 $`(u_0,\ldots,u_j)`$ 和其中一个域分量。对每个位置 $`i`$，**同一个**全纯包络在该分量的投影中含一个赋值不大于 $`j^2 X(u_i)`$ 的元素。对于好位置，只要有单位就够。不同位置可以用不同像。特别地不要求把不同整体像逐元组拼接成一个新的整体像。
2. 在无穷位的每个分量包络半径至少 1。

第一条的常见实现是让所有位置的像先取并，各以原始理想的生成元和其他位置的 1 形成纯张量。无穷处只需每个分量有模为 1 的投影。单点 Haar 测度为零无妨，取包之后须含它生成的整环倍数或相应圆盘。具体模型中恒等自同构、$`1\in(2p)^{-1}\log(1+\mathfrak m)`$ 以及各位置均可选即够用。后一包含可直接用 $`\exp(2p)`$。参看 [ThetaRegion.lean](https://github.com/lana-agents/iut/blob/f1d9708eefeb26de1c79638a944c658bce1b605a/Iut/Concrete/ThetaRegion.lean)、[SectionAverage.lean](https://github.com/lana-agents/iut/blob/f1d9708eefeb26de1c79638a944c658bce1b605a/Iut/Concrete/SectionAverage.lean)、[VcI.lean](https://github.com/lana-agents/iut/blob/f1d9708eefeb26de1c79638a944c658bce1b605a/Iut/WallEquiv/VcI.lean)。

## 二　按最小值给出的全局判据

[IV 第 27–28 页](https://www.kurims.kyoto-u.ac.jp/~motizuki/Inter-universal%20Teichmuller%20Theory%20IV.pdf#page=27) 允许重复取位并作乘积加权。由第一条，在一个固定元组上的分量对数体积至少为
```math
 -j^2\min_{0\le i\le j}X(u_i)\log p .
```
设 $`\beta_p=\Pr_p(X>0)`$，即选中坏位总权。因
```math
 \min_i X(u_i)\le X(u_j)\prod_{i<j}\mathbf 1_{X(u_i)>0},
```
取独立乘积平均得 $`\mathbb E\min_i X(u_i)\le\beta_p^j\mathbb EX`$。定义
```math
 A_m(b)=\frac1m\sum_{j=1}^m j^2 b^j.
```
于是整个对数体积满足
```math
 B\ge-\sum_p A_m(\beta_p) Q_p .\tag{1}
```
若所有 $`\beta_p\le1/2`$，则 $`A_m(\beta_p)\le141/160`$。事实上 $`m=2,3,5`$ 分别给 $`3/4,7/8,141/160`$，$`m=4`$ 对应合数 9，$`j\ge6`$ 的 $`j^2/2^j`$ 递减且小于 $`141/160`$。得
```math
 \boxed{B-(-a)\ge(19/160)a>0.}\tag{2}
```
同一证法的临界值可放宽到 $`A_5(b_*)=1`$ 的正根，$`0.5204100118<b_*<0.5204100119`$，此时得非严格不等式。可对 $`m=2,3`$ 直接代入上端点，对 $`j\ge6`$ 用单调性。阈值是这一个估计的极限，不保证是原问题最佳值。

更精确地，各 $`p`$ 按不同正值分层，设 $`0=x_0<x_1<\cdots<x_h`$，$`b_r=\Pr(X\ge x_r)`$。取并使负项的绝对值上界变成
```math
 \sum_p\log p\sum_{r=1}^h(x_r-x_{r-1})b_r A_m(b_r).
```
所以当低层有两个坏位、只有一个高阶极点时，高层仍可取得收益。若有 HEIGHT.md 的整壳条件及各位置置换，在 (1) 右侧可再加全部未缩放壳贡献。对每个 $`p`$ 只有一个位的情形一般没有任何最小值收益，尤其不能据此解决 $`k=\mathbb Q`$ 的一般情形。

## 三　一个可以任意提高极点阶的数论实例

混合构造已有先例，见 Urahigashi [实例目录](https://doi.org/10.5281/zenodo.24039374)、[关于 IV 的局部比较](https://doi.org/10.5281/zenodo.24039373) 和[第二报告](https://github.com/turahigashi/iut-explicit-initial-theta/blob/main/second-report/paper/note5.tex#L438-L526)。下列二次域实例使用另一种参数，安排仅有一处极点并在对称化平均后仍可区分两种读法。这里用 $`M`$ 记极点阶，以免混同 $`m`$。

```math
 k=\mathbb Q(\sqrt2),\quad \pi=10011+\sqrt2,\quad
 p=N\pi=100220119,\quad \ell=7,\quad M=120+56123266080n,\quad n\in\mathbb Z_{\ge0}.
```
```math
 t=4\pi^{M/2},\quad D=1-4t,\quad\lambda=(1+\sqrt D)/2,\quad
 E:y^2=x(x-1)(x-\lambda).
```
```math
 L=k(\lambda),\qquad F=L(\sqrt{-1},E[15]),\qquad K=F(E[7]).
```
[Mochizuki I 定义 3.1](https://www.kurims.kyoto-u.ac.jp/~motizuki/Inter-universal%20Teichmuller%20Theory%20I.pdf#page=61) 和 [IV 命题 1.8、定理 1.10](https://www.kurims.kyoto-u.ac.jp/~motizuki/Inter-universal%20Teichmuller%20Theory%20IV.pdf#page=18) 的数论条件可如下检查。

- $`p`$ 是素数，$`\pi`$ 和共轭 $`\pi'`$ 给两个不同的一次素点。
```math
 J=256(1-t)^3/t^2=16(1-4\pi^{M/2})^3/\pi^M.
```
唯一极点在 $`(\pi)`$，阶 $`M`$。在 $`(\pi')`$ 处 $`t\equiv72361936`$，$`D\equiv11212614`$，$`J`$ 为单位。故 $`J`$ 非有理且 $`F_{\rm mod}=k`$。步长为 $`\operatorname{lcm}(32,2(p-1),15,7)`$，同时固定以上剩余、下述 17 处剩余和 $`15\mid M,\ 7\nmid M`$。
- $`J\ne0,1728`$，其对应三个二分点根的六个交比不同。固定交比等价于固定三个根，故 $`F_{\rm tpd}=L`$。共轭 $`\lambda\leftrightarrow1-\lambda`$ 下的曲线由 $`(x,y)\mapsto(1-x,\sqrt{-1}\,y)`$ 同构，因此 $`F/k`$ 为 Galois，次数整除 $`4\cdot48\cdot480`$，与 7 互素。满 2 阶、3 阶和 5 阶扭点均有理，按 IV 命题 1.8 可知处处半稳定。故除 $`(\pi)`$ 上方外皆好约化。
- 在 $`(\pi)`$，$`D`$ 局部为平方，$`E`$ 为乘法约化，Tate 参数的阶为 $`M`$。至多作无分歧二次扩张即分裂。$`15\mid M`$，且 $`p\nmid 15`$，开 15 次根只需无分歧扩张。故 $`F`$ 在此不分歧。因 $`7\nmid M`$，开 7 次根引入分歧指数 7，故 $`K`$ 在此 $`e=7`$，在 $`(\pi')`$ 由好约化 $`e=1`$。
- 在 $`L`$ 的 17 上取 $`\sqrt2\equiv6,\sqrt D\equiv6`$ 的一次素点，得 $`t=4,\lambda=12`$。有限域的曲线有 12 点，迹 6，Frobenius 判别式 $`-32\equiv3\bmod7`$ 为非平方，模 7 表示不可约。坏处惯性给出非平凡幺幂矩阵，及其一个具有不同不动直线的共轭。以两条直线为坐标，用两矩阵的幂得到全部上下三角初等矩阵，从而生成 $`\mathrm{SL}_2(\mathbb F_7)`$。记模 7 表示为 $`\rho`$。两矩阵在 $`\rho(G_L)/\rho(G_F)`$ 的像均为平凡，因为该商群为 $`G_L/G_F`$ 的商，阶与 7 互素。故限制到 $`G_F`$ 后仍含该群。参看 [GenEll 引理 3.1–3.2](https://www.kurims.kyoto-u.ac.jp/~motizuki/Arithmetic%20Elliptic%20Curves%20in%20General%20Position.pdf#page=14)。
- 半椭圆轨形曲线的四个例外 $`J`$ 均属有理数，见 [Explicit Estimates 命题 2.1](https://www.kurims.kyoto-u.ac.jp/~motizuki/Explicit%20estimates%20in%20IUTeich.pdf#page=21) 和 [CanLift 命题 2.3、2.7](https://www.kurims.kyoto-u.ac.jp/~motizuki/Canonical%20Liftings.pdf#page=10)。这里用非有理 $`J`$ 排除例外。固定唯一坏处在 $`K`$ 上的一个提升，将 Tate 核线 $`\mu_7\subset E[7]`$ 作为定义在 $`K`$ 上的子群。用 $`[7]`$ 经 $`E/\mu_7`$ 诱导的覆盖，去掉原点的逆像后商以 $`\pm1`$。取 Tate 商群中 $`q^{1/7}`$ 所给的 $`\pm1`$ 尖点，其余各处选择任一提升。参看 [EtTh 定义 2.1、2.5](https://www.kurims.kyoto-u.ac.jp/~motizuki/The%20Etale%20Theta%20Function%20and%20its%20Frobenioid-theoretic%20Manifestations.pdf#page=33) 与 [IV (P5)–(P7)](https://www.kurims.kyoto-u.ac.jp/~motizuki/Inter-universal%20Teichmuller%20Theory%20IV.pdf#page=46)。

脚本 mixed_check.py 对素数、步长、各剩余值、点数和下述分数作确切计算。它不自动验证几何定理或 IUT 的语义条件。

## 四　定量区分两种位置解释

两位各权 $`1/2`$。令 $`x=M/14`$，则 $`a=(x/2)\log p`$。有一个好位时选那个位置即可。只有全部 $`j+1`$ 个位置都坏时才必须支付 $`j^2x`$。由 (1)，本例满足 $`B\ge-(7/8)a>-a`$。特别是本例在这个解释下**支持**推论 3.12 的结论。

另一方面，$`p>e^*_{\rm mod}\ell=7741440`$。在 [IV 定理 1.10 证明第 (v) 步，第 27–28 页](https://www.kurims.kyoto-u.ac.jp/~motizuki/Inter-universal%20Teichmuller%20Theory%20IV.pdf#page=27)，先固定末位置并取驯分歧局部上界，再作位置对称化。坏处的归一化不同理想指数为 $`6/7`$，好处为 0。按元组加权后该上界除以 $`\log p`$ 为 $`1+(j+1)3/7-j^2x/2`$。而 literal 解释的一项下界为 $`-j^2 x/2^{j+1}`$。在 $`M=120`$ 时

| $`j`$ | 固定位置公式作平均的上界 | 所有位置先并的下界 | 下界减上界 |
|---|---:|---:|---:|
| 1 | $`-17/7`$ | $`-15/7`$ | $`2/7`$ |
| 2 | $`-104/7`$ | $`-30/7`$ | $`74/7`$ |
| 3 | $`-251/7`$ | $`-135/28`$ | $`869/28`$ |

差随 $`M`$ 线性增加。故不能把这种固定位置上界直接用于满足第一节包含条件的公共包，连按元组求平均也无法挽回。这一冲突在 IV 的一个估计上，不能转述为 III 推论 3.12 的反例，也没有否证 IV 最后陈述。

## 五　原文解释的核对位置

[IUT I 第 34、119–120、169–170 页](https://www.kurims.kyoto-u.ac.jp/~motizuki/Inter-universal%20Teichmuller%20Theory%20I.pdf#page=119) 和 [III 第 10–12 页](https://www.kurims.kyoto-u.ac.jp/~motizuki/Inter-universal%20Teichmuller%20Theory%20III.pdf#page=10) 支持一次整体的位置置换。[III 第 93、104–106、112、124–125 页](https://www.kurims.kyoto-u.ac.jp/~motizuki/Inter-universal%20Teichmuller%20Theory%20III.pdf#page=104) 涉及在其余因子张量 1、直接 Kummer 像与全纯理想。直接 Kummer 途径与经过对数的途径要区分，不能借助 $`\log(1)`$ 获取非零元素。[III 第 127–135、174–175 页](https://www.kurims.kyoto-u.ac.jp/~motizuki/Inter-universal%20Teichmuller%20Theory%20III.pdf#page=127) 描述在同一张量包中对所有可能区域取一个共同包络。[作者对 Stp1 至 Stp4 的说明](https://www.kurims.kyoto-u.ac.jp/~motizuki/Essential%20Logical%20Structure%20of%20Inter-universal%20Teichmuller%20Theory.pdf#page=148) 从原始 Θ-pilot 作为候选开始，增加可能性后取共同包。

这里要复核的是，原始理想的上述投影是否被计入有效整体输出，且指定位置是否作为共同张量空间中的不同位置保留。若先随整体置换一起回标指定位置，再分别计算包，则 (1) 中最小值的证明不适用。山下的[引理 1.9，第 18–19 页](https://www.kurims.kyoto-u.ac.jp/~gokun/DOCUMENTS/abc_ver6.pdf#page=18) 可与固定末位置作对照。上述文献给出了重要证据，本篇仍把第一节两条作为明示条件。
