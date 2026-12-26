# 提前取全纯包能改变多少

## 1　先核对顺序

[III 第 173–175 页](https://www.kurims.kyoto-u.ac.jp/~motizuki/Inter-universal%20Teichmuller%20Theory%20III.pdf#page=173) 先取允许像的并，再取全纯包。这里的包 $`H`$ 指固定全纯整结构后，各域分量上最小的直积分式理想。[III 注记 3.9.5(i)、(vi)、(vii) 的 Ob5，第 127、130、134 页](https://www.kurims.kyoto-u.ac.jp/~motizuki/Inter-universal%20Teichmuller%20Theory%20III.pdf#page=127) 谈的是算法输出的共同包。[第 138–139 页 Ob9-1](https://www.kurims.kyoto-u.ac.jp/~motizuki/Inter-universal%20Teichmuller%20Theory%20III.pdf#page=138) 说明取包再转成行列式之后，任意次竖向平移等歧义只成为取粗不变量时的相容性条件。[第 182–184 页 (xi-c) 至 (xi-f)](https://www.kurims.kyoto-u.ac.jp/~motizuki/Inter-universal%20Teichmuller%20Theory%20III.pdf#page=182) 使用这个次序。

最值得反向检查的是[作者长文第 149–153 页 (Stp3) 至 (Stp7)](https://www.kurims.kyoto-u.ac.jp/~motizuki/Essential%20Logical%20Structure%20of%20Inter-universal%20Teichmuller%20Theory.pdf#page=149)。作者确实把上一个输出用作下一个输入。但此时已经取包、作近似、取行列式，接回的是有标记的 prime-strip。第 152 页特别排除了从该形式粘合直接得到中间区域的非平凡集合关系。[另见讲义第 19–20、35、38 页](https://www.kurims.kyoto-u.ac.jp/~motizuki/On%20the%20Essential%20Logical%20Structure%20of%20IUT%20I,%20II,%20III,%20IV,%20V.pdf#page=19)。

因此本篇分析的额外操作需要独立提出。它要求把已经取包所增加的每个元素，作为**原张量空间**中新允许的输入，再施加一次不确定性，最后再取一次相同整结构的包。若把环结构也沿 $`g`$ 一同搬运，则新包算子为 $`H_g=gHg^{-1}`$，恒有 $`H_g(gX)=gH(X)`$。下文的扩张专指固定整结构。

## 2　精确的单次与迭代公式

采用 [SCOPE.md §2](SCOPE.md) 的坏位记号。设 $`k/\mathbb Q_p`$ 有限正规，$`2\le e\le p-2`$，$`d=1-1/e`$，$`v_p(p)=1`$，$`O=O_k`$，$`\pi`$ 为一致化元。置
```math
 I=\pi^{1-e}O,\quad M=I^{\otimes n},\quad V=k^{\otimes n},\quad
 R^\nu=\text{极大整环},\quad c=nd,\quad n\ge2.
```
有理和整张量分别在 $`\mathbb Q_p`$ 和 $`\mathbb Z_p`$ 上取。$`p^a R^\nu`$ 对 $`a\in e^{-1}\mathbb Z`$ 表示各分量赋值至少 $`a`$ 的直积。$`\theta`$ 在一个槽上乘，$`v_p(\theta)=a`$。令 $`\Gamma`$ 是保持格 $`M`$ 的线性群，$`F(X)=H(\bigcup_{g\in\Gamma}gX)`$。

只需 $`\Gamma`$ 含一个同步代表 $`\alpha^{\otimes n}`$，其中 $`\alpha(I)=I`$ 且存在 $`z\in O`$ 使 $`v_p(\alpha z)=-d`$。例如可在 $`I`$ 上任选将本原向量 $`1`$ 送到 $`\pi^{1-e}`$ 的基变换。若要求保迹，在 [RAW.zh-CN.md](RAW.zh-CN.md) 的 $`P,R`$ 两处还可以取
```math
 \alpha x=x+\frac{\operatorname{Tr}(x)}{[k:\mathbb Q_p]}\pi^{1-e}.
```
两地 $`p\nmid [k:\mathbb Q_p]`$，可选 $`\pi^e=p`$，见 [RAMIFIED.md §6](RAMIFIED.md)。$`\pi^{1-e}`$ 的迹为零，$`\operatorname{Tr}(I)\subseteq\mathbb Z_p`$，故这确为保格的剪切，作用于 1 达到所需赋值。要用实际绝对群的自同构，也可只取 [GALOIS.md §2](GALOIS.md) 中偶数次情形的存在性论证。此处 $`e`$ 为偶数。原文固定标号的全多同构中选择局部代表的依据见 [I 第 33–34、96、119–120 页](https://www.kurims.kyoto-u.ac.jp/~motizuki/Inter-universal%20Teichmuller%20Theory%20I.pdf#page=33) 和 [III 第 97–99、153–154 页](https://www.kurims.kyoto-u.ac.jp/~motizuki/Inter-universal%20Teichmuller%20Theory%20III.pdf#page=97)。下列条件性计算无需预设这些代表在所有中间步骤都获准使用。

有
```math
 \begin{aligned}
 F(\theta M)&=p^{\lfloor a\rfloor-c}R^\nu,\\
 F(p^a R^\nu)&=p^{\lceil a\rceil-c}R^\nu,\\
 F(H(\theta M))=F(\theta H(M))&=p^{\lceil a-c\rceil-c}R^\nu .
 \end{aligned}\tag{1}
```
证明如下。第一式除以 $`p^{\lfloor a\rfloor}`$ 后，初始区域夹在 $`O^{\otimes n}`$ 和 $`M`$ 之间。第二式除以 $`p^{\lceil a\rceil}`$ 后，区域夹在 $`R^\nu`$ 与 $`p^{-d}R^\nu`$ 之间。后者是 $`R^\nu`$ 的迹对偶，包含在 $`O^{\otimes n}`$ 的迹对偶 $`M`$ 中。两次都能用 $`z^{\otimes n}`$，使变换后的每个分量同时达到最低赋值 $`-c`$。又 $`H(M)=p^{-c}R^\nu`$，第三式得证。

所以提前一次多放大 **$`\lfloor c-\{a\}\rfloor`$ 个整 $`p`$ 层**，每层归一化对数体积为 $`\log p`$。$`n\ge3`$ 时必严格，$`n=2`$ 时仅 $`\{a\}=1-1/e`$ 例外。若初始仅为 $`O^{\otimes n}`$ 的子集，先取一次包仍在 $`R^\nu`$ 内，这由 [SCOPE.md](SCOPE.md) 的第二起点覆盖。必须区分整环和完整对数壳。

继续反复施加 $`F`$ 而不重新乘入 $`\theta`$，有
```math
 F^r(\theta M)=p^{\lfloor a\rfloor-c-(r-1)\lfloor c\rfloor}R^\nu,\quad r\ge1 .
```
因 $`\lfloor c\rfloor\ge1`$，所有轮次之并为全 $`V`$。所以若采用这种无次数限制的规则，[III 第 175 页](https://www.kurims.kyoto-u.ac.jp/~motizuki/Inter-universal%20Teichmuller%20Theory%20III.pdf#page=175) 的相对紧性就会失败。若每一步还另乘 $`\theta`$，递推式会改变，不能引用这个结论。

### 在 B 的 $`P`$ 处只提前一次

取 $`j=3000000000,\ n=j+1,\ \ell=6000000001,\ e=12\ell`$，则 $`a=25j^2/(2\ell)`$。此时 $`\lfloor a\rfloor=18749999996`$。写 $`j=(\ell-1)/2`$，有 $`\{a\}=7/8+25/(8\ell)`$ 且 $`n/e<1/8-25/(8\ell)`$。于是上述层数为 $`3000000000`$。原 [IV 第 28 页](https://www.kurims.kyoto-u.ac.jp/~motizuki/Inter-universal%20Teichmuller%20Theory%20IV.pdf#page=28) 的宽松坏位上界比 (1) 第一式多出的量只有 $`(1-\{a\})\log p`$。提前一次虽然增加体积，已不满足这一局部上界。


## 3　无需取到极值的充要判据

设 $`g=\bigotimes_i A_i`$，各 $`A_i`$ 保持 $`I`$。这一节使用整数阶 $`v=e v_p`$，记 $`P_t=\pi^t R^\nu`$，定义
```math
 \delta_i(r)=r-\min_{x\in\pi^rO}v(A_i x),\qquad
 D(t)=\max_{\sum r_i\equiv t\bmod e}\sum_i\delta_i(r_i).
```
因各 $`A_i`$ 保持某个满格，其行列式为单位，故不可能把 $`\pi^rO`$ 送入严格更小的理想，这给出 $`\delta_i(r)\ge0`$。它以 $`e`$ 为周期，因为 $`A_i`$ 与乘 $`p`$ 交换。所有极值在有限集合上计算。

**公式。** $`H(gP_t)=P_{t-D(t)}`$。

**证明。** 本节的驯分歧假设下可以取 $`\pi^e=pu`$，其中 $`u`$ 在最大非分歧子域中为单位。这可通过把任一一致化元的 $`e`$ 次幂除以 $`p`$ 后去掉 Teichmüller 单位，再对剩下的主单位开 $`e`$ 次根得到。取该非分歧子域的整基 $`b_h`$ 及其整迹对偶基 $`b_h^\vee`$。则 $`\{b_h\pi^r:0\le r<e\}`$ 的迹对偶基为 $`\{b_h^\vee\pi^{-r}/e\}`$。因 $`p\nmid e`$，对 $`P_t`$ 的元素用张量基展开时，带指数 $`(r_i)`$ 的系数为该元素与相应对偶向量之积的迹，整数阶至少 $`t-\sum r_i`$。故每项可写成总整数阶至少 $`t`$ 的纯张量，反向包含也成立。

在 $`D(t)`$ 中可把条件改为 $`\sum r_i=t`$。要估计总阶大于 $`t`$ 的输入，把各槽的下界适当调低，使和恰为 $`t`$ 即可。于是 $`gP_t`$ 各分量的阶至少 $`t-D(t)`$。反过来，取一组实现最大值的 $`r_i`$，在每槽取一个实现最小值的向量，所得纯张量在每个分量都达到此界。证毕。

若有一槽不保持某个 $`\pi^rO`$，另一槽可调总阶模 $`e`$ 的余数，故每个 $`t`$ 都有 $`D(t)\ge1`$。从任何包含满格的输入反复施同一个 $`g`$ 再取包，所得各轮之并为全 $`V`$。若各槽保持每一个理想，则每一个 $`P_t`$ 均被保持，任何有界的起点都始终有共同上界。这两个结论不需各槽取自同构的选择互相独立。

更一般地，在有限维局部域直积上固定分量整环，令 $`\Gamma`$ 为任意线性群。对满的分式理想起点，反复作用 $`H\Gamma`$ 有界，当且仅当存在 $`\Gamma`$ 不变的满分式理想。因为恒等在 $`\Gamma`$ 中，若有界则递增的包只能在两个满格之间走有限步。稳定的包由群及其逆元保持。反过来用不变理想的某个整数 $`p`$ 次幂缩放控制起点即可。该判据也适用于野分歧。

## 4　文献中的两个不同输入

在 LANA 的 [Concrete/ThetaRegion.lean](https://github.com/lana-agents/iut/blob/f1d9708eefeb26de1c79638a944c658bce1b605a/Iut/Concrete/ThetaRegion.lean) 中，具体的有限处区域把 $`\theta`$ 作用在 $`M`$ 上，然后作分槽保格作用。这个读法属于 (1) 第一式。[Wall/Ind3.lean](https://github.com/lana-agents/iut/blob/f1d9708eefeb26de1c79638a944c658bce1b605a/Iut/Wall/Ind3.lean) 另建了所有 $`S\subset H(M)`$ 的选择，文档注明对早先报告有改动。[Wall/EtaAlg.lean](https://github.com/lana-agents/iut/blob/f1d9708eefeb26de1c79638a944c658bce1b605a/Iut/Wall/EtaAlg.lean) 对输出还另要求实现条件 T3。选择输入较大本身并未授权把 (1) 第三式的所有结果都当作允许输出。第 2 节给出为何在这一点上不能替换具体集合。

这篇计算只检验次序。它没有把任意中间取包归给作者，也没有从反复迭代的非紧性推断原推论失效。
