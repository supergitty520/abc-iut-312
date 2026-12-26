# 固定标签模型中，放宽局部自同构会使体积增加多少？

取 [LANA iut 仓库，2026-12-25 的 f1d9708e](https://github.com/lana-agents/iut/tree/f1d9708eefeb26de1c79638a944c658bce1b605a) 为核对版本。术语和数学命题按该版本说明。下文是书面推导，没有宣称 Lean 验证。它比较的是同一初始数据上的两个数值右端。

## 一　需要区分的对象

- $`L_i`$ 是一个有限扩张 $`K_i/\mathbb Q_p`$ 内的满 $`\mathbb Z_p`$ 格，具体取归一化对数壳。$`T=\bigotimes_{\mathbb Q_p} K_i`$ 是若干域的直积，$`R`$ 为各域的整环之积。令 $`L`$ 为 $`T`$ 中纯张量 $`\otimes_i y_i`$（$`y_i\in L_i`$）的 $`\mathbb Z_p`$ 线性张成。[Theory.lean，第 107–122 行](https://github.com/lana-agents/iut/blob/f1d9708eefeb26de1c79638a944c658bce1b605a/Iut/Concrete/LocalConstruct/Theory.lean#L107-L122) 同时定义了两种集合，本文使用其中的 shell。取包发生在缩放与自同构取并之后，不预先把 $`L`$ 扩成 $`RL`$。
- $`H(U)`$ 是按各直积分量取最小整环分式理想的包。本文的 $`U`$ 均有界且投影非零。$`H`$ 只取决于 $`\mathbb Z_p`$ 线性张成，也与非零纯张量缩放相容。
- 固定位置 $`r`$。$`x\in K_r^\times`$ 通过第 $`r`$ 个因子作用。置 $`a=\nu_p(x)`$，$`k=\max\{n\in\mathbb Z:xL_r\subseteq p^nL_r\}`$，$`\nu_p(p)=1`$。$`k`$ 是乘法矩阵在格基下各条目的最小赋值。取 $`x`$ 作用后的格，再让每个因子的格自同构独立作用。参见 [IndAut.lean](https://github.com/lana-agents/iut/blob/f1d9708eefeb26de1c79638a944c658bce1b605a/Iut/Concrete/LocalConstruct/IndAut.lean#L206-L224) 及 [ThetaRegion.lean](https://github.com/lana-agents/iut/blob/f1d9708eefeb26de1c79638a944c658bce1b605a/Iut/Concrete/ThetaRegion.lean)。

## 二　局部精确等式

若作用群取 $`G=\prod_i\mathrm{GL}_{\mathbb Z_p}(L_i)`$，则
```math
H\left(\bigcup_{g\in G}g(xL)\right)=p^k H(L).
\tag{A}
```
包含于右边来自 $`xL_r\subseteq p^kL_r`$。反向取 $`y\in L_r`$ 使 $`p^{-k}xy`$ 本原，也就是不在 $`pL_r`$ 中。这样的 $`y`$ 由 $`k`$ 最大可知存在。本原向量可以扩成一组格基，因此它可被某个格自同构送到预先指定的任一本原向量。固定其他因子的基向量不动，取并所得集合含 $`p^k`$ 倍的全部纯基张量。取 $`\mathbb Z_p`$ 张成后有反向包含，足以得到 (A)。不需要假定所有非纯张量都落在某个共同的像中。

由于每个域分量对 $`x`$ 都给相同的延拓赋值，按 $`\mathbb Q_p`$ 维数归一的对数体积满足
```math
\mu_{\log}(p^kH(L))-\mu_{\log}(xH(L))=(a-k)\log p .
\tag{B}
```
若 $`d_r=[K_r:\mathbb Q_p]`$，行列式的赋值为 $`d_r a`$，而所有矩阵条目都属于 $`p^k\mathbb Z_p`$，故 $`k\le a`$。这给出
```math
\operatorname{ind2Term}=(a-k)\log p\ \ge \{a\}\log p.
```
若 $`L_r`$ 是分式理想，则 $`k=\lfloor a\rfloor`$。对一般格只用不等式。即使进一步容许保持整个 $`L`$ 的任意线性自同构，(A) 不变，因为 $`p^k L`$ 仍给出上界。若容许标签置换且先取并再取包，(A) 中 $`k`$ 要换成允许位置的最小值。

## 三　整体严格正性和显式下界

用 [Gap.lean 的定义和加权恒等式](https://github.com/lana-agents/iut/blob/f1d9708eefeb26de1c79638a944c658bce1b605a/Iut/WallEquiv/Gap.lean#L747-L773) 令 $`\Delta`$ 等于固定标签模型的 RHS 减去 $`\log\operatorname{vol}(\mathrm{LGP}\cdot H(\mathrm{VC}(I)))`$。无穷位差为零，有限位按各标号、各元组的正权平均后相加。固定的一个标号 $`j`$ 满足 $`1\le j\le m=(\ell-1)/2`$。在选中坏位 $`w`$（在 $`F`$ 上），设 $`m_w`$ 为 Tate 参数的正整数阶，$`e_w,f_w`$ 为绝对分歧指数和剩余次数。缩放指数为
```math
a_j=\frac{j^2m_w}{2\ell e_w}.
```
这是 [Data.lean 的规范化](https://github.com/lana-agents/iut/blob/f1d9708eefeb26de1c79638a944c658bce1b605a/Iut/Concrete/ThetaLocalConstruct/Data.lean#L16-L36)。[初始条件](https://github.com/lana-agents/iut/blob/f1d9708eefeb26de1c79638a944c658bce1b605a/Iut/Cor312/ThetaData/AdmissiblePrime.lean#L145-L156) 要求 $`\ell\nmid m_w`$。因此每个 $`a_j`$ 都不是整数，严格正性已得，无需估计任何无穷位误差。

由满 2 阶扭点有理，$`2\mid m_w`$，见 HEIGHT.md 的 Tate 论证（在 $`F_w`$ 上只用 2）。各 $`j^2(m_w/2)`$ 模 $`\ell e_w`$ 的最小非负余数都非零且互异。这只需模 $`\ell`$ 检验 $`1,\ldots,m`$ 的平方不重复。因此平均余数至少是 $`(m+1)/2`$。元组权重按独立因子相乘，对其余因子求和为 1。$`F/F_{\rm mod}`$ 为 Galois，选定位之下的各 $`F`$ 位共享相同的归一极点阶和 $`e_w`$。故
```math
\boxed{\Delta\ \ge\
\frac{\ell+1}{4\ell [F:\mathbb Q]}
\sum_{w\in V(F)^{\rm bad}} f_w\log p_w\ >0 .}
\tag{C}
```
亦可不借用 2 阶扭点而对 $`2\ell e_w`$ 直接计数，得分母 8 的弱界。此处严格分开的是两条不等式的右端，不能从差为正推出有真实输入使一真一假，更不能由此判定原推论的真值。

## 四　为什么不能直接移到望月原文

[仓库说明](https://github.com/lana-agents/iut/blob/f1d9708eefeb26de1c79638a944c658bce1b605a/README.md#L306-L314) 明说放宽了变换范围。[IUT II，例 1.8(iv)](https://www.kurims.kyoto-u.ac.jp/~motizuki/Inter-universal%20Teichmuller%20Theory%20II.pdf#page=39) 的纯 $`\mathrm{Ism}(G)`$ 作用要与固定 $`G`$ 等变，并保持每个开子群对应的格。这个限制十分强。有关标量作用的在先讨论见 [MathOverflow 516954](https://mathoverflow.net/questions/516954/how-is-the-local-ism-action-in-ind2-realized-in-iut-iii-theorem-3-11i) 和其作者的[讨论稿](https://github.com/manchichi777-ux/iut-cor312-template-bounds/releases/tag/v1.0)。

在局部域 $`K`$ 的标准实现中，对每个有限扩张 $`E/K`$，令 $`\Lambda_E`$ 为 $`U_E=\mathcal O_E^\times`$ 在单位模全部扭点中的像。任给 $`\Lambda_E`$ 的开子格 $`C`$，取 $`U_E`$ 中的原像 $`\widetilde C`$。局部类域论的存在定理给有限阿贝尔扩张 $`L/E`$，其范数群为 $`\pi_E^{\mathbb Z}\widetilde C`$。范数赋值公式给 $`N(U_L)=\widetilde C`$。于是 $`C`$ 等于将每个元素的 Galois 共轭求和的算子在 $`\Lambda_L`$ 上的像。固定 $`G`$ 的等变性与对 $`\Lambda_L`$ 的保持迫使 $`C`$ 不变。由于 $`\mathbb Z_p x=\bigcap_n(\mathbb Z_p x+p^n\Lambda_E)`$，每条向量生成的直线子模都保持。比较一组基和两两之和，作用只能是单位标量。各层包含同一个非零底格，标量一致。

因此在这种实现下，纯 Ism 在单个固定张量格上不提供 (A) 中的本原向量传递性。固定格及其纯缩放在单位标量下保持。该结论不自动处理改变 $`G`$ 的自同构、Ind1 重标号、Ind3 的可容许集合选择或跨柱对应，亦不预设这些选择在原文中都可以独立实现。
