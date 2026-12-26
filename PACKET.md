# 好位的单位理想在张量空间中可以放宽到什么程度

本篇只查 [PRESSURE.md](PRESSURE.md) 的一个地方 $`p=\ell=6000000001`$。在此不预先限定开始时的全纯区域恰为最大整环。即使采用一类更宽的全秩格，并允许其后任意保对数壳的线性作用，仍与 III 下界和 IV 在其余位置的松标量界不相容。

## 1　待检查的原文接口

[III 例 3.6(ii)](https://www.kurims.kyoto-u.ac.jp/~motizuki/Inter-universal%20Teichmuller%20Theory%20III.pdf#page=107) 在一个域中用分式理想表示线丛。[命题 3.7(ii)](https://www.kurims.kyoto-u.ac.jp/~motizuki/Inter-universal%20Teichmuller%20Theory%20III.pdf#page=110) 要求相应局部子模的有理张成等于整个张量空间。只把单槽的整数和其他槽的 1 作张量，通常达不到这一点。[命题 3.9(iii)](https://www.kurims.kyoto-u.ac.jp/~motizuki/Inter-universal%20Teichmuller%20Theory%20III.pdf#page=117) 给出全局体积与线丛次数的相容性。

[III 命题 3.1(ii)](https://www.kurims.kyoto-u.ac.jp/~motizuki/Inter-universal%20Teichmuller%20Theory%20III.pdf#page=93)、[注记 3.9.1(i)](https://www.kurims.kyoto-u.ac.jp/~motizuki/Inter-universal%20Teichmuller%20Theory%20III.pdf#page=118) 给每个直和域取整数环。[注记 3.9.4(iv)–(v)](https://www.kurims.kyoto-u.ac.jp/~motizuki/Inter-universal%20Teichmuller%20Theory%20III.pdf#page=124) 把整数环乘以指定幺半群元素来计算体积，再将做法逐分量推广到张量，好位省略 $`q`$。这给出标准的全纯初值。若单位理想的任一相对紧实现 $`P`$ 只满足 $`x\in P\Rightarrow x^2\in P`$，就已有 $`P\subseteq R^\nu`$。因为某个分量若有负赋值，其连续平方不可能有界。这里平方指张量环内的运算。仅在抽象范畴中谈对象的张量平方还不能直接得到此性质。

[定理 3.11(ii)](https://www.kurims.kyoto-u.ac.jp/~motizuki/Inter-universal%20Teichmuller%20Theory%20III.pdf#page=155) 和 [推论 3.12](https://www.kurims.kyoto-u.ac.jp/~motizuki/Inter-universal%20Teichmuller%20Theory%20III.pdf#page=174) 中所有**可能**像是否都由受控初值和这些操作产生，仍须独立核对。下述估计可以容纳部分不保持乘法、甚至容许负赋值的全秩实现。

## 2　判别式控制的分量界

令 $`k/\mathbb Q_p`$ 有限正规，$`N=[k:\mathbb Q_p]`$，$`O`$ 为整数环，$`d=v_p(\mathfrak D_{k/\mathbb Q_p})`$，$`v_p(p)=1`$。置
```math
 V=k^{\otimes n}\simeq\prod_{\gamma\in G^{n-1}} k,\quad
 R=O^{\otimes_{\mathbb Z_p} n},\quad
 R^\nu=\prod_{\gamma\in G^{n-1}} O,\qquad G=\operatorname{Gal}(k/\mathbb Q_p).
```
有理张量以 $`\mathbb Q_p`$ 为底。$`\mu`$ 是以 $`R^\nu`$ 为零点、乘 $`p`$ 后减去 $`\log p`$ 的归一化对数体积。设 $`L\subset V`$ 是任意满 $`\mathbb Z_p`$ 格，$`RL\subseteq L`$。记
```math
 r_\gamma=\min_{x\in L}v_p(x_\gamma),\qquad
 \bar r=N^{1-n}\sum_\gamma r_\gamma,\qquad
 \omega=\bar r-\min_\gamma r_\gamma\ge0 .
```
则
```math
 -\min_\gamma r_\gamma
 \ \le\ \frac{\mu(L)}{\log p}+\frac{(n-1)d}{2}+\omega .\tag{1}
```
特别地，若各分量最低阶相同且 $`\mu(L)\le0`$，负赋值的深度最多为 $`(n-1)d/2`$。若 $`L`$ 在除一个槽外其余槽的独立 $`G`$ 作用下不变，就有 $`\omega=0`$，因为这些作用在分量指标上传递。若 $`L`$ 加性封闭，各槽只要求乘任意单位后仍落在 $`L`$，则已足以推出 $`R`$ 稳定性。每个非单位都是两个单位之差。

**证明。** 先将 $`L`$ 在各分量乘以一个阶为 $`-r_\gamma`$ 的元，得到格 $`L'\subseteq R^\nu`$。每个投影都含单位。证明
```math
 [R^\nu:L']\le [R^\nu:R].\tag{2}
```
有限剩余域下未必有同一个向量在所有分量同时取单位。为此取非分歧扩张 $`E/\mathbb Q_p`$，使剩余域大小大于 $`N^n`$，并将三个格都张量到 $`O_E`$。原长为 $`l`$ 的有限 $`\mathbb Z_p`$ 模在扩张后作为 $`O_E`$ 模的长仍为 $`l`$。每个 $`O\otimes O_E`$ 是若干整数环的直积，因为非分歧基变换是有限 étale 的。在每个新分量中，$`L'_E`$ 仍有单位投影。选定格基后，每个分量投影不是单位的条件在系数剩余空间上是一个真线性子空间。分量不超过 $`N^n`$ 个，由计数不能覆盖整个空间。因此存在 $`x\in L'_E`$ 在每个分量皆为单位。由模稳定性，
```math
 xR_E\subseteq L'_E\subseteq R^\nu_E .
```
乘 $`x`$ 是 $`R^\nu_E`$ 的 $`O_E`$ 模自同构。比较两个商模的长度即得 (2)。

$`R`$ 的判别式阶为 $`nN^n d`$，这可由张量基的迹矩阵逐次计算。$`R^\nu`$ 的判别式阶为 $`N^n d`$。由子格的判别式等于原判别式乘指数的平方，
```math
 -\mu(R)/\log p=\log_p[R^\nu:R]/N^n=(n-1)d/2 .
```
由 (2)，$`\mu(L')\ge\mu(R)`$。而 $`\mu(L')=\mu(L)+\bar r\log p`$，代入即得 (1)。

这个常数来自实际格的差异。若 $`e(n-1)d`$ 为偶数，以各分量同乘赋值 $`-(n-1)d/2`$ 的元缩放 $`R`$，得到 $`\mu(L)=0,\omega=0`$ 且 (1) 取等的例子。即使该缩放未保持所有独立的 $`G`$ 作用，投影最低阶仍一致。相反，取两个分量的理想分别为 $`p^{-m}O,p^m O`$，其余不变，得到总体积为零而最低阶为 $`-m`$ 的 $`R^\nu`$ 理想，故必须控制分量失衡或施加其他条件。

## 3　代入原来的一个好位

用 [RAW.zh-CN.md](RAW.zh-CN.md) 的 A、B 数据，按 [HEIGHT_ALT.md](HEIGHT_ALT.md) 的四次倍点估计取 $`L_A=4405000000`$、$`L_B=10991000000`$，与 [PRESSURE.md](PRESSURE.md) 的单点检验相同。$`K/\mathbb Q`$ 正规，故 $`k=K_v`$ 也正规。写 $`M=I^{\otimes n}`$，$`I=(2p)^{-1}\log_p O^\times`$。由 [PRESSURE.md 第 2 节](PRESSURE.md) 的直接估计，
```math
 R^\nu\subseteq p^{-2}M,\qquad M\subseteq p^{-2n}R^\nu,\qquad
 d\le1+1/(p-1).
```
第一式也可直接由 [IV 命题 1.4(iii)](https://www.kurims.kyoto-u.ac.jp/~motizuki/Inter-universal%20Teichmuller%20Theory%20IV.pdf#page=13) 的第一重包含得出，因 $`\lceil n(d+a_p-1)\rceil\le2`$。第二式用对数级数的赋值下界 $`-1`$。

现在每个标号 $`j`$ 的每个候选可以在 $`M`$ 或本篇的任一 $`L`$ 中取初值。对每一个 $`L`$ 要求
```math
 \mu(L)/\log p+\omega\le t,\quad t\ge0 .
```
不要求各候选采用同一个 $`L`$。允许任意保 $`M`$ 的线性同构，并允许在任意一步对一个槽乘任一 $`I`$ 中元素，这一步至多损失 4 层。由 (1) 先把 $`L`$ 扩到
$`p^{-\lceil (n-1)d/2+t\rceil}R^\nu`$，再放入相应 $`M`$ 的倍数。故最后所有像及其共同全纯包的归一化对数体积至多
```math
 \big(2n+(n-1)d/2+7+t\big)\log p .
```
把该式对 $`j`$ 取平均、除以 $`A'=(p+1)/4`$。记 $`X=1/A',W=1+X`$，即可在 [PRESSURE.md](PRESSURE.md) 中把这一个好位的项改成
```math
 \big(2W+(1+1/(p-1))/2+X(7+t)\big)\log p .
```
其他各处仍取 IV 第 28–30 页的松标量上界，无穷处仍另加容差。结果为下表的严格负上界。运行本项目的 [pressure.py](pressure.py) 可复核。

| 组别 | $`t=0`$ | 额外允许的 $`t`$ | 加入 $`t`$ 后 |
|---|---:|---:|---:|
| A | −4.0486217 | 250,000,000 | −0.2961175 |
| B | −4.2943284 | 250,000,000 | −0.5418241 |
| B，用 $`e_5=4`$ | −6.8908068 | 400,000,000 | −0.8868000 |

这进一步限制了用全秩格的不同实现来弥合差额的可能。$`R`$ 稳定性只用于初值，后续包含任意保 $`M`$ 的同构。独立槽的 Galois 不变性是保证 $`\omega=0`$ 的一种充分条件，不能将作用于代数闭包的 $`G_{K_v}`$ 与置换 $`k`$ 的 $`\operatorname{Gal}(k/\mathbb Q_p)`$ 当作同一群。对所有原文可能像的穷尽性，本篇没有增加一条未经验证的公理。
