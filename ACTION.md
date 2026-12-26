# 原生乘法作用、加权对角与取包以后的差额

以下只用同一组初始数据和一条固定的 Θ-link。前四节计算的系数来自原来的第一幂 Θ 函数。后几节检验对原文的若干修补方式，所构造的逻辑检验不作为原推论的数值反例。

## 1　两次读数的确切关系

记 $`m=(\ell-1)/2`$，$`Q=-|\log q|<0`$，$`B=-|\log\Theta|`$ 为原推论中的两个量。记 $`\eta`$ 为未经取并与取包的 Θ 乘法作用的平均对数体积位移。特别注意 $`\eta`$ 与 $`B`$ 的区别。

[II 推论 4.5(v) 与注记 4.5.4](https://www.kurims.kyoto-u.ac.jp/~motizuki/Inter-universal%20Teichmuller%20Theory%20II.pdf#page=133) 对实化的除子及有理函数幺半群明写出平方加权对角。参看 [II 第 145 页注记 4.7.3(iii)](https://www.kurims.kyoto-u.ac.jp/~motizuki/Inter-universal%20Teichmuller%20Theory%20II.pdf#page=145)、[第 152 页注记 4.8.1](https://www.kurims.kyoto-u.ac.jp/~motizuki/Inter-universal%20Teichmuller%20Theory%20II.pdf#page=152)、[第 158–159 页推论 4.10(i)、(ii)](https://www.kurims.kyoto-u.ac.jp/~motizuki/Inter-universal%20Teichmuller%20Theory%20II.pdf#page=158) 以及 [III 命题 3.7(v) 和定义 3.8(i)](https://www.kurims.kyoto-u.ac.jp/~motizuki/Inter-universal%20Teichmuller%20Theory%20III.pdf#page=111)。在有序实 Picard 群的坐标中，将同一个除子类以其普通次数 $`x`$ 记，两个对角分别为
```math
 D_q(x)=(x,\ldots,x),\qquad D_\Theta(x)=(j^2x)_{1\le j\le m}.
```
取原文规定的等权平均 $`a(y)=m^{-1}\sum_j y_j`$，有
```math
 aD_q=\mathrm{id},\quad aD_\Theta=c\,\mathrm{id},\quad
 c=\frac1m\sum_{j=1}^m j^2=\frac{\ell(\ell+1)}{12}>1 .
 \tag{1}
```
这也可在单独一柱直接验证。由 [III 定理 3.11(i)(a)、(b)、(ii)](https://www.kurims.kyoto-u.ac.jp/~motizuki/Inter-universal%20Teichmuller%20Theory%20III.pdf#page=153)，分裂幺半群作为子集并带乘法作用出现。取坏位的除扭生成元，在第 $`j`$ 个张量包的指定因子作用 $`\theta_{j,u}`$。用 HEIGHT.md 的记号，其赋值为 $`j^2 q_u/(2\ell)`$。其余位为单位。在 $`\mathbb Q_p`$ 向量空间 $`V=\bigotimes_{i=0}^j K_i`$，这项乘法为 $`T`$。对任意 Haar 正测度的紧开集 $`P`$，
```math
 \frac{\log\mu(TP)-\log\mu(P)}{[V:\mathbb Q_p]}
 =\frac{\log|\det_{\mathbb Q_p} T|_p}{\dim_{\mathbb Q_p}V}
 =-\nu_p(\theta_{j,u})\log p .
 \tag{2}
```
这里 $`[V:\mathbb Q_p]`$ 表示维数。第二个等号由单因子上的行列式等于域范数，其余张量因子只贡献重复次数得到。在直积域上结论相同。按 [III 注记 3.1.1、命题 3.9 和注记 3.9.3](https://www.kurims.kyoto-u.ac.jp/~motizuki/Inter-universal%20Teichmuller%20Theory%20III.pdf#page=115) 的权重，先取其余位置的总和 1，再按指定位置的局部次数取均值，最后等权平均，得到
```math
 \boxed{\eta=cQ.}\tag{3}
```
这里用普通第一幂 Θ 作用，没有用 [III 第 185 页 (xi-h)](https://www.kurims.kyoto-u.ac.jp/~motizuki/Inter-universal%20Teichmuller%20Theory%20III.pdf#page=185) 排除的第 $`N`$ 幂 Θ 函数。也未用恒等的局部坐标运输来取代作者的水平胶合。

## 2　哪些操作保留 (3)

一个线性变换 $`T`$ 的位移在变换为 $`gTg^{-1}`$ 后不变，不要求 $`g`$ 为环同构。因而更改同一个作用的加性标识不影响 (2)。置换等权的位置，或同步重标记带权的各直和因子，亦保留总和。单位根不影响位移。只要仍考察同一个乘子在一对区域 $`(P,TP)`$ 上的作用，换任意不同的允许输入区域也不影响 (2)。[III 第 155–156 页](https://www.kurims.kyoto-u.ac.jp/~motizuki/Inter-universal%20Teichmuller%20Theory%20III.pdf#page=155) 分开叙述乘子的 Kummer 相容性、壳的上半相容性及竖方向的体积相容性。

这说明若要让 q、Θ 两个**带有原生乘法作用**的系统在取平均后通过保体积的线性共轭相同，将直接违反 $`cQ< Q`$。但第 154–155 页的水平置换送一柱的 Θ 表示到另一柱的 Θ 表示，第 156–159 页的相容并未明说给出 Θ 作用与 q 作用之间的这种线性共轭。且在把一族输出只保留为它们共同的包之后，原来的成对区域已经丢失。不能把 (3) 用成 $`B=cQ`$。

进一步，给平凡整结构记对数体积零。按 (Ob3) 清除公共分母时，输入与输出读数同乘某个正整数 $`M`$，并按参考结构层的行列式校正。因而 $`M\eta/(MQ)=c`$。改变 $`M`$ 不会令这个比值变成 1。若直接改成 $`a'(y)=m^{-1}\sum_j y_j/j^2`$，则 $`a'D_\Theta=\mathrm{id}`$，但 $`a'D_q\ne\mathrm{id}`$；更一般地，正权重和为 1 时，$`j>1`$ 的总权重只要非零，其平方加权均值就大于 1。参看 [III 第 120 页](https://www.kurims.kyoto-u.ac.jp/~motizuki/Inter-universal%20Teichmuller%20Theory%20III.pdf#page=120)。

## 3　把问题化成同一柱的一个量

在第 1 柱，令 $`\mathcal H`$ 为 [III 第 174–175 页](https://www.kurims.kyoto-u.ac.jp/~motizuki/Inter-universal%20Teichmuller%20Theory%20III.pdf#page=174) 的最终全纯包，$`T`$ 为该柱的原生第一幂 Θ 乘法作用。取
```math
 \mathcal M=T^{-1}\mathcal H,\qquad \Delta=\mu_{\log}(\mathcal M).
```
这是在同一个已知向量空间中对给定集合取逆像，无须假设 $`\mathcal M`$ 本身是某个允许输出。按 (2) 加权得
```math
 \Delta=B-cQ,\qquad
 \boxed{Q\le B\quad\Longleftrightarrow\quad\Delta\ge(c-1)|Q|.}
 \tag{4}
```
若原生生成元在包的各域分量中，则 $`\mathcal M`$ 包含各分量的环整结构，故 $`\Delta\ge0`$。式 (4) 给出了仍待控制的量。例如 $`\ell=11`$ 时 $`c=11`$，需要至少 $`10|Q|`$ 的增量。只用第一标号有 $`j^2=1`$，确实给出一个等于 q 读数的分量。它没有控制原文规定的平均值。

另一个等价的几何说法是，若记 $`B_j`$ 为分标号的最终上端点，$`B=m^{-1}\sum B_j`$，则平方加权对角的元素落在 $`\prod_j(-\infty,B_j]`$ 内当且仅当 $`x\le\min_j B_j/j^2`$。保留所有原始值只说明 $`Q`$ 满足这一条。原目标使用 $`x\le m^{-1}\sum B_j`$。这两个区间一般不同。此处的判据在实化次数层，若要求每一代表理想直接包含则还要更强。

## 4　固定一条胶合的商检验

记 $`C_b=\mathbb R/(-\infty,b]`$，投影 $`\pi_b`$。这是 [III 第 129–130 页注记 3.9.5(v)、(vi) 和第 134 页 (Ob5)](https://www.kurims.kyoto-u.ac.jp/~motizuki/Inter-universal%20Teichmuller%20Theory%20III.pdf#page=129) 的集合商在实数上的实例。只需讨论 $`\eta\le B<0`$。对同一条固定胶合，分别用两侧的普通平均读数作坐标，送 $`\eta`$ 到 $`Q`$ 的有序群同构为 $`g(x)=x/c`$，这是由一对非零标记唯一确定的。以下不改变它。

- $`g:C_\eta\to C_Q`$ 总能诱导同构，因为它恰好送一个被压平的下段到另一个被压平的下段。
- $`g:C_\eta\to C_B`$ 诱导映射，当且仅当 $`Q\le B`$。若 $`Q>B`$，原来被识别的 $`\eta`$ 和充分小的数在目标的像有别。反向由单调性即得。
- $`g:C_B\to C_B`$ 甚至不能下降，因为 $`g(B)>B`$。反向 $`g^{-1}`$ 可以下降，但还会压平 $`(B,B/c]`$，不是同构。

这将“同一条固定胶合”和“在某个指定的商上下降”精确区分。用作者 [ESS 第 154–156 页 (FxGl)、(NoCmpIss)、(Englf)](https://www.kurims.kyoto-u.ac.jp/~motizuki/Essential%20Logical%20Structure%20of%20Inter-universal%20Teichmuller%20Theory.pdf#page=154) 的说法，这里并没有额外提出两条抽象胶合之间的相容问题。要说明左端逐次允许更多可能性之后确实覆盖右端，仍要证明第二条的数值条件。


## 5　什么意义下的相容才足够

将 $`\lambda<0`$ 的平移记为 $`T_\lambda[x]=[x+\lambda]`$。在 $`C_B`$ 上此映射有定义，因为它把被压平的下段送入自身。由于 $`\eta< Q`$，逐项可验
```math
 T_\eta[x]=T_Q[x]\quad\Longleftrightarrow\quad x+Q\le B .
```
故在全部输入上要求相等必假。在零点要求相等，或在所有非正输入上要求相等，分别等价于 $`Q\le B`$。更一般地，若在原关系上添加 $`x+\eta\sim x+Q`$ 对所有 $`x\le a`$ 成立，生成的最小等价关系恰为压平 $`(-\infty,\max(B,a+Q)]`$。令 $`d=Q-\eta>0`$，每个 $`t\le a+Q`$ 可沿 $`t\sim t-d\sim\cdots`$ 到达原来压平的部分，反方向由每个新增关系的两端都属于新下段即可。取 $`a=0`$ 可见补进这种相容性所需的最小端点正是 $`\max(B,Q)`$。强行加入它也可能改变原上界。

即使改用保序满射 $`h:C_B\to C_B`$，要求 $`h(*)=*`$、$`h([0])=[0]`$ 以及 $`hT_\eta=T_Q h`$，仍以 $`Q\le B`$ 为充要条件。这里 $`*`$ 是商的底点。代入零点得必要性。充分性在 $`[B,B-\eta]`$ 上取经过 $`(B,B),(0,0),(B-\eta,B-Q)`$ 的分段线性保序映射，约定重合的节点只取一次。若 $`B=\eta`$ 则 $`Q\le B`$ 已不可能，充分性不涉及这一端点。按 $`h(x-\eta)=h(x)-Q`$ 延拓到更大输入即可。若不固定 $`[0]`$，仿射变换 $`h(x)=B+(x-B)/c`$ 总能共轭，却不再固定乘整结构的初值。

## 6　竖方向实化半群能保存什么

[III 注记 3.9.4(i)、(iii)、(iv)，第 120–124 页](https://www.kurims.kyoto-u.ac.jp/~motizuki/Inter-universal%20Teichmuller%20Theory%20III.pdf#page=120) 以积分识别非负简单函数的类。对任意正测度紧集 $`H`$ 和正测度区域 $`A`$，函数
```math
 f=\frac{\mu(A)}{\mu(H)}\mathbf1_H
```
有支撑在 $`H`$ 的代表且在 $`\mathrm{Rss}`$ 中与 $`\mathbf1_A`$ 同类。因此仅证明某个类可在 $`H`$ 的 $`\mathrm{Rss}`$ 中表示，完全不能限制其质量。若进一步要求存在 $`0\le f\le1`$ 的代表，充要条件才是 $`\mu(A)\le\mu(H)`$。这提供了一个精确的潜在修补标准。

**原始竖向同构的实例。** 取奇素数 $`p`$ 和 $`k=\mathbb Q_p`$，以 $`\mu(\mathbb Z_p)=1`$ 归一加性 Haar 测度。$`S=1+p\mathbb Z_p`$ 上对数单射，$`\log S=p\mathbb Z_p=\log\mathbb Z_p^\times`$。原文第 123 页的保质量同构将 $`\mathbf1_{\mathbb Z_p^\times}`$ 的类送到 $`(p-1)\mathbf1_{p\mathbb Z_p}`$ 的类。后者没有支于 $`p\mathbb Z_p`$ 的示性函数代表，因为 $`1-1/p>1/p`$。一般 $`k`$ 由对数核的单位根数得到对应倍数。作者 [第 145 页注记 3.9.6](https://www.kurims.kyoto-u.ac.jp/~motizuki/Inter-universal%20Teichmuller%20Theory%20III.pdf#page=145) 也将集合意义的等体积条件限制在足够小的区域，故该检验不反驳原文保质量同构本身。

在正质量坐标中，$`C_B`$ 型商压平 $`(0,b]`$，其中 $`b>0`$。不能将它直接看成完整的 $`\mathrm{Rss}`$ 等变半群商。若要求缩放等变，把任意两点同时缩入 $`(0,b]`$ 后放回，就会识别所有正点。若只要求加法合同，取 $`0< u< v\le b`$，有 $`x\sim x+(v-u)`$ 对 $`x\ge u`$ 成立，逐步减去 $`v-u`$ 回到 $`(0,b]`$，仍然全被识别。此处检验的是一种加强解释，原文第 129 页说明采用集合商。

## 7　上半相容与固定乘子的次序

[III 第 104–106 页命题 3.5(ii)](https://www.kurims.kyoto-u.ac.jp/~motizuki/Inter-universal%20Teichmuller%20Theory%20III.pdf#page=104) 及 [ESS 第 101 页 (CnfInd3)](https://www.kurims.kyoto-u.ac.jp/~motizuki/Essential%20Logical%20Structure%20of%20Inter-universal%20Teichmuller%20Theory.pdf#page=101) 讨论对数壳与正幂理想的识别。取单因子壳 $`I`$，$`qO,q^{j^2}O\subseteq I`$。把 $`I`$ 识别为一点时，两理想确实具有相同像。固定原生乘子 $`\theta=q^{j^2}`$ 之后，直接得到的是在压平 $`\theta I`$ 的商中 $`\theta qO`$ 与 $`\theta q^{j^2}O`$ 的像相同。要进一步在这个商中识别 $`qO`$ 和 $`\theta O`$，因 $`\theta O\subseteq\theta I`$，还须有
```math
 q^{1-j^2}O\subseteq I .
```
这在 $`j>1`$、壳有界、$`q`$ 赋值充分大时失败。即使在完整张量上，GALOIS.md 第 4 节的 17 处计算也排除仅靠逐素数支配完成证明。该处服从 [IV 第 27–28 页](https://www.kurims.kyoto-u.ac.jp/~motizuki/Inter-universal%20Teichmuller%20Theory%20IV.pdf#page=27) 的上界。整体实化允许各处重分配，这个局部试验没有排除整体补偿。

## 8　第 183 页的措辞检验

[III 第 174 页](https://www.kurims.kyoto-u.ac.jp/~motizuki/Inter-universal%20Teichmuller%20Theory%20III.pdf#page=174) 分开定义了环境 $`\mathcal U^\mathbb Q`$、可能像的并 $`\mathcal U`$ 以及带横线的全纯包。逐字核对 [第 183 页](https://www.kurims.kyoto-u.ac.jp/~motizuki/Inter-universal%20Teichmuller%20Theory%20III.pdf#page=183) 后，(xi-d) 多次把 q 表示放在 $`\mathcal U^\mathbb Q`$ 上，最后一句提到组成 $`\mathcal U`$ 的壳。紧接着 (xi-e) 首句在这一处只写了无横线、无上标的 $`\mathcal U`$。这使下列区别必须明确。

1. 若把“在 $`\mathcal U`$ 上的表示”读成 q 的标准具体区域在每个分量都包含于这个并，便已得到比目标更强的结论。对 GALOIS.md 的例子，若采用标准局部 q 代表和作者自己在 IV 所用的逐素数估计，$`B_{17}\le-444\log(17)/11<-45\log(17)/11=Q_{17}`$，故这种读法不通。
2. 若指乘法作用保持某区域，这并不给出 q 作用于整结构所得的像包含在该区域。例如乘 $`p`$ 保持 $`p^N\mathbb Z_p`$，但 $`p\mathbb Z_p`$ 在 $`N>1`$ 时不包含于其中。
3. 若只是沿用上一段的环境空间，(xi-d) 证明了可比较，仍需 (4) 所示的增量。

本节不把这处印刷差别当作反证。[第 185–186 页 (xii)](https://www.kurims.kyoto-u.ac.jp/~motizuki/Inter-universal%20Teichmuller%20Theory%20III.pdf#page=185) 强调局部没有规范的平凡化，故第一种阅读不能代替全局问题。


## 9　将对角平移和单一固定胶合都保留的检验

[作者 ESS 第 113–116 页](https://www.kurims.kyoto-u.ac.jp/~motizuki/Essential%20Logical%20Structure%20of%20Inter-universal%20Teichmuller%20Theory.pdf#page=113) 将在固定环境中加入可能性和按同构忘记标号分开，参看 (ExtInd1)、(ExtInd2)。[第 151–155 页](https://www.kurims.kyoto-u.ac.jp/~motizuki/Essential%20Logical%20Structure%20of%20Inter-universal%20Teichmuller%20Theory.pdf#page=151) 的 (Stp7)、(Stp8) 同步所有从 $`(1,m)`$ 到 $`(1,m+1)`$ 的斜箭头，强调在 (FxGl) 固定一个输入和一条胶合，(Englf) 才是希望证明的包含。[第 162–164 页](https://www.kurims.kyoto-u.ac.jp/~motizuki/Essential%20Logical%20Structure%20of%20Inter-universal%20Teichmuller%20Theory.pdf#page=162) 的 (FrgInv)、(GluDt) 还要求从唯一胶合的抽象数据可以在不确定性内反演遗忘。

可以在有序 Picard 实线层单独检验这些**形式**性质。令 $`x<0`$，$`1< k< c`$，$`c`$ 是式 (1) 的实际倍数。所有 $`m\in\mathbb Z`$ 的竖箭头在实线上用恒等，斜箭头用
```math
 d_{s,m}(x)=s x,\qquad s\in[k,\infty).
```
对所有 $`m`$ 同时取一个 $`s`$。固定带标记有序群 $`(\mathbb R,cx)\to(\mathbb R,x)`$ 的唯一正线性同构 $`z\mapsto z/c`$。保留 $`s=c`$ 的原始分支，其他分支先用唯一同构 $`(\mathbb R,sx)\to(\mathbb R,cx)`$，再用这条固定胶合。在忘记具体次数坐标时，这些带标记对象之间的同构唯一，复合相容，整个分支群胚等价于一个点。选择原分支可反演这种遗忘到唯一同构。没有另选胶合。

此模型中所有竖方块都严格交换，对角平移等变。可能输出已为一个闭下段，取下包没有变化，并满足
```math
 D(x)=(-\infty,kx],\quad D(a x)=a D(x)\ (a>0),\quad
 \bigcup_{y\in D(x)}D(y)=(-\infty,k^2x]\subset D(x).
```
但 $`cx\in D(x)`$，而 $`x\notin D(x)`$。例如 $`\ell=11,\ x=-1,\ k=2`$ 时原分支为 $`-11`$，端点为 $`-2`$。如果要求斜箭头在忘掉标号后**作为次数坐标中的映射**与竖箭头相同到允许的不确定性，则必须证明 $`x\in D(x)`$，检验正好在这一处失败。每个分支是同构并不要求所有分支的逆映射也作为允许的**前向**输出。若能另证对逆向输出封闭，那将是实质加强。

这里的分支没有实现 IUT 的全部 Kummer 与幺半群条件。因此这一计算能排除从形式对称性本身推出包含的论证，不能判定实际输出。实际输入还须通过式 (4) 或别的定量判据检验。
