# 绝对 Galois 群的自同构在局部可以放大到哪一步

## 1　和固定群的单位自同构区分开来

GAP.md 末节讨论固定 $`G`$ 且与该群等变的单位自同构。在这里允许先改变 $`G`$ 的标识。取 $`K/\mathbb Q_p`$ 有限，$`p`$ 奇，$`d=ef`$，$`\pi`$ 为一致化元，$`O`$ 为整数环，$`G=G_K`$。令
```math
 L=(2p)^{-1}\log O^\times.
```
局部互反把 $`G`$ 的野惯性在交换化的像识别为主单位。模有限扭子再经 $`(2p)^{-1}\log`$ 即得 $`L`$。每个连续 $`\alpha\in\operatorname{Aut}(G)`$ 在 $`L`$ 上诱导一个 $`\mathbb Z_p`$ 线性自同构，仍记为 $`\alpha`$，经有理化作用于 $`K`$ 的加法群。内自同构作用平凡。

这个操作与 [IUT III 定理 3.11(i) (Ind1) 与 (Ind2)](https://www.kurims.kyoto-u.ac.jp/~motizuki/Inter-universal%20Teichmuller%20Theory%20III.pdf#page=154) 中的前一项有关。坏处的群范畴、各项同构和 procession 的定义见 [IUT I 第 33–34 页](https://www.kurims.kyoto-u.ac.jp/~motizuki/Inter-universal%20Teichmuller%20Theory%20I.pdf#page=34)、[例 3.2(i)](https://www.kurims.kyoto-u.ac.jp/~motizuki/Inter-universal%20Teichmuller%20Theory%20I.pdf#page=70)、[定义 4.10](https://www.kurims.kyoto-u.ac.jp/~motizuki/Inter-universal%20Teichmuller%20Theory%20I.pdf#page=119) 与 [命题 6.9(ii)](https://www.kurims.kyoto-u.ac.jp/~motizuki/Inter-universal%20Teichmuller%20Theory%20I.pdf#page=169)。群自同构对有限传递 $`G`$ 集取拉回给出局部范畴的自等价。固定标签的全体多同构中可用这些作为代表。各个代表未必对应不同的 procession 态射。壳的恢复见 [AbsTop III 命题 5.8](https://www.kurims.kyoto-u.ac.jp/~motizuki/Topics%20in%20Absolute%20Anabelian%20Geometry%20III.pdf#page=139)。以下定理针对实际局部群的作用，不预设每个代表组合在整个算法中独立可取，尤其不假设 (Ind3) 已经给出了任意缩放前的集合。

## 2　整环的像何时能达到全壳的最低赋值

**命题。** 设 $`e\le p-2`$。若 $`d`$ 偶，或 $`f\ge2`$，或 $`e=1`$，则
```math
 \sum_{\alpha\in\operatorname{Aut}(G)}\alpha(O)=L=\pi^{1-e}O .
 \tag{1}
```
因而存在同一组 $`\alpha,z`$，$`z\in O`$，使得 $`v_K(\alpha z)=1-e`$。

**证明。** 由 $`e<p-1`$ 得主单位的对数把主单位群同构到 $`\mathfrak m`$，且 $`\mu_p\not\subset K`$。$`e=1`$ 的结论直接成立。下设 $`e\ge2`$。使用 [Kondo 定理 1.1 和 1.3，第 8–11 页](https://arxiv.org/pdf/2512.09231#page=8) 中的 Jannsen–Wingberg 呈示与迹核描述，另见 [Hoshi 引理 1.3 与 2.3](https://www.kurims.kyoto-u.ac.jp/~yuichiro/rims1931revised.pdf#page=5)。将 $`x_i`$ 在 $`L`$ 中的像记为 $`y_i`$。$`y_0,\ldots,y_d`$ 给出格生成系，交换化在主单位的 pro-$`p`$ 部分仅给出形如 $`H y_0+p^s y_1=0`$ 的一条关系，其中 $`s\ge1`$。这是把呈示的 $`x_0`$ 关系交换化所得，$`\tau`$ 的 pro-$`p`$ 交换化为零，Frobenius 对应的自由生成元另列。这个商无 $`p`$ 扭子，所以 $`H`$ 必为单位，否则唯一关系不本原。故 $`y_1,\ldots,y_d`$ 是整基。迹的有理核为
```math
 \begin{cases}
 \langle y_1,y_3,\ldots,y_d\rangle_{\mathbb Q_p} &d\ \text{偶},\\
 \langle y_2,y_3,\ldots,y_d\rangle_{\mathbb Q_p} &d\ \text{奇}.
 \end{cases}
```
由于 $`K`$ 驯分歧，逆不同理想为 $`\pi^{1-e}O=L`$，故迹将 $`L`$ 送入 $`\mathbb Z_p`$。而 $`\operatorname{Tr}(O)=\mathbb Z_p`$，因为剩余域迹满且 $`e`$ 为单位。故对格模 $`p`$ 后，迹核仍为上述相同基向量的张成，记作 $`D`$。$`O`$ 的模 $`pL`$ 像含有非零迹向量。

在呈示中，尾部交换子对为偶数情形的 $`(x_3,x_4),\ldots,(x_{d-1},x_d)`$ 或奇数情形的 $`(x_2,x_3),\ldots,(x_{d-1},x_d)`$。采用 $`[a,b]=aba^{-1}b^{-1}`$。每一对可分别作 $`a\mapsto ab`$ 或 $`b\mapsto ba`$，其余不动。相邻两对 $`A,B`$ 可作 $`(A,B)\mapsto(B,C^{-1}AC)`$，$`C`$ 为第二对的交换子，共轭逐项施行。这些可逆代换保持交换子乘积和其余关系，也保持野惯性的 pro-$`p`$ 条件。不同交换子约定可先整体反演相关生成元。模 $`p`$ 后，对任一非零的尾部向量，取剪切前后之差，得到一个非零的单基向量倍数。同一对另一方向的剪切和对交换给出尾部全部基向量。

若 $`d`$ 奇，则 $`D`$ 正是这个尾部。由于 $`pL=\pi O`$，$`O/pL`$ 的维数为 $`f`$，只要 $`f\ge2`$，它与 $`D`$ 有非零交。轨道张成从而包含 $`D`$，再由非零迹向量得到 $`L/pL`$。

若 $`d`$ 偶，令 $`a=x_1,b=x_2`$。代换 $`b\mapsto ba`$ 仍保持呈示。由非零迹向量的 $`b`$ 系数非零，取一次差得到 $`y_1`$。若 $`d=2`$ 已足够。若 $`d\ge4`$，置 $`c=x_3,d'=x_4,t=ba^{-1}b^{-1}`$，作以下代换
```math
 a\mapsto a,\quad c\mapsto c'=tct^{-1},\quad
 b\mapsto c'b,\qquad d'\mapsto d't^{-1}.
```
直接相乘得 $`[a,c'b][c',d't^{-1}]=[a,b][c,d']`$。从新 $`c',b'`$ 先恢复 $`b`$ 再恢复 $`t,c,d'`$，可见可逆。该代换保留 $`x_1`$ 本身，故也保留 $`x_1^{p^s}`$。交换化后它令 $`y_2\mapsto y_2+y_3`$，$`y_4\mapsto y_4+y_1`$。对原非零迹向量取一次差并减去 $`y_1`$ 的倍数，就在轨道张成中得到 $`y_3`$。于是所有尾部基向量均在其中，故张满 $`L/pL`$。

由 Nakayama 引理得到 (1)。若所有元素都在 $`\pi L`$，张成便不可能为 $`L`$，故有一对 $`\alpha,z`$ 达到所需赋值。证毕。

**只用上面代换时保留的例外。** 当 $`d=e>1`$ 为奇数，$`O/pL`$ 为一条直线。若该线不稳定，两条像线张成一个至少二维的空间，再用上述奇数论证即得 (1)。若该线稳定，则 $`O`$ 是该线在 $`L`$ 中的原像，各 $`\alpha`$ 都保持 $`O`$。单凭尾部剪切没有区分这两种情形。参看 [Kondo 注记 1.10](https://arxiv.org/pdf/2512.09231#page=12)。


后续已在 LIFT.md 用特征投影和逐层提升去掉这个例外，故 (1) 对全部 $`e\le p-2`$ 都成立。原有的偶数次和高剩余次数证明保留作为独立验证。

## 3　两个相邻的局部端点

再假设 $`K/\mathbb Q_p`$ Galois，令 $`T=K^{\otimes_{\mathbb Q_p} t}`$，$`R`$ 为 $`T`$ 的极大整环，$`O_0=O^{\otimes_{\mathbb Z_p} t}`$，$`L_t=L^{\otimes_{\mathbb Z_p} t}`$。在一个指定位置作用 $`x\in K^\times`$，写 $`a=\nu_p(x)`$。记 $`H`$ 为按简单域分量的最小全纯包。在 (1) 的条件下
```math
 \boxed{\begin{aligned}
 H\Big(\bigcup_\alpha\alpha^{\otimes t}(xR)\Big)
   &= p^{\lceil a\rceil} H(L_t),\\
 H\Big(\bigcup_\alpha\alpha^{\otimes t}(xL_t)\Big)
   &= p^{\lfloor a\rfloor} H(L_t).
 \end{aligned}}\tag{2}
```
只用同一个 $`\alpha`$ 在所有位置同步作用。若更大的一族变换也保持整个 $`L_t`$，则下面的上界对它们仍成立。

证明第一式。取 $`s=e(a-\lceil a\rceil)`$，则 $`1-e\le s\le0`$。每个简单域分量都同构于 $`K`$，故
```math
 R\subseteq p^{-\lceil a\rceil}x R
 =\pi^s R\subseteq\pi^{1-e}R=R^\vee
 \subseteq O_0^\vee=L_t ,
```
其中 $`\vee`$ 为 $`\mathbb Q_p`$ 迹对偶。最后一个等号由张量迹配对是各迹配对的张量积而得。由于 $`L_t`$ 在对角作用下不变，已得上界。另一方面，(1) 给出 $`z\in O`$，使得某 $`\alpha z`$ 达到 $`1-e`$。用 $`\otimes^t z\in O_0\subset R`$ 即可在每个域分量同时达到 $`H(L_t)`$ 的最低赋值，因为每个嵌入都保持赋值。故有反向包含。

证明第二式。$`p^{-\lfloor a\rfloor}xL=\pi^r L`$，其中 $`0\le r\le e-1`$，故这个单因子格包含 $`O`$，包含于 $`L`$。所以缩放后的张量格也夹在 $`O_0`$ 与 $`L_t`$ 之间，同一证明适用。

上述两个等式还可去掉 Galois 假设。各简单分量为共轭域的合成，仍驯分歧且分歧指数为 $`e`$。事实上在最大非分歧域上，指数为 $`e`$ 的驯扩张唯一，由添加 $`p`$ 的 $`e`$ 次根得到。故每个简单分量的逆不同理想仍是任一共轭的 $`\pi`$ 的 $`1-e`$ 次幂所生成的理想，上述两个方向的包含都保持。

## 4　一个具体的逐处检验

取
```math
 T_0=17^{45},\qquad E:y^2=x(x-1)(x-T_0),\quad
 F=\mathbb Q(i,E[15]),\quad K_{\rm gl}=F(E[11]),\quad\ell=11.
```
模域和二扭点域均为 $`\mathbb Q`$。指定所有使 $`J`$ 有极点的奇素数为坏位。下述算术检验对应 [IUT I 定义 3.1](https://www.kurims.kyoto-u.ac.jp/~motizuki/Inter-universal%20Teichmuller%20Theory%20I.pdf#page=61) 及 [IUT IV 定理 1.10 第 22 页](https://www.kurims.kyoto-u.ac.jp/~motizuki/Inter-universal%20Teichmuller%20Theory%20IV.pdf#page=22) 附加的域与约化条件。

- $`[F:\mathbb Q]`$ 整除 $`2\cdot48\cdot480`$，与 11 互素。按 IV 命题 1.8，利用两个异特征候选 3、5 的满扭点，处处半稳定。奇坏素数是 $`T_0(T_0-1)`$ 的奇素因子，不含 3、5、11。其 Tate 阶在 $`\mathbb Q`$ 上为相应指数的两倍，均不被 11 整除，扩到 $`F`$ 后仍然如此。验证 $`T_0-1`$ 中任一素数的指数小于 11，只需试除 $`r^{11}\le T_0-1`$ 的素数，详见 galois_check.py。
- 在 3 上有 4 点，迹为零，$`X^2+3`$ 模 11 不可约。在 17 处 Tate 参数阶为 90，模 11 表示有非平凡幺幂元。如 MIXED.md 第三节，两个具有不同不动线的幺幂元生成 $`\mathrm{SL}_2(\mathbb F_{11})`$，限制到 $`F`$ 后仍包含此群。$`v_{17}(J)=-90`$ 排除 [Explicit Estimates 命题 2.1](https://www.kurims.kyoto-u.ac.jp/~motizuki/Explicit%20estimates%20in%20IUTeich.pdf#page=21) 所列无核例外。按 [EtTh 定义 2.1、2.5](https://www.kurims.kyoto-u.ac.jp/~motizuki/The%20Etale%20Theta%20Function%20and%20its%20Frobenioid-theoretic%20Manifestations.pdf#page=33)，在各坏位可独立选择提升，使局部 Tate 商映射与已选全局循环商及尖点相容，因为 $`\mathrm{SL}_2`$ 对非零线性泛函传递。
- 在 17 处，$`15\mid90`$，所以 $`F`$ 非分歧，$`K_{\rm gl}`$ 的绝对分歧指数为 11。此处完备域是 $`\mathbb Q_{17}`$ 的 Galois 扩张，含 $`\mu_5`$，故剩余次数被 4 整除。$`11\le17-2`$，满足 (1)、(2) 的全部要求。

取 $`j=1,\ldots,5`$，$`t=j+1,\ a=45j^2/11`$。按 (2)，每项的体积系数为 $`10(j+1)/11-\lceil a\rceil`$ 或 $`10(j+1)/11-\lfloor a\rfloor`$，单位为 $`\log17`$。分别平均后
```math
 B_{17}^{\text{最大整环起点}}=-\tfrac{2308}{55}\log17,\quad
 B_{17}^{\text{完整壳起点}}=-\tfrac{2253}{55}\log17,\quad
 Q_{17}=-\tfrac{45}{11}\log17 .
```
此外 [IUT IV 定理 1.10 证明 (v)，第 27–28 页](https://www.kurims.kyoto-u.ac.jp/~motizuki/Inter-universal%20Teichmuller%20Theory%20IV.pdf#page=27) 本身给出较粗的逐项上界 $`(-45j^2/11+10(j+1)/11+1)\log17`$，平均为 $`-444\log17/11`$。即使采用这一较粗的上界，也严格小于 $`Q_{17}`$。

这排除了用该局部上界同时主张**逐个有理素数**的支配关系。原文 [III 第 185–186 页 (xii)](https://www.kurims.kyoto-u.ac.jp/~motizuki/Inter-universal%20Teichmuller%20Theory%20III.pdf#page=185) 明确说单看局部不足。上式没有排除别处的补偿。前两项精确数值还分别依赖所写明的起始区域以及自同构取并方式。

## 5　固定素数处的缺口可无界，并能与全局补偿共存

任取 $`N=45+660n`$，$`A=17^N`$。令 $`T_0=A u`$，要求 $`u\equiv2\bmod4`$，$`u\equiv1\bmod 3\cdot5\cdot11\cdot17`$，其余 $`3\le r<167`$ 的素数处避开 $`u\equiv0,A^{-1}\bmod r`$。这样的同余类由中国剩余定理给出。再要求 $`u,Au-1`$ 都平方自由。对每个固定 $`A`$ 仍有无穷多个这样的 $`u`$。事实上先对 $`167\le r\le Y`$ 排除至多两个模 $`r^2`$ 的同余类，剩余密度由正的收敛乘积从下控制。$`r>Y`$ 在 $`u\le X`$ 中需要删掉的个数至多为 $`O(X/Y+\sqrt{AX})`$。先取足够大的 $`Y`$，再令 $`X\to\infty`$ 即可。

上节模 3 的不可约性、17 处幺幂元、几何核、扭点与其他阶数检验保持。其余奇坏素为 $`u(Au-1)/2`$ 的素因子，均至少为 167，且其 Tate 阶在有理数上为 2。17 处只需将 $`45`$ 换成 $`N`$，标号分数部分不变。完整壳的局部平均相对 $`Q_{17}`$ 的缺口为
```math
 \left(\frac{10N}{11}-\frac{40}{11}-\frac25\right)\log17\ \longrightarrow\ +\infty .
```
在其余每个奇坏素 $`r`$，由 Tate 的扭点公式有 $`e=3\cdot5\cdot11=165\le r-2`$。原始完整壳的纯张量在取包后，固定位置的平均贡献已达
```math
 (4\cdot164/165-1)\log r=(491/165)\log r .
```
又 $`\sum\log r=\log(u(Au-1)/2)\ge N\log17`$。所以在包含这些完整壳及无穷处非负的解释中，其他位足以抵消 17 处损失，整体为正。这一族同时检验了逐处断言为何失败和全局断言为何仍可能成立。
