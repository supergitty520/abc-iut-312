# 违反比较的序列必须满足的条件

以下采用 GENERATOR.md 的 (G) 和高度、体积归一化，不需要在各张量位置之间取并。固定 $`D`$，允许辅助素数 $`\ell`$、上层字段和初始数据都变化。结果取决于 [OpenAI 截断高度定理 A](https://github.com/openai/math/blob/main/preprints/Vojtas-conjecture-and-strong-Bombieri-Lang-December-11-2026/build/main.tex#L214-L274)。本篇保留截断高度不等式的实际误差，分析还需补多少。

## 1　一个没有渐近符号的分解

记 $`h=h(J),\ P_0=\max(7,D+1)`$。沿用 HEIGHT.md 的 $`b_u,t_0,t_1,t_\infty,n_u`$。用 $`[z]`$ 表示对 $`p>P_0,\ u\mid p`$ 求 $`\sum n_u z_u\log p`$。令
```math
 \delta_0=h-[t_0],\quad
 \delta_1=h+\log(3456)-[t_1],\quad
 \delta_\infty=h-Q_*,
 \qquad
 \mathcal V=[b]-h .
```
三个 $`\delta`$ 均非负。$`\mathcal V`$ 是带符号的截断计数误差，已把小素数略去。定理 A 蕴含 $`\mathcal V\ge-\varepsilon h-C_{D,\varepsilon}`$，原因同 HEIGHT.md 第 4 节。

在每个大素数处定义
```math
 L_u=\max_{\alpha}
 \left\{-\nu_p(\alpha1)+\frac1{m A'}\sum_{j=1}^m
   \big(a_j-\nu_p(\alpha\theta_j)\big)\right\}.
```
未选中时 $`\theta_j=1,\ a_j=0`$，故 $`L_u=A g_1/A'`$。紧性给最大值。令
```math
 P_u=L_u-b_u+t_0/3+t_1/2+
 \begin{cases} t_\infty/(6\ell A'),&\text{选中},\\
 t_\infty/(6\ell),&\text{未选中}.
 \end{cases}
```
由 GENERATOR.md 第 6–8 节 $`P_u\ge0`$，包括所有标号共用同一个 $`\alpha`$ 的情况。在小素数处只使用恒等，保留真实极点阶。故 $`B\ge A'[L]-C Q_*`$，其中 $`C=A'/6`$，且 $`[t_\infty-q]\le \delta_\infty`$，此处 $`q`$ 指各处的 $`q_u`$。代入给出
```math
 \boxed{
 \frac{B-Q}{A'}\ge
 \frac{1-1/\ell}{6}\delta_\infty+
 \frac{Q_*}{3\ell A'}+
 \frac{\delta_0}3+\frac{\delta_1}2+
 [P]+\mathcal V-\frac{\log(3456)}2 .
 }\tag{1}
```
这里没有把 $`[\cdot]`$ 中的截断极点误认为全体极点。

若有违反比较的序列且 $`\ell\to\infty`$，GENERATOR.md 式 (9) 后的论证给出 $`h\to\infty`$。对任意固定 $`\varepsilon>0`$ 代入式 (1)，除以 $`h`$ 后取极限上界，再令 $`\varepsilon`$ 趋零，则
```math
 \delta_0+\delta_1+\delta_\infty+[P]=o(h),
 \qquad \mathcal V=o(h). \tag{2}
```

## 2　辅助素数本身

当 $`p=\ell>P_0`$，所有 $`u`$ 均未选中。由 $`\mu_\ell\subseteq K`$ 及 GENERATOR.md 第 7 节，$`g_1\ge 1-2/(\ell-1)`$。若某个 $`u`$ 为极点，它在 $`\delta_\infty`$ 内的贡献至少是 $`(\log\ell)/D`$。否则在全部 $`u`$ 上都有
```math
 1-b_u+t_0/3+t_1/2\ge 1/(3D).
```
故充分大的 $`\ell`$ 有 $`[P]\ge(\log\ell)/(6D)`$。两种情形结合式 (2) 得
```math
 \boxed{\log\ell=o(h).} \tag{3}
```
这在未假设位置取并时也成立。


## 3　选中位里哪些分歧会给出额外项

对 $`p>P_0`$ 的选中位，写 $`E=e(K/\mathbb Q_p)`$，$`h_1=h(1)`$（此处按 WILD.md 的对数格深度），$`M=E/p^{h_1}`$。由 GENERATOR.md 第 3、6 节，$`M\ge\ell`$，而且
```math
 p\mid E\quad\Longrightarrow\quad M\ge\ell(p-1).
```
当 $`h_1=0`$ 时后式由 $`p\ell\mid E`$ 得到。$`\mu_p\subset K`$ 时 $`\bar w(1)`$ 非例外，因 $`e_u<p-1`$。若 $`E\ge p-1`$，对每个整数 $`b\ge1`$ 都有
```math
 P_u\ge b-4p^b/M . \tag{4}
```
确实，取阈值 $`4p^{h_1+b}-(h_1+b)E`$，坏子空间的余维至少 $`4f-1`$，故普通因子的收益至少 $`1+b-4p^b/M`$。对末标号只要求无损，可由 GENERATOR.md 第 8 节的计数或多项式法同时实现。若 $`p\nmid E`$ 且 $`E>p`$，更有
```math
 P_u\ge 1-p/E . \tag{5}
```
用 $`G_1\le p-E`$ 为阈值。因 $`p\nmid E,\ E>p`$，首层不并列。余维至少 $`f`$。当 $`f=1`$ 时 $`\operatorname{Tr}(1)=E`$ 为单位，故普通输入也能避开这一子空间。其余标号按同一方法处理，得式 (5)。

固定 $`\eta>0`$。结合式 (2)、(4)、(5)，可得
```math
 \sum_{\substack{p>P_0,\ u\text{ 选中}\\p\mid E\ {\rm 或}\ E\ge(1+\eta)p}}
 n_u\log p=o(h). \tag{6}
```
当 $`p\mid E`$，用 $`b=1`$ 得 $`P_u\ge1-4p/(\ell(p-1))`$。当 $`p\nmid E`$ 时直接用式 (5)。

更细地，对 $`p\le\ell/8`$ 取 $`b=\lfloor\log_p(\ell/8)\rfloor\ge1`$，有
```math
 P_u\log p\ge(b-1/2)\log p\ge\tfrac14\log(\ell/8).
```
对任意固定 $`0<\eta<1`$，以式 (6) 处理 $`\ell/8<p\le(1-\eta)\ell`$。因每个出现的 $`n_u\ge1/D`$，得到
```math
 \boxed{\#\{p\le(1-\eta)\ell:\ \text{存在选中位}\}\cdot\log\ell=o(h).} \tag{7}
```
此处允许 $`p\le P_0`$，因式 (3) 吸收这有限多个素数。注意这里计的是支撑，未计极点阶。

## 4　未选中位的极端情形

当 $`p>\max(P_0,12D+1)`$ 且 $`u`$ 非极点时，除下表三种情形外都有 $`P_u\ge1/(6D)`$。

| 约化类型 | 需要满足的等式 |
|---|---|
| 不接触标记 | $`E=e_u`$ |
| 接触 0 | $`Et_0=3`$ |
| 接触 1728 | $`Et_1=2`$ |

若 $`E\ge p-1`$，用 $`g_1\ge1-2/(p-1)`$ 及第 2 节的不等式。若 $`E\le p-2`$，用 $`g_1=1-1/E`$。不接触时若 $`E>e_u`$ 则 $`E\ge2e_u`$。接触时若 $`Et_0/3`$ 或 $`Et_1/2`$ 大于 1，因是整数，扣去 $`1/E`$ 后仍至少剩一半。这证明表格断言。故除表中各项外，所有非极点在 $`[b]`$ 中的贡献合计 $`o(h)`$。未选中极点也合计 $`o(h)`$，因 $`t_\infty\ge1/e_u`$ 且 $`n_u\ge1/D`$，并有式 (2)。

这些限制仍允许极点的阶很大，也允许所有主要极点都在 $`p`$ 远大于 $`\ell`$ 的素数上。它们不是排除所有例外族的证明。


## 5　平方标号的统一分布

对任意标记位 $`u`$ 选中时，令 $`e=e_u\le D`$，$`v=e q_u`$。$`v`$ 为正整数且 $`\ell\nmid v`$，因为它乘上 $`F_v/k_u`$ 的分歧指数是 $`F_v`$ 中的极点阶。故对任意实数 $`z`$ 都有
```math
 \frac1m\sum_{j=1}^m\left\{\frac{v j^2}{2e\ell}+z\right\}
 =\frac12+O_D\!\left(\frac{\log^2(2\ell)}{\sqrt\ell}\right). \tag{8}
```
花括号表示分数部分。这个误差对 $`z,v,e,p`$ 一致。

**证明。** 取 $`N=2e\ell`$，$`e_N(t)=\exp(2\pi i t/N)`$。离散函数 $`F(a)=\{a/N+z\}`$ 在 $`a\bmod N`$ 上的平均值是 $`1/2+O(1/N)`$，周期总变差至多 2。记其归一化 Fourier 系数为 $`\widehat F(r)`$，对差分取 Fourier 变换给
```math
 |\widehat F(r)|\le\frac2{N|1-e_N(r)|}
 \le \frac1{2\min(r,N-r)}\qquad (0<r<N).
```
区间示性函数 $`\mathbf1_{[1,m]}`$ 也有同一非零频率界。对任意 $`\ell\nmid r`$，平方展开完全和、令两个指标的差为 $`h`$、再对另一指标求和，可得
```math
 \left|\sum_{a\bmod N} e_N(rv a^2+b a)\right|^2
 \le N\gcd(2rv,N)\le 2DN .
```
最后一步用 $`\ell\nmid rv`$。插入区间示性函数的 Fourier 展开，于是
```math
 \frac1m\left|\sum_{j=1}^m e_N(rv j^2)\right|
 \le \frac{\sqrt{2DN}}m(2+\log N).
```
再乘 $`|\widehat F(r)|`$ 对这些频率求和。余下非零且 $`\ell\mid r`$ 的至多 $`2D-1`$ 个频率只用平凡估计，贡献 $`O_D(1/\ell)`$。这就给出式 (8)。必要时可直接采用总误差
```math
 \epsilon_D(\ell)=
 \frac{2D\sqrt{\ell}}{m}(2+\log(2D\ell))^2+
 \frac{D+1}{\ell}.
```

## 6　选中位统一有正余量

记 $`\sigma_\ell=1/4-\epsilon_D(\ell)-2/\ell`$。充分大的 $`\ell`$ 时 $`0<\sigma_\ell<1/4`$。以下证明对每个 $`p>P_0`$ 的选中位
```math
 A'P_u\ge \sigma_\ell. \tag{9}
```
事实上将证明 $`A'(L_u-1)\ge\sigma_\ell`$，从而即便不计 $`P_u`$ 中选中位的 $`q_u/(6\ell A')`$ 也成立。

**第一种，$`E\le p-2`$。** GENERATOR.md 第 4.1、8 节给 $`-\nu_p(\alpha1)\ge1-1/E`$，末标号收益至少 $`\{a_j\}-1/E`$，$`a_j=j^2q_u/(2\ell)`$ 不是整数。因此
```math
 A'(L_u-1)\ \ge\ \frac12-\epsilon_D(\ell)-\frac{A'+1}{E}
 \ \ge\ \sigma_\ell
```
因为 $`E\ge\ell,\ A'+1=(\ell+5)/4`$。

**第二种，$`E=p-1`$。** 无 $`\mu_p`$ 或 $`f>1`$ 时，GENERATOR.md 第 6 节第二种情形及第 8 节给同一估计。有 $`\mu_p`$ 且 $`f=1`$ 时，把上式 $`(A'+1)/E`$ 换成 $`2(A'+1)/E`$，但此时 $`6\ell\mid E`$，所以仍可用式 (9)。

**第三种，$`E>p`$ 且 $`p\mid E`$ 或 $`E\ge3p/2`$。** 对前者用式 (4) 的 $`b=1`$，对 $`p\nmid E`$ 的后者用式 (5)。这两式均直接给 $`L_u-1`$ 相同的下界，因而余量充分。$`E=p`$ 由 $`\ell\mid E,\ \ell\ne p`$ 排除。

**第四种，$`p<E<3p/2`$。** 无 $`\mu_p`$，因为 $`p-1\nmid E`$。又 $`p\nmid E`$，$`h(1)=0`$。对每个本原输入 $`w(1),w(\theta_j)`$ 均可把 $`v(2p\alpha w)`$ 送到 $`G_1=p-E`$。理由是 $`\mathcal B(G_1)`$ 为真子空间，余维至少 $`f`$，若 $`f=1`$，它含有迹为单位的 1，故不含整个迹核。每次失败的概率至多 $`1/p`$，而 $`m+1<p`$ 因为 $`\ell\le E<3p/2`$。所以可同时达到。普通因子收益为 $`2-p/E`$，末标号由对数格深度的定义给出
```math
 a_j-\nu_p(\alpha\theta_j)=\frac{c_j-G_1}{E}
 \ge\left\{a_j-\frac{G_1}{E}\right\},
 \qquad c_j=v(2p w(\theta_j)).
```
以 $`z=-G_1/E`$ 用式 (8) 即得。四种情况覆盖全部选中大素数。

## 7　对高度误差的要求由平方量级降到一次量级

令 $`y_u=b_u-t_0/3-t_1/2`$。对 $`p>\max(P_0,12D+1)`$ 的非极点，$`g_1\ge y_u`$，由第 4 节证明也可直接看出。所以
```math
 A'P_u=A'(g_1-y_u)+g_1\ge\sigma_\ell y_u .
```
若 $`p=\ell`$ 且不是极点，由 $`g_1\ge1-2/(\ell-1)`$ 得对充分大 $`\ell`$ 可再多留 $`A'/(6D)`$。选中位有 $`y_u=1`$，已由式 (9) 处理。未选中极点用 $`P_u\ge0`$，其 $`y_u=1`$ 的加权和至多 $`D\delta_\infty`$。丢弃的 $`p\le12D+1`$ 对 $`[y]`$ 的**上界**有 $`O_D(1)`$ 的代价，因为 $`y_u\le1`$。又
```math
 [y]\ge h/6+\mathcal V-\log(3456)/2 .
```
由此得
```math
 A'[P]\ge\sigma_\ell(h/6+\mathcal V-D\delta_\infty)
 +\mathbf1_{\ell\text{ 处无极点}}\frac{A'}{6D}\log\ell-O_D(1).
```
代入式 (1)，在 $`\ell`$ 处有极点时，余下的 $`\delta_\infty`$ 项的系数对充分大的 $`\ell`$ 至少为 $`A'/12`$，而 $`\delta_\infty\ge(\log\ell)/D`$。因此
```math
 \boxed{
 \frac{B-Q}{A'+\sigma_\ell}
 \ \ge\
 \mathcal V+\frac{\sigma_\ell h}{6(A'+\sigma_\ell)}
       +\frac{\log\ell}{20D}-O_D(1).
 }\tag{10}
```
与 GENERATOR.md 式 (9) 相比，$`h`$ 前的正系数现在为 $`(1+o_D(1))/(6\ell)`$，原来来自 $`Q_*/(3\ell A')`$ 的系数只有 $`O(1/\ell^2)`$。式 (10) 仍保留带符号的误差 $`\mathcal V`$。例如对任意固定 $`0<\kappa<1/6`$，若有 $`h-[b]\le \kappa h/\ell+O_D(1)`$，则充分大的 $`\ell`$ 不可能违反比较。定理 A 只有对每个固定容差的保证，尚不足以在全部输入上使用这个推论。


## 8　所有辅助素数的精确统一常数

另有一个不需要 Fourier 估计的有限结果。令 $`S`$ 为 $`\mathbb F_\ell^\times`$ 中任一平方陪集，按 $`1,\ldots,\ell-1`$ 取代表。则
```math
 \boxed{\frac1m\sum_{a\in S}a\ \ge\ A'+\frac{\ell}{21}.} \tag{11}
```
常数 $`1/21`$ 最好，等号仅在 $`\ell=7,\ S=\{1,2,4\}`$。

**证明。** $`S`$ 的基数为 $`m`$ 且乘以 4 后不变。将其和减去 $`1+\cdots+m`$，得
```math
 \sum_{\substack{1\le i\le m\\ i\notin S}}(\ell/2-i)
 +\sum_{\substack{m<j<\ell\\j\in S}}(j-\ell/2).
```
任取 $`1\le i\le m`$ 使 $`j=4i\bmod\ell>m`$，则上式至少包含两项之一，且各 $`i`$ 所用的项彼此不重。令
```math
 f(t)=\max(0,\min(1/2-t,\{4t\}-1/2)),\qquad 0\le t\le1.
```
所以差至少为 $`\ell\sum_{i=1}^{\ell} f(i/\ell)`$。$`f`$ 支撑在 $`[1/8,1/4]`$ 与 $`[3/8,1/2]`$，两段达到最高点的位置为 $`1/5,2/5`$，高度为 $`3/10,1/10`$。第一段在 $`1/4`$ 处有跳跃。逐段积分与取总变差得
```math
 \int_0^1 f(t)\,dt=1/40+1/160=1/32,\qquad
 \mathrm{Var}(f)=4/5.
```
在每个网格小区间用变差控制右端点求积误差，故差至少为 $`\ell(\ell/32-4/5)`$。当 $`\ell\ge105`$，它严格大于 $`\ell m/21`$。对 $`5\le\ell<105`$ 的 25 个素数用纯整数计算
```math
 21\sum_{i=1}^m\max(0,\min(\ell-2i,2(4i\bmod\ell)-\ell))\ \ge\ 2m\ell.
```
excess_check.py 检查该式以及两个陪集的等号，另作至 5000 的冗余复算。

## 9　选中大素数的显式余量

对**全部** $`\ell\ge5`$，$`p>P_0`$ 的选中位都有
```math
 \boxed{ A'P_u\ge \frac1{42 e_u}\ge\frac1{42 D}. }\tag{12}
```

1. 若 $`E\le p-1`$，令 $`g=\gcd(M_0,E)`$，$`N=E/g`$，则 $`\ell\mid N,\ N\mid2e_u\ell`$。写 $`b_j=j^2M_0\bmod E`$。各 $`b_j/g`$ 模 $`\ell`$ 正好给出一个平方陪集，所以 $`\overline b\ge g(A'+\ell/21)`$。除 $`E=p-1,\ f=1,\ \mu_p\subset K`$ 外，第 6 节的逐位估计给
```math
 A'P_u\ge\frac{\overline b-(A'+1)+M_0/3}{E}
 \ge\frac{g\ell}{21E}.
```
这里用到了 $`3\mid M_0`$。例外情况下将 $`(A'+1)`$ 改为 $`2(A'+1)`$，但 $`3\mid g`$，故 $`g A'-2(A'+1)+M_0/3\ge A'-1>0`$，同一结论仍成立。
2. 若 $`p<E<3p/2`$，第 6 节末段给出的各分数部分是网格 $`1/N`$ 上的共同平移，且互异，故平均至少为 $`(m-1)/(2N)\ge(\ell-3)/(8e_u\ell)\ge1/(20e_u)`$。这里 $`L_u`$ 的普通因子部分已经超过 1。
3. 若 $`E\ge3p/2`$ 且 $`p\nmid E`$，式 (5) 给 $`P_u\ge1/3`$。若 $`p\mid E`$，则 $`P_u\ge 1-4p/(\ell(p-1))\ge3/25`$。均强于所需。证毕。


## 10　合并未选中位，得到显式的一次系数

取 $`p>P_0`$，未选中，令 $`y_u`$ 如第 7 节。若 $`u`$ 非极点，则
```math
 A'P_u=A g_1-A'y_u\ \ge\ \tfrac15 y_u. \tag{13}
```
若 $`u`$ 为极点且 $`E>1`$，同一结论成立。若极点处 $`E=1`$，$`P_u\ge0`$，但此时 $`t_\infty\ge6\ell`$。

**核查。** 只须讨论 $`y_u>0`$。若 $`g_1\ge1-1/E`$，由 HEIGHT.md 第 4 节知非极点有 $`g_1\ge y_u`$，极点有 $`g_1+t_\infty/(6\ell)\ge1`$，且 $`E>1`$ 时 $`g_1\ge1/2`$。$`E=1`$ 非极点时 $`y_u\le0`$。故只需核查 GENERATOR.md 第 7 节较弱的三个下界。

- $`E=p,\ f=1,\ \mu_p\not\subset K`$ 有 $`g_1\ge1-2/p`$。此时 $`6\ell\mid p-1`$，故 $`A g_1-A'\ge1-2A/p>1/5`$。
- $`\mu_p\subset K,\ E=(p-1)p^{h_1},\ f=1`$ 给 $`g_1\ge1-2/(p-1)`$。有 $`p=\ell`$ 或 $`6\ell\mid p-1`$，所以 $`1-2A/(p-1)\ge1/5`$，这里还要求 $`3\mid p-1`$，故 $`p=\ell`$ 时至少为 13。
- $`\mu_p\subset K,\ E=(p-1)p^{h_1},\ f\ge2`$ 有 $`g_1\ge1-1/(p-1)`$。若 $`p=\ell`$ 仍如上。否则 $`e_u\mid p-1`$ 且 $`p\nmid6\ell`$，由 GENERATOR.md 第 7 节可知非极点 $`g_1\ge y_u`$，极点 $`g_1+t_\infty/(6\ell)\ge1`$。

在所有情况下 $`y_u\le1`$，得式 (13)。

令 $`\sigma=1/(42D)`$。由式 (12)、(13)，因为未选中且 $`E=1`$ 的极点支撑权至多为 $`\delta_\infty/(6\ell)`$，有
```math
 A'[P]\ge \sigma\left([y]-\frac{\delta_\infty}{6\ell}\right),\qquad
 [y]=h/6+\mathcal V+\delta_0/3+\delta_1/2-\log(3456)/2 .
```
代入式 (1)，得到完全显式的判据
```math
 \boxed{
 \frac{B-Q}{A'+\sigma}\ge
 \mathcal V+\frac{\sigma h}{6(A'+\sigma)}
 +\frac{\delta_0}3+\frac{\delta_1}2-\frac{\log(3456)}2
 +\frac{(A'(\ell-1)-\sigma)\delta_\infty+2Q_*}
        {6\ell(A'+\sigma)} .
 }\tag{14}
```
因此在相同的 (G) 条件下，若
```math
 h-[b]\ \le\
 \frac{\sigma+2/\ell}{6(A'+\sigma)}h-\frac{\log(3456)}2,
```
则 $`Q\le B`$。这里用 $`A'(\ell-1)-\sigma\ge 2`$ 和 $`\delta_\infty+Q_*=h`$。该式可对具体 $`J,\ell`$ 直接验证，既不用 $`K`$ 的大次数计算，也不调用尚未数值化的 Vojta 误差。它是充分条件。

对大 $`\ell`$ 可将 $`\sigma`$ 取为 $`\min(1/5,\sigma_\ell)`$ 而保持式 (14)。若要使用第 7 节的更高渐近系数及 $`\log\ell`$ 项，则仍用式 (10)。将本节取 $`\sigma=1/(42D)`$ 的版本与任一可计算定次数截断高度界合用，足以把取容差时对 $`\ell`$ 的依赖从平方降到一次。


## 11　直接接到 OpenAI 的两条 abc 定理

令 $`J\in\mathbb Q\setminus\{0,1728\}`$，$`h=h(J)`$，$`D=1`$，$`\sigma=1/42`$，所以
```math
 N_\ell=\frac{6(A'+\sigma)}{\sigma}=63\ell+69.
```
把 $`J/1728=r/s`$ 写为既约分数。$`|r|,|s|,|s-r|`$ 中最大的等于另两个之和，故把它们重排成互素正整数 $`a,b,c`$，$`a+b=c`$。这里对 $`J`$ 的符号没有附加限制。直接有
```math
 \log c\ge h-\log1728,\qquad
 \log\operatorname{rad}(abc)\le[b]+\log210.
```
右端 $`[b]`$ 表示本文的截断计数，与三元组中的整数 $`b`$ 不同。原因是 $`p>7`$ 时 $`J/1728`$ 与三标记的接触恰好检验 $`p\mid rs(s-r)`$，小素数最多只用 $`2,3,5,7`$。

若 $`B<Q`$，式 (14) 得
```math
 \log\operatorname{rad}(abc)
 < (1-1/N_\ell)\log c+\tfrac12\log3456+\log210+\log1728
 < (1-1/N_\ell)\log c+17.
```
因此对任意 $`L\ge\ell`$，取 $`N_L=63L+69`$，有严格推论
```math
 B<Q,\quad\log c\ge34N_L\quad\Longrightarrow\quad
 \log\operatorname{rad}(abc)<(1-1/(2N_L))\log c .\tag{15}
```
这里 $`L`$ 为整数。若希望只用 $`J`$ 表示充分大的条件，$`h\ge34N_L+\log1728`$ 足够。

**直接的 Witt 增量方法。** 对所有 $`\ell\le L`$ 一起计数，用 [OpenAI《The abc conjecture》Exceptional ranges，第 252–272 行](https://github.com/openai/math/blob/main/preprints/The-abc-conjecture-December-11-2026/build/main.tex#L252-L272) 取 $`\eta=1/(2N_L)`$。在 $`\log c\ge34N_L`$ 的失败资料中，$`c`$ 所落入的不同区间 $`[2^{2^j},2^{2^{j+1}})`$ 的总数至多为
```math
 \exp(\exp(\exp(2\cdot10^{12} N_L))).
```
这是对高度区间的计数，没有限制最远的区间在哪里。JETS.md 的代换可在相应权重范围内等价检验论文定理 2.1(iii) 的增量恒等式。这里没有把 IUT 的 $`j`$ 标号直接作为该定理所需的插值样本。

**有效截断高度方法。** 用 [同文 Effective abc，第 120–150 行](https://github.com/openai/math/blob/main/preprints/The-abc-conjecture-December-11-2026/build/main.tex#L120-L150) 取 $`\varepsilon=1/(2N_L-1)`$，则 $`1+\lceil1/\varepsilon\rceil=2N_L`$。令 $`\operatorname{tow}_0(t)=t`$，$`\operatorname{tow}_{i+1}(t)=2^{\operatorname{tow}_i(t)}`$。式 (15) 排除 $`c\le\operatorname{rad}(abc)^{1+\varepsilon}`$，故
```math
 \boxed{ B<Q,\quad\ell\le L,\quad J\in\mathbb Q\quad\Longrightarrow\quad
 h(J)\le\log1728+\log\operatorname{tow}_6(2\cdot10^{15} N_L). }\tag{16}
```
$`\log c<34N_L`$ 时也显然满足此界。与前文所有结论相同，这一推论以 (G) 和规定的归一化为条件。式 (15) 是两种方法都能实际接受的输入。式 (16) 虽为具体数值界，仍极其巨大，远不能枚举全部例外；式 (15) 对单一小高度输入也不给出矛盾。


## 12　加强到 $`\sigma=1/(10D)`$

取最小非负剩余。对 $`\ell\nmid t`$，有两条初等估计
```math
 \begin{aligned}
 \frac1m\sum_{j=1}^m(tj^2\bmod\ell)&\ge A'+\ell/10
                  &&(\ell\ne7),\\
 \frac1m\sum_{j=1}^m(tj^2\bmod 2\ell)&\ge A'+\ell/5
                  &&(t\text{ 奇}). \tag{17}
 \end{aligned}
```
第一条的左端就是某个平方陪集的平均。对 $`F(a)=a/\ell`$，$`a=0,\ldots,\ell-1`$，非零频率 $`r`$ 的归一 Fourier 系数的绝对值由几何级数求导得到
```math
 \frac1{2\ell|\sin(\pi r/\ell)|}\le\frac1{4\min(r,\ell-r)}.
```
第 5 节同样的完全平方和计算表明在任一非零频率上，平方陪集的归一指数和绝对值至多 $`(1+\sqrt\ell)/(\ell-1)`$。所以第一条左端除以 $`\ell`$ 至少是
```math
 \frac12-\frac1{2\ell}-\frac{1+\log(\ell/2)}{2(\sqrt\ell-1)} .
```
末项随 $`\ell\ge1024`$ 递减，代入 1024、10000 分别足证第一条及第二条，因为模 $`2\ell`$ 的剩余至少为模 $`\ell`$ 的剩余。对 $`5\le\ell<10000`$ 直接检查两陪集，第一条只剩 $`\ell=7`$，第二条还须查双倍模数的为
```math
 7,11,19,23,31,47,59,71,79,103,167,191,239,263,311,359,479.
```
excess_check.py 逐一核查了这些素数的所有模 $`2\ell`$ 可逆元。

现在 $`p>P_0`$ 选中。记 $`e=e_u`$，沿第 9 节写 $`E=gn\ell,\ M_0=gt,\ \gcd(t,n\ell)=1`$，故 $`n\mid2e`$。若 $`E\le p-1`$，令 $`c=1`$，只有在 $`E=p-1,\ f=1,\ \mu_p\subset K`$ 时取 $`c=2`$，这时 $`3\mid g`$。第 9 节的估计给
```math
 A'P_u\ \ge\ \frac{\overline{tj^2\bmod n\ell}-c(A'+1)/g+t/3}{n\ell}.
```
由 $`3\mid gt`$ 可知 $`A'-c(A'+1)/g+t/3\ge0`$。确实 $`c=1,g=1`$ 时 $`t\ge3`$，$`c=1,g\ge2`$ 时显然，$`c=2,g\ge3`$ 时至少为 $`(A'-1)/3`$。若 $`n=2e`$，则 $`t`$ 奇，用式 (17) 第二条即得 $`A'P_u\ge1/(10e)`$。若 $`n\le e`$ 且 $`\ell\ne7`$，用第一条即可。

若 $`\ell=7`$ 且 $`n\le e`$，模 7 陪集均值至少 $`7/3`$，需分子至少 $`7/10`$。当 $`c=1,g\ge2`$ 或 $`g=1,t\ge6`$ 时已足。$`c=g=1,t=3`$ 时用非平方陪集均值 $`14/3`$。$`c=2`$ 时 $`3\mid g`$，若 $`g\ge6`$ 或 $`t\ge2`$ 时也够。余下 $`c=2,g=3,t=1`$ 时 $`E=p-1`$ 为偶数，故 $`n`$ 为偶数，仍可用式 (17) 第二条。

若 $`p<E<3p/2`$，第 6 节的平移量为 $`x=1-p/E`$。当 $`x\ge1/(n\ell)`$，只看 $`A'x`$ 已得至少 $`1/(8e)`$。当 $`x<1/(n\ell)`$ 时没有任何分数跨过 1，未平移的 $`m`$ 个互异非零剩余平均至少为 $`A'/(n\ell)`$，同样足够。其他情况已由第 9 节第 3 项满足。故对全部选中位 $`p>P_0`$
```math
 \boxed{ A'P_u\ge1/(10e_u). }\tag{18}
```
第 10 节的式 (14) 现在可取 $`\sigma=1/(10D)`$。这一结论的定量分母为 $`6(A'+\sigma)/\sigma=15D(\ell+1)+6`$。

## 13　选射影高度消去平移误差

改记
```math
 h=h([J:1728-J:1728])=h([J/1728:1-J/1728:1]).
```
三坐标的任意比值的高度不超过 $`h`$。因此 $`[t_0],[t_1],Q_*`$ 都不超过 $`h`$。前两项只用 $`p>P_0`$，在那里 1728 是单位，分别以 $`J/1728,(J-1728)/1728`$ 的高度为界。第三项需注意 $`h(J)`$ 与新 $`h`$ 的差。 $`Q_*`$ 只求有限极点，$`\nu_p(1728)\ge0`$，故 $`(-\nu_p(J))^+\le(-\nu_p(J/1728))^+`$，仍由 $`h`$ 控制，且 $`[t_\infty-q]\le h-Q_*`$。三标记的截断高度结论仍用原来的有理直线，两个高度只差有界量。

用新 $`h`$ 重设 $`\mathcal V=[b]-h,\ \delta_i=h-[t_i]`$（$`i=0,1`$），$`\delta_\infty=h-Q_*`$。则式 (1) 和式 (14) 中的 $`-\log(3456)/2`$ 均删去。由 $`A'(\ell-1)-\sigma\ge2`$ 得
```math
 \boxed{\frac{B-Q}{A'+\sigma}\ge [b]-h+
   \frac{\sigma+2/\ell}{6(A'+\sigma)}h,\qquad
   \sigma=1/(10D).}\tag{19}
```
在有理数情形 $`h=\log\max(|u|,|t-u|,t)`$，小素数只用补 $`\log210`$。下文 RATIONAL.md 对奇素数一律使用 (G)，可以把小素数损失也消去。
