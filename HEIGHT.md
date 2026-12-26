# 一个从截断高度不等式出发的数值判据

研究日期 2026-12-26。这份证明把逻辑依赖写成假设，便于在真实的体积定义上逐项核对。这里不把模型的体积与 IUT III 原文的量自动等同，也不把 OpenAI 的整系数 abc 定理直接当成数域上的定理。

## 1　对象和两个不同的常数

设 $`k=\mathbb Q(J)`$，其中 $`J=j(E)\ne0,1728`$，$`[k:\mathbb Q]\le D`$。设 $`\ell\ge5`$ 为素数，$`m=(\ell-1)/2`$。对每个 $`u\mid p`$ 取一个局部域 $`K_w/k_u`$，在该域上椭圆曲线半稳定，且 $`6\ell`$ 阶扭点全部有理。写 $`e_u=e(k_u/\mathbb Q_p)`$、$`E_w=e(K_w/\mathbb Q_p)`$，$`n_u=[k_u:\mathbb Q_p]/[k:\mathbb Q]`$，$`\nu_p(p)=1`$。对给定的一组乘法约化位 $`S_*`$，记

```math
h=h(J),\quad q_u=\mathbf 1_{u\in S_*}\max(0,-\nu_p(J)),\quad
Q_*=\sum_{p,u\mid p} n_u q_u\log p\le h,\qquad Q=-Q_*/(2\ell).
```

$`Q_*`$ 是非负的选定极点贡献，$`Q`$ 是要比较的负数。参看 [IUT I，定义 3.1 及例 3.2(iv)](https://www.kurims.kyoto-u.ac.jp/~motizuki/Inter-universal%20Teichmuller%20Theory%20I.pdf#page=61) 和 [IUT IV，注记 1.7.1](https://www.kurims.kyoto-u.ac.jp/~motizuki/Inter-universal%20Teichmuller%20Theory%20IV.pdf#page=17)。

## 2　可逐项核对的体积条件

记 $`B`$ 为某个待检验的有限对数体积。对 $`j=1,\ldots,m`$ 取均值。对每个有理素数 $`p`$，取 $`j+1`$ 个位 $`(u_0,\ldots,u_j)`$，按 $`\prod_i n_{u_i}`$ 加权。局部张量积为 $`\bigotimes_{\mathbb Q_p}K_{w_i}`$。只使用以下三个条件。

1. 每个因子的对数壳是 $`(2p)^{-1}\log(\mathcal O_{K_{w_i}}^\times)`$ 或包含它。固定标签的恒等变换下，包络内含下式中任意这样的纯张量
```math
y_0\otimes\cdots\otimes y_{j-1}\otimes(\theta_{j,u_j} y_j),\qquad
\nu_p(\theta_{j,u_j})=j^2q_{u_j}/(2\ell).
```
2. 包络是按各域分量取整环倍数的包，整环自身的对数体积为零。Haar 对数体积按相应的 $`\mathbb Q_p`$ 维数归一，因而包含纯张量 $`z`$ 的包至少给出 $`z\mathcal O_{\max}`$ 的体积。所有域分量中 $`z`$ 的绝对值相同，因为绝对值延拓唯一。这里明确用的是极大整环，不把普通张量整环与之等同。
3. 所有无穷位的贡献非负。若每因子可取半径 $`\pi`$ 的边界且包在每个分量都按半径计算，则可加强为每项 $`(j+1)\log\pi`$。

检查对象包括 [LANA 的构造说明](https://github.com/lana-agents/iut/blob/main/README.md)、[固定位置和位置取并两种读法](https://github.com/lana-agents/iut/blob/main/Iut/Concrete/Literal.lean)。只要上述条件成立，额外允许的位置和像都不会破坏下界。若改变包络、归一化或允许对象，须重新检查。

## 3　局部下界

令 $`a_w=\lfloor E_w/(p-1)\rfloor+1`$。取一致化元 $`\varpi_w`$，则 $`a_w/E_w>1/(p-1)`$。在这个半径内 $`p`$ 进指数与对数互逆，从而
```math
y_w=(2p)^{-1}\log(\exp(\varpi_w^{a_w}))=\varpi_w^{a_w}/(2p).
```
令 $`g_w=1+\nu_p(2)-a_w/E_w\ge0`$，$`\Gamma=\sum_{p,u\mid p} n_u g_w\log p`$。假定来自一个数域的局部域族，故只有有限多个非零项。每个包的归一化对数体积至少为
```math
\left(\sum_{i=0}^j g_{w_i}-j^2q_{u_j}/(2\ell)\right)\log p.
```
取独立乘积平均后，$`j+1`$ 个因子均给出一份 $`\Gamma`$，极点只出现在一个因子。等权平均给
```math
A=\frac1m\sum_{j=1}^m(j+1)=\frac{\ell+5}{4},\qquad
C=\frac1m\sum_{j=1}^m\frac{j^2}{2\ell}=\frac{\ell+1}{24}.
```
因此
```math
B-Q\ \ge\ A\Gamma-\left(C-\frac{1}{2\ell}\right)Q_* .
\tag{1}
```
若有无穷位的加强估计，再加上 $`A\log\pi`$。对具体输入，式 (1) 右边非负就已经足够。反之右边为负，无论多负都不构成反例。

## 4　OpenAI 的截断高度估计如何进入

本段使用 [OpenAI，Vojta's conjecture and strong Bombieri–Lang，Theorem A](https://github.com/openai/math/blob/main/preprints/Vojtas-conjecture-and-strong-Bombieri-Lang-December-11-2026/build/main.tex#L238-L252) 作为前提。对有理射影直线标记 $`0,1728,\infty`$，对数典范除子的次数为 1。取任意有理 $`\varepsilon>0`$，则
```math
d(k)+N^{(1)}(J)\ge (1-\varepsilon)h-C_{D,\varepsilon},\qquad
d(k)=\frac{\log|\operatorname{Disc}(k)|}{[k:\mathbb Q]} .
```
曲线上有限例外集可通过增大常数吸收。截断计数按 $`k`$ 的素理想各计一次。下文可去掉 $`p\le P_0=12D\ell+1`$。这些素数对截断计数及判别式的贡献有依赖 $`D,\ell`$ 的统一上界。后者可用不同理想指数 $`\le e_u-1+e_u\nu_p(e_u)`$。

对 $`p>P_0`$，扩张 $`k_u/\mathbb Q_p`$ 为驯分歧。记
```math
t_0=\nu_p(J)^+,\quad t_1=\nu_p(J-1728)^+,\quad t_\infty=(-\nu_p(J))^+,\qquad
b_u=1-\frac1{e_u}+\frac{\mathbf1_{\text{接触任一标记}}}{e_u}.
```
三项至多一项正。局部 $`d(k)+N^{(1)}(J)`$ 正好贡献 $`n_u b_u\log p`$。以下估计即关键
```math
g_w\ \ge\ b_u-t_0/3-t_1/2-t_\infty/(6\ell).
\tag{2}
```

- 若 $`E_w\le p-2`$，则 $`g_w=1-1/E_w`$。没有接触时只需 $`E_w\ge e_u`$。在 0 或 1728 处接触时为好约化。最小方程的判别式是单位，由 $`J=c_4^3/\Delta`$、$`J-1728=c_6^2/\Delta`$ 得 $`E_wt_0\ge3`$ 或 $`E_w t_1\ge2`$。在极点处，经过至多无分歧二次扩张成为分裂乘法约化。Tate 参数的离散赋值即 $`E_wt_\infty`$，满 $`6\ell`$ 阶扭点有理使其为 $`6\ell`$ 的正倍数。在 Tate 商群中可取 $`q^{1/(6\ell)}`$ 的类，Galois 共轭之比既为单位根又在 $`q^{\mathbb Z}`$ 中，只能为 1。无分歧扩张不改变离散赋值的归一化。
- 若 $`E_w\ge p-1`$，则 $`1-g_w\le 2/(p-1)\le1/(6D\ell)`$。没有接触时 $`1/e_u\ge1/D`$，有接触时正的那项至少为 $`1/D`$，故扣除项至少为 $`1/(6D\ell)`$。

对 (2) 加权求和。由乘积公式，三个正部的全局加权和分别至多为 $`h,h+\log(3456),h`$。因此
```math
\Gamma\ge\left(\frac16-\frac1{6\ell}-\varepsilon\right) h - C'_{D,\ell,\varepsilon}.
\tag{3}
```

## 5　可得到的结论与量词

把 (3) 代入 (1)，因 $`C-1/(2\ell)>0`$，用 $`Q_*\le h`$ 得
```math
B-Q\ge
\left(\frac{3\ell+7}{24\ell}-\frac{\ell+5}{4}\varepsilon\right)h
-\frac{\ell+5}{4}C'_{D,\ell,\varepsilon}.
\tag{4}
```
取 $`\varepsilon=(3\ell+7)/(12\ell(\ell+5))`$ 即有严格正斜率 $`(3\ell+7)/(48\ell)`$。在上述前提下，固定 $`D,\ell`$ 时，若仍有失败，$`J`$ 只能落在一个有界高度且有界次数的有限集合里。这里没有断言初始数据本身只有有限多组。高度阈值依赖 $`D,\ell`$，尚未给出能实际枚举的界。不能由 (4) 同时消除全部例外，也不能倒推 LANA 式 (9-1) 或补证 (xi-f) 的原推理。

## 6　修正野分歧估计并允许基域变化

令
```math
 \rho_w=-\min_{0\ne z\in (2p)^{-1}\log\mathcal O_{K_w}^{\times}}\nu_p(z),\quad
 \Gamma_{\rm full}=\sum_{p,u\mid p} n_u\rho_w\log p.
```
这里取的是单因子格的最小赋值，故 $`\rho_w\ge g_w\ge0`$，式 (1) 的 $`\Gamma`$ 可替换为 $`\Gamma_{\rm full}`$。若 $`p>3`$，则
```math
 \rho_w\ge 1-1/E_w
```
只有在 $`E_w=p-1`$ 且剩余域为 $`\mathbb F_p`$ 时才可能需要改为 $`1-2/E_w`$。

事实上，令 $`E=E_w`$。展开 $`\log(1+x)`$，$`\nu_p(x)=c/E`$。按 $`p`$ 进阶数分组，可能给出最低赋值的项只需考虑 $`x^{p^a}/p^a`$，赋值为 $`p^ac/E-a`$。前后两项的差严格递增。取 $`c=1`$，只要 $`E\ne(p-1)p^a`$ 就有唯一最低项，其赋值不超过 $`1/E`$。若 $`E=(p-1)p^a`$ 且 $`a\ge1`$，取 $`c=2`$，最低项唯一且赋值不超过 $`2/(p-1)-a<0`$。若 $`E=p-1`$，取 $`x=z\varpi`$ 时最低两项除以 $`\varpi`$ 的和在剩余域为 $`\bar z+\alpha\bar z^p`$，$`\alpha\ne0`$。剩余域多于 $`p`$ 个元素时能使之非零。最后的例外取 $`c=2`$ 即可。

现在设 $`F_0\subseteq k`$ 且 $`[k:F_0]\le b`$，这里 $`F_0`$ 与 IUT 的 $`F`$ 无关。对任意固定 $`\varepsilon,\delta>0`$，使用 [OpenAI，相对截断高度不等式的原始 Lean 陈述](https://github.com/openai/math/blob/main/lean/ComparatorChallenges/UnboundedVojta.lean) 为前提，取基本域 $`\mathbb Q`$，变化的底域 $`F_0`$，取点的域为 $`k`$。令
```math
 \tau(k/F_0)=\sum_{p,u\mid p}n_u(1-1/e'_u)\log p,\qquad
 e'_u=e(k_u/(F_0)_{u|F_0}).
```
则
```math
 (1-\varepsilon)h
 \le N^{(1)}(J)+\tau(k/F_0)+C_{b,\varepsilon,\delta}[F_0:\mathbb Q]^\delta(1+d(F_0)).
```
在射影直线上可将有限例外点吸收到常数中。这里相对项用的是 $`e'_u-1`$，与绝对不同理想指数有区别。比较 [Lean 声明的独立复核记录](https://math.mit.edu/~drew/vojta/) 时须注意，该记录核验了给定形式命题的证明，不能替代对形式命题与纸面陈述相合性的核对。

在 (2) 中以 $`b'_u=1-1/e'_u+\mathbf1_{\rm 接触}/e_u`$ 代替 $`b_u`$，则 $`b'_u\le b_u`$。除上述局部例外及 $`2,3`$ 外，可直接使用 $`\rho_w\ge1-1/E`$ 与 $`E t_0\ge3`$ 等证明。即使在例外处，损失也至多 $`1/(p-1)`$。总损失有一个独立于 $`\ell,k`$ 的界加上 $`2d(F_0)`$，理由如下。

- 若 $`F_0`$ 在所涉地方分歧，就将至多 1 的损失计入 $`2(1-1/e((F_0)_{u|F_0}/\mathbb Q_p))`$，加权求和至多 $`2d(F_0)`$。
- 其他地方有 $`e_u\le b`$。在 $`p>12b\ell+1`$ 时即使用 $`1-2/(p-1)`$ 也足够，理由与 (2) 相同。
- 在 $`3<p\le12b\ell+1`$，若剩余域为 $`\mathbb F_p`$，满 $`6\ell`$ 阶扭点与 Weil 配对给出 $`p=\ell`$ 或 $`6\ell\mid p-1`$。可出现的有理素数至多 $`2b+1`$ 个，损失每个不超过 $`\log p/(p-1)\le1`$。$`2,3`$ 两处单独以 $`\log 6`$ 吸收。

所以
```math
 B-Q\ \ge\ \left(\frac{3\ell+7}{24\ell}-\frac{\ell+5}{4}\varepsilon\right)h
 -\frac{\ell+5}{4}\,C'_{b,\varepsilon,\delta}
 [F_0:\mathbb Q]^\delta(1+d(F_0)).\tag{5}
```
固定 $`\ell`$ 时取第五节的 $`\varepsilon`$。若存在违反不等式的序列，则对任何能选的上述底域及任意固定 $`\delta>0`$，必有
```math
 h(J)=O_{b,\ell,\delta}\left([F_0:\mathbb Q]^\delta(1+d(F_0))\right).
```
例如可取 $`F_0=k,b=1`$，故固定 $`\ell`$ 时，即使次数无界，只要高度相对 $`1+d(k)`$ 的增长至少是次数的某个固定正幂且次数趋于无穷，序列最终必满足比较。$`\ell`$ 随输入变化时，所需 $`\varepsilon`$ 也会变化，常数未受控制。这仍以第二节的包含和体积条件为前提。
