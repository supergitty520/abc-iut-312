# IUT III 注记 3.9.5(iv) 的两处局部问题

## 结论及范围

本篇核对京都大学作者主页公开的 [IUT III，第 127–130 页](https://www.kurims.kyoto-u.ac.jp/~motizuki/Inter-universal%20Teichmuller%20Theory%20III.pdf#page=127)，沿用该版本的页码和记号。[期刊条目](https://ems.press/journals/prims/articles/201527) 给出 2021 年正式版的出版信息。以下逐句判断只针对实际核到的文本。

第一处是作者自己举例后附加的一句等式。第二处是同一注记关于等体积子包存在性的局部断言，涉及实际的归一权重。它们都与推论 3.12 所引用的包络构造有关。它们没有直接给出违反推论 3.12 的一组数据。

## 1　固定分解后，不能任意搬动子格

在有限个局部域的直积中写 $`O=\prod O_i`$。按照注记 3.9.5(i)–(iii)，全纯包为 $`H=\lambda O`$，每个分量非零。对紧直积区域 $`P`$，令 $`\varphi(P)`$ 为包含它的最小包，
```math
 \Xi(P)=\{H'\subseteq\varphi(P):\ H'\text{ 是包},\
 \mu_{\log}(H')=\mu_{\log}(P)\},\qquad
 H_{\Xi(P)}=\bigcup_{H'\in\Xi(P)}H'.
```

**基本事实。** 若 $`\mu_{\log}(P)<\mu_{\log}(\varphi(P))`$，写 $`\varphi(P)=\lambda O`$，则 $`\lambda\notin H_{\Xi(P)}`$。因为任何包含 $`\lambda`$ 的 $`O`$ 子模都包含 $`\lambda O`$，只能是整个包。更强地，整个开集 $`\lambda O^\times`$ 都被漏掉了，这个集合的 Haar 测度为正。所以把等号改为几乎处处等号也不行。

### 直接代回第 129 页的例子

在 $`I=\mathbb Q_p^2`$ 取 $`O=\mathbb Z_p^2`$，Haar 体积归一为 $`\mu(O)=1`$。原例给
```math
 H_0=O,\quad H_1=p^{-1}\mathbb Z_p\times p\mathbb Z_p,\quad
 P=(\mathbb Z_p\cup\{p^{-1}\})\times\mathbb Z_p,\quad
 H_P=p^{-1}\mathbb Z_p\times\mathbb Z_p .
```
这里 $`\varphi(P)=H_P`$，而 $`\mu(P)=1`$。任何子包为 $`p^a\mathbb Z_p\times p^b\mathbb Z_p`$，其中 $`a\ge-1,\ b\ge0`$。等体积要求 $`a+b=0`$。只有 $`(0,0)`$ 和 $`(-1,1)`$ 两解。因此
```math
 H_{\Xi(P)}=H_0\cup H_1,\quad
 1=\mu(P)<\mu(H_{\Xi(P)})=2-1/p< p=\mu(H_P).
```
点 $`(p^{-1},1)`$ 明确不在前两个包里。即使把 $`P`$ 换成紧开直积 $`(p^{-1}+\mathbb Z_p)\times\mathbb Z_p`$ 也一样。

[原文第 129 页 (Ξ3) 例子的末句](https://www.kurims.kyoto-u.ac.jp/~motizuki/Inter-universal%20Teichmuller%20Theory%20III.pdf#page=129) 用 $`H_P`$ 的 $`\mathbb Z_p`$ 模自同构搬运 $`H_0,H_1`$ 得到填满 $`H_P`$ 的主张。该操作确实能得到更多等体积格，但这些格未必还是固定分解下的 $`O`$ 子模。例如以 $`(p^{-1},0),(0,1)`$ 为基，把第一个基向量送到两基向量之和，第二个保持不动。所得 $`H_1`$ 的像包含 $`(p^{-1},1)`$，却不包含 $`(p^{-1},0)`$，故对第一分量幂等元的乘法不封闭。此处错在额外等式。原来 (Ξ3) 所要举例说明的严格增大依然成立。

一般地若 $`H'\subsetneq H`$，则 $`H'`$ 落在至少一个分量缩小一阶的包中。由乘积 Haar 测度，所有真子包之并的相对体积恰为 $`1-\prod_i(1-(\#\kappa_i)^{-1})`$，这里 $`(\#\kappa_i)^{-1}`$ 表示剩余域大小的倒数。这给出定量的缺口。

## 2　(Ξnon1) 的权重问题

[第 128 页 (Ξ1) 的有限位条件](https://www.kurims.kyoto-u.ac.jp/~motizuki/Inter-universal%20Teichmuller%20Theory%20III.pdf#page=128) 要求 $`K`$ 的正规闭包在该有理素数上各处的剩余次数均为 1，并要求 $`P`$ 的对数体积等于某个直积 $`\mathbb Z_p`$ 子模 $`Q`$ 的对数体积。它声称此时 $`\Xi(P)`$ 非空。以下例子反驳这条局部充分条件。

### 2.1　局部算式

取 $`F_{\rm mod}=k`$ 为二次域，$`p>3`$ 在 $`k`$ 分裂成两个一次素点，选定的两个完备域 $`K_1,K_2`$ 的次数分别为 2、3，均全分歧，合成仍全分歧。令 $`O_i`$ 为各自整数环，$`\pi_i`$ 为一致化元，$`\mu_i(O_i)=1`$。在 $`I=K_1\oplus K_2`$ 上，按 [注记 3.1.1(ii)–(iii)，第 94–95 页](https://www.kurims.kyoto-u.ac.jp/~motizuki/Inter-universal%20Teichmuller%20Theory%20III.pdf#page=94)，以 $`O_1\times O_2`$ 为零点，对数体积为
```math
 \mu_{\log}(P_1\times P_2)=\tfrac14\log\mu_1(P_1)+\tfrac16\log\mu_2(P_2).
```
权重的分母是 $`[K_i:k_{u_i}]`$ 乘以两处 $`[k_{u_i}:\mathbb Q_p]`$ 之和。验证方法是取各处的 $`p`$ 乘法，它对整个对数体积的影响为 $`-\log p`$。

在 $`O_1`$ 取紧子集 $`D`$，含单位且 $`\mu_1(D)=p^{-1/3}`$。一种明确构造是以 $`0,\ldots,p-1`$ 为剩余代表，按 $`\pi_1`$ 展开，将 $`\sum_{i\ge0}d_i\pi_1^i`$ 映到 $`\sum_{i\ge0}d_i p^{-1-i}`$，取闭区间 $`[0,p^{-1/3}]`$ 的原像。该连续映射将 Haar 概率推为均匀分布，由数位柱集可核实。$`1`$ 映到 $`1/p`$，因此属于 $`D`$。[注记 3.1.1(iii)](https://www.kurims.kyoto-u.ac.jp/~motizuki/Inter-universal%20Teichmuller%20Theory%20III.pdf#page=95) 明确接受各因子为紧正测集的直积。[注记 3.9.7(ii)](https://www.kurims.kyoto-u.ac.jp/~motizuki/Inter-universal%20Teichmuller%20Theory%20III.pdf#page=146) 也讨论用外覆取下确界。

令
```math
 P=D\times O_2,\qquad Q=\pi_1 O_1\times\pi_2^{-1}O_2 .
```
则 $`Q`$ 为紧开直积 $`\mathbb Z_p`$ 子模，且
```math
 \mu_{\log}(P)=-\tfrac1{12}\log p
 =(-\tfrac14+\tfrac16)\log p=\mu_{\log}(Q).
```
原条件没有要求 $`Q\subseteq\varphi(P)`$。但 $`\varphi(P)=O_1\times O_2`$。它的任何子包 $`H=\pi_1^a O_1\times\pi_2^b O_2`$ 需有 $`a,b\ge0`$。若 $`H\in\Xi(P)`$，则
```math
 3a+2b=1.
```
无非负整数解。故 $`\Xi(P)=\varnothing`$。

### 2.2　怎样在初始数据上实现这两个权重

可从 MIXED.md 的一个固定二次模域例子出发，记原域为 $`F_0`$，原扭点域为 $`K_0=F_0(E[7])`$。下文选的 $`p`$ 是一个**新的好素数**，与那里的极点素数不同。由 Chebotarev 定理取 $`p>3`$ 在 $`K_0`$ 的正规闭包中完全分裂，避开 $`2,3,7`$ 以及原有坏位。写 $`pO_k=\mathfrak p_1\mathfrak p_2`$。在 $`k`$ 里用中国剩余定理取 $`a,b`$ 满足
```math
 a\equiv p\bmod\mathfrak p_1^2,\quad a\equiv1\bmod\mathfrak p_2,\qquad
 b\equiv1\bmod\mathfrak p_1,\quad b\equiv p\bmod\mathfrak p_2^2 ,
```
并在原有的选中坏位取 $`a,b`$ 都充分接近 1。令
```math
 F=F_0(\sqrt a,\sqrt[3]b),\qquad K=K_0F.
```
$`F_0`$ 含 $`\mu_3`$，故 $`F/k`$ 仍为 Galois，新增次数整除 6。限制到 $`G_F`$ 后仍有 $`\mathrm{SL}_2(\mathbb F_7)`$，因为原像中产生该群的 7 阶幺幂元仍可由 $`G_F`$ 提升。具体地，$`G_F`$ 的像是正规子群，商群阶整除 6。已有半稳定、扭点和原坏处的阶数及尖点条件保持。几何核条件按基变换保持。这里使用的是 [IUT I 定义 3.1](https://www.kurims.kyoto-u.ac.jp/~motizuki/Inter-universal%20Teichmuller%20Theory%20I.pdf#page=61) 的范围，未附加 IV 定理 1.10 对 $`F`$ 的特定生成要求。

Hensel 引理给出 $`K_1\simeq\mathbb Q_p(\sqrt p)`$，$`K_2\simeq\mathbb Q_p(\sqrt[3]p)`$。所有共轭的相应单位因子也可剥去，六次单位根在 $`\mathbb Q_p`$ 内。所以 $`K`$ 的正规闭包在 $`p`$ 的完备化包含于 $`\mathbb Q_p(p^{1/6})`$，后者全分歧。因而原文要求的每个剩余次数确为 1。

同一缺陷也能在两个张量因子的层出现。四个有序元组的相对次数乘积为 $`4,6,6,9`$，权重为各自倒数再乘 $`1/4`$。清分母 $`144`$ 后得 $`9,6,6,4`$。每个元组中的各域分量剩余次数为 1。在第一元组用一个域因子上的紧正测集把体积比做成 $`p^{-1/9}`$，其余取最大整环，包仍为全体整环。用第一元组减一阶、最后元组加两阶得到同对数体积的格，因 $`9-2\cdot4=1`$。非负次数无法凑成 1。

### 2.3　可以如何修正

若 $`P`$ 为**紧开直积**，在剩余次数为 1 的假定下，原结论可证。对第 $`i`$ 个直和项，取 $`P_i`$ 相对该项包的 Haar 体积 $`r_i\le1`$。每个 $`r_i`$ 都是非负整数除以 $`p`$ 的幂。正有理权重清分母为正整数 $`c_i`$。因存在等体积子模 $`Q`$，$`\prod r_i^{c_i}`$ 必为 $`p`$ 的整数次幂。任一非 $`p`$ 素因子若出现在一个分子中，无法被消去。故 $`r_i=p^{-a_i}`$，$`a_i\in\mathbb Z_{\ge0}`$。在各项任选一个域分量，把包缩小 $`a_i`$ 阶即可。

一般情形下，若对数体积相对整个包的亏损按同一分母、同一 $`\log p`$ 单位折算为 $`n`$，则 $`Q`$ 的存在只保证 $`n\in\sum_i c_i\mathbb Z`$，而等体积**子包**的存在当且仅当 $`n\in\sum_i c_i\mathbb Z_{\ge0}`$。上例利用了这两者的差异。

## 3　对推论 3.12 的影响

[第 134–135 页 (Ob5)–(Ob6)](https://www.kurims.kyoto-u.ac.jp/~motizuki/Inter-universal%20Teichmuller%20Theory%20III.pdf#page=134) 及 [第 183–184 页 (xi-d)–(xi-f)](https://www.kurims.kyoto-u.ac.jp/~motizuki/Inter-universal%20Teichmuller%20Theory%20III.pdf#page=183) 涉及不同强度的断言。

- 如果只要求对数体积不小于 $`\mu_{\log}(P)`$，则 $`\varphi(P)`$ 自身永远合格，故 $`H_{\Phi(P)}=\varphi(P)`$ 没有上述问题。
- 假设各满包在几乎所有有理素数处对数体积为零，若只要求有一个**总**对数体积相等的全局子包，有限处先取满包，在一个无穷处连续调整半径即可。这与局部逐项等体积不同。该方法不能自动保证额外的标记、胶合或算法相容性。
- 因此不能把 (Ξ3) 例子中的错误等式或 (Ξnon1) 的失败直接传递到推论 3.12。还要证明，指定 q-pilot 的数值确实进入由实际 Θ 候选产生的全局范围。以上两例没有使用这一待证结论。

## 4　全局断言 (Ξ2) 存在更强的障碍

### 4.1　数学命题与读法

[第 117 页命题 3.9(iii)](https://www.kurims.kyoto-u.ac.jp/~motizuki/Inter-universal%20Teichmuller%20Theory%20III.pdf#page=117) 定义全局可取的区域族时，只对几乎所有有理素数 $`p`$ 要求当地的对数体积为零。这个条件作用于一个 $`p`$ 下**合在一起的数值**，并没有规定该 $`p`$ 下每个分量的值分别是零。

[第 128 页 (Ξ2)](https://www.kurims.kyoto-u.ac.jp/~motizuki/Inter-universal%20Teichmuller%20Theory%20III.pdf#page=128) 用“如命题 3.9(iii)”说明全局类，未展开写出定义。这里将全局等体积子包解释为 $`H=(H_v)`$ 满足

1. 每处 $`H_v`$ 是当地的包且 $`H_v\subseteq\varphi(P_v)`$。
2. $`H`$ 属于全局可取类，从而 $`H_p`$ 对几乎所有 $`p`$ 对数体积为零。
3. $`\sum_v\mu_{\log}(H_v)=\sum_v\mu_{\log}(P_v)`$。

若输入只需属于第 117 页的类，下面的反例连 1、2 都不能同时做到。若预先假设 $`\varphi(P)`$ 也属于全局可取类，或只讨论逐处分量几乎处处是标准整结构的对象，则反例排除，第三节的修正成立。这两种读法须区分。

### 4.2　全局反例的核心

令 $`k`$ 为五次模域，取初始数据使得存在无穷多个有理素数 $`p`$ 在 $`k`$ 的分解型为 $`(2,3)`$，在 $`K`$ 的正规闭包中不分歧，且 $`K/k`$ 在上述两处完全分裂。下小节给出构造。令 $`a=|A|\ge1`$。两个选中完备域分别是 $`\mathbb Q_p`$ 的 2、3 次无分歧扩张。因此全部 $`a`$ 重张量的简单域因子都是 2、3 或 6 次无分歧扩张，且 2 和 3 都出现。理由是无分歧域张量的简单因子对应合成，次数为最小公倍数，重复次数由总维数决定。各 $`[K_v:k_u]=1`$，所以第 94 页给出的每个域因子的对数 Haar 体积系数均为 $`1/5^a`$。

选一个 2 次因子和一个 3 次因子，整数环记为 $`O_2,O_3`$。令 $`D\subset O_2`$ 为剩余域中 $`\mathbb F_p\subset\mathbb F_{p^2}`$ 的原像，是含 1、指数为 $`p`$ 的紧开加法格。只在所选两因子取
```math
 P_p=pD\times p^{-1}O_3,\qquad
 \varphi(P_p)=pO_2\times p^{-1}O_3 ,
```
其余所有因子取整环。于是
```math
 \mu_{\log}(P_p)=(-2-1+3)\frac{\log p}{5^a}=0,\qquad
 \mu_{\log}(\varphi(P_p))=\frac{\log p}{5^a}.
```
在无穷多个上述 $`p`$ 同时这样取，在其余处取标准整结构和标准无穷位单位盘。由定义 $`P`$ 是全局可取的直积区域，且每个有限处都是紧开加法格。可是每个 $`H_p\subseteq\varphi(P_p)`$ 只能有
```math
 \mu_{\log}(H_p)=(1-2r-3s-6t)\frac{\log p}{5^a},\qquad r,s,t\in\mathbb Z_{\ge0}.
```
无一为零。即使把命题 3.9(iii) 的条件放宽到按素数求普通收敛的级数，上式的绝对值也至少为 $`(\log p)/5^a`$，通项不趋零。无穷位的有限半径调整不能克服这个障碍。若同样定义全局 $`\Phi`$ 也要求进入第 117 页的类，则这个例子连这样的 $`\Phi`$ 都为空。

### 4.3　可实现的五次模域

以下安排同时适用所有固定有限非空的 $`A`$。令
```math
 g_0(X)=X^5-X-1,\quad E_\lambda:y^2=x(x-1)(x-\lambda).
```
选有理素数 $`q>409`$ 在 $`\mathbb Q(i,E_{12}[105])`$ 中完全分裂。可取这样的素数由 Chebotarev 定理保证。用中国剩余定理取首一整系数五次多项式 $`g`$，它在模 $`3\cdot17\cdot409^2`$ 下与 $`g_0`$ 一致，模 $`q`$ 下为一个不可约二次式与一个不可约三次式之积。模 3 下 $`g_0`$ 与 $`X^9-X`$ 的最大公因式为 1，故无一次或二次因子，五次式遂不可约。

写 $`k=\mathbb Q(\theta)`$，$`g(\theta)=0`$，取整数 $`A_0,B_0`$ 使
```math
 (A_0,B_0)\equiv(6,1)\pmod{17\cdot409^2},\qquad
 (A_0,B_0)\equiv(12,0)\pmod q,\qquad \lambda=A_0+B_0\theta .
```
令 $`E=E_\lambda,\ F=k(i,E[15]),\ K=F(E[7])`$。有下列核查。

- $`g_0(-6)=-7771=-19\cdot409`$，$`g'_0(-6)=6479`$ 不被 409 整除。故在 409 上有且仅有一个素点满足 $`v(\lambda)>0`$，在那里 $`v(\lambda)=1`$。$`g_0(-5)=-3121`$ 不被 409 整除，故其余各处 $`\lambda`$、$`1-\lambda`$ 均为单位。因而 $`J=256(1-\lambda+\lambda^2)^3/(\lambda^2(1-\lambda)^2)`$ 在 409 上只有一个二阶极点，且 $`J\notin\mathbb Q`$。五次次数为素数，故 $`\mathbb Q(J)=k`$。
- $`g_0(6)=7769=17\cdot457`$，导数模 17 非零。选 $`\theta\equiv6\bmod17`$ 的一次素点，则 $`\lambda\equiv12`$。如 MIXED.md 第三节，迹为 6，Frobenius 判别式模 7 为非平方。以 409 处的非平凡幺幂元和其共轭得到 $`\mathrm{SL}_2(\mathbb F_7)`$，限制到 $`F`$ 后仍包含此群，因为 $`[F:k]\mid2\cdot48\cdot480`$。$`F/k`$ 为 Galois，已含所需扭点和 $`\sqrt{-1}`$，半稳定性、几何核和尖点按该节同一论证。409 处原阶为 2，基变换到 $`F`$ 后的阶与 7 互素。[I 定义 3.1](https://www.kurims.kyoto-u.ac.jp/~motizuki/Inter-universal%20Teichmuller%20Theory%20I.pdf#page=61) 允许只指定这个模域坏位，并不要求所有坏位都被选中。
- 在 $`q`$ 上 $`k`$ 的两个完备域为 2、3 次无分歧扩张。$`\lambda\equiv12`$，有好约化。因 $`q`$ 在上述固定扭点域完全分裂，$`\sqrt{-1}`$ 与所有 105 阶扭点已在约化的 $`\mathbb F_q`$ 上有理。由素于剩余特征的有限 étale 扭点提升，$`K/k`$ 在两处都完全分裂。其正规闭包在 $`q`$ 不分歧，因为所有共轭的局部域均不分歧。对该正规闭包取与 $`q`$ 相同的 Frobenius 共轭类，Chebotarev 定理给出无穷多个同型的 $`p`$。具体地，Frobenius 对 $`k`$ 和 $`K`$ 的嵌入集合的置换连同两者间的限制映射一并共轭，故两层的分解及相对次数都保持。

### 4.4　与原推论的距离

[第 145–146 页注记 3.9.7(i)](https://www.kurims.kyoto-u.ac.jp/~motizuki/Inter-universal%20Teichmuller%20Theory%20III.pdf#page=146) 给出几乎处处取标准格的**充分**条件。对实际输出，[第 131 页 (Ob1)](https://www.kurims.kyoto-u.ac.jp/~motizuki/Inter-universal%20Teichmuller%20Theory%20III.pdf#page=131) 把候选放在张量对数壳内。在几乎处处这些壳等于整结构时，若当地原区域的对数体积为零，则其包也必为零，因为它夹在原区域与整结构之间。这里的例子在无穷多个 $`p`$ 含有负赋值的分量，正好不具有该性质。这是对 (Ξ2) 量词的检验，不构成对实际输出的反例。
