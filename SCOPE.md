# 上界究竟限制了哪些可能像

以下把 [主算术检验 RAW.zh-CN.md](RAW.zh-CN.md) 同望月原文和山下的显式集合逐条对照。本研究稿未经外部同行审查。这里用 $`Q=-|\log(q)|,\ B_\Theta=-|\log(\Theta)|`$，沿用主稿的 $`U,A',q_p,n,j,\ell`$ 等记号。主稿的两组数据均已通过逐素数检验 (4)。

## 1　三种逻辑问题

1. **两篇论文合用时是否相容。** [III 第 173–174 页](https://www.kurims.kyoto-u.ac.jp/~motizuki/Inter-universal%20Teichmuller%20Theory%20III.pdf#page=173) 要求 $`Q\le B_\Theta`$。[IV 第 26–28 页](https://www.kurims.kyoto-u.ac.jp/~motizuki/Inter-universal%20Teichmuller%20Theory%20IV.pdf#page=26) 明指该推论的同一个体积，并说明怎样给它取上界。若采用第 28 页开头的规则，则 $`B_\Theta\le U`$。判断 $`Q\le U`$ 时已经消掉了有争议的量，无须先独立复原每个可能像。
2. **一个明确定义的集合是否满足下界。** 下文在普通局部域上给出一个很大的允许集合，并严格证明其上界。若某种解读产生的所有像均在该集合中，则可直接判断这一解读下的 III 下界。此处可以允许额外的像，无需证明每一个像都由 IUT 产生。
3. **能否单从 III 原始定义排除集合外的所有像。** 需说明标号 $`j`$ 所配的生成元在最终每个分量中的作用，以及竖向变动到底只扩张单位部分，还是也能取消这个乘子。若允许的操作超出下述范围，应重新论证 IV 第 27–28 页的控制，或替换那里的一步。逻辑上不能从第一问直接推出第三问的肯定答案。

## 2　有限处的共同上界

只考虑本例中 $`F_{\rm mod}=\mathbb Q`$ 且每个坏位 $`e\le p-2`$ 的情形。记 $`k=K_v,\ O=O_k,\ L=\log_p(O^\times)`$。设
```math
 h_p=v_p(2p),\quad I=(2p)^{-1}L,\quad
 M=I^{\otimes n},\quad R=O^{\otimes n},\quad R^\nu=\widetilde R .
```
张量底环为 $`\mathbb Z_p`$。把 $`M,R,R^\nu`$ 都放在 $`V=k^{\otimes_{\mathbb Q_p}n}`$ 中。奇素数处 $`h_p=1`$，且 $`h_2=2`$。见 [III 注记 1.2.2(i)](https://www.kurims.kyoto-u.ac.jp/~motizuki/Inter-universal%20Teichmuller%20Theory%20III.pdf#page=36)。这里 $`D_{p,j}`$ 是 RAW.zh-CN.md 式 (1) 的分式理想，在好且不分歧的奇素数处取 $`D_{p,j}=R^\nu`$。用 $`\lfloor\cdot\rfloor`$ 的通常向下取整。

**命题。** 允许先取 $`M`$ 或 $`R^\nu`$ 的任意子集。好位不乘生成元，每条坏位分支都必须在任一因子乘一个赋值为 $`\lambda=q_pj^2/(2\ell)`$ 的元素。允许在乘法前后任意多次使用保持 $`M`$ 的 $`\mathbb Q_p`$ 线性自同构、同一阶段各像间的加法、取子集、取闭包。允许不同标号因子置换，但生成元仍具有该分量所规定的赋值。允许最后在 $`R^\nu`$ 上取模包或有定义的全纯包，及取任意并。全纯包只在最后取，取包后不再施加保格自同构。结果始终在 $`D_{p,j}`$ 内。坏位即使把生成元换成任意更高赋值，结论不变。

**好位证明。** 记 $`a=a_p,b=b_p`$，$`d`$ 为归一化不同指数。每一个分量都含 $`k`$ 的拷贝。按 [IV 命题 1.1–1.2，第 9–10 页](https://www.kurims.kyoto-u.ac.jp/~motizuki/Inter-universal%20Teichmuller%20Theory%20IV.pdf#page=9)，
```math
 p^{a}O\subset L\subset p^{-b}O,\qquad
 R^\nu\subset p^{\lfloor-n(d+a)\rfloor}L^{\otimes n}.
```
第二式还可直接由迹配对验证。$`R^\nu`$ 中整数乘 $`R`$ 的整数后迹仍整，故属于 $`R`$ 的迹对偶 $`(\mathfrak D^{-1})^{\otimes n}`$。每个因子上 $`p^aO\subset L`$。为避免在未正规化的张量环内任意分配分数指数，具体可如下处理。先用 $`p^{\lceil n(d+a)\rceil}`$ 在整闭包 $`R^\nu`$ 中消去每个因子取一个赋值为 $`d+a`$ 的标量的乘积，商在 $`R^\nu`$ 内。此时将 $`R^\nu`$ 放入上述迹对偶，再逐因子乘回这些标量，所得在 $`L^{\otimes n}`$ 中。

令 $`t=\lfloor-n(d+a)\rfloor+nh_p`$。因 $`d+a\ge h_p`$ 有 $`t\le0`$。于是
```math
 M,\ R^\nu\ \subseteq\ p^t M\ \subseteq\
 p^{\lfloor-n(d+a)\rfloor-nb}R^\nu=D_{p,j}.
 \tag{1}
```
$`M`$ 的任一线性稳定子也保持 $`p^t M`$。好而不分歧的奇素数处 $`L=pO`$，$`M=R=R^\nu`$，公式不需要任何放宽。

**坏位证明。** 此处是判别的要点。主稿的筛选使所有这些位置都满足 $`e\le p-2`$，因而是驯分歧，且
```math
 L=\mathfrak m_k,\qquad I=p^{-1}\mathfrak m_k=\mathfrak D^{-1},\qquad
 d=1-1/e,\quad d+a=1,\quad b=-1/e .
```
迹对偶给 $`R^\nu\subseteq M`$。$`I`$ 是 $`O`$ 的分式理想。若 $`\theta`$ 是规定的乘子，则 $`\theta p^{-\lfloor\lambda\rfloor}\in O`$，所以在任一因子上
```math
 \theta M\subseteq p^{\lfloor\lambda\rfloor}M
 \subseteq p^{\lfloor\lambda\rfloor-n+n/e}R^\nu=D_{p,j}.
 \tag{2}
```
这里没有把 $`p`$ 的分数次幂作用在非整闭的张量格中。第一步只用整数次幂，第二步逐分量比较赋值即可。故乘法前后各次操作都受同一整格的相应 $`p`$ 幂控制。坏位连 $`R`$ 的单位倍也全在此控制之下。

最后 $`D_{p,j}`$ 是逐分量分式理想的直积。按 [III 第 127 页注记 3.9.5(i)](https://www.kurims.kyoto-u.ac.jp/~motizuki/Inter-universal%20Teichmuller%20Theory%20III.pdf#page=127)，全纯包是指定形状的最小包含集。故任意多个前述分支的并再取包也包含于 $`D_{p,j}`$。这一步直接用全纯包的定义，完全避开了把原始格的 Haar 体积误当成其全纯包体积的风险。若只要求所有分支有相同或更小的体积、不要求在同一个集合里，则没有这个结论。

### 这个集合还可描述得更精确

设 $`N(x)=\max\{s\in\mathbb Z:x\in p^s M\}`$，令 $`N(0)=+\infty`$。$`M`$ 的全体线性稳定子在每层 $`N=s`$ 上传递，因为本原向量总可扩成一组基。设 $`A`$ 是环 $`R^\nu`$ 的满分式理想或 $`M`$ 的满子格。令 $`s_A=\min_{x\in A}N(x)`$。则
```math
 \bigcup_{\phi(M)=M}\phi(A)=p^{s_A}M.
```
的确，左边已经包含整层 $`s_A`$，并且可乘任何 $`\mathbb Z_p`$ 标量，便覆盖右边。坏位从 $`\theta M`$ 出发时 $`s_A=\lfloor\lambda\rfloor`$，因单因子内 $`\theta I`$ 不包含于 $`p^{1+\lfloor\lambda\rfloor}I`$，取其余因子的本原元即可。又 $`I^{\otimes n}`$ 在每个整闭分量上的理想包恰由 $`n`$ 个 $`I`$ 的生成元的纯张量生成。故允许全部保格自同构和整壳时，坏位取包后恰为 (2) 右端。实际 IUT 所允许的自同构可能更少。



还可以精确处理 $`\theta R^\nu`$。本例 $`K/\mathbb Q`$ 正规，所以 $`k/\mathbb Q_p`$ 是 Galois 扩张，$`V`$ 分解为若干个 $`k`$。对偶均按迹配对取。记 $`c=\min v_p(I^\vee), u=\min v_p(I)`$。对 $`A=\theta R^\nu`$，
```math
 A\subseteq p^sM \quad\Longleftrightarrow\quad M^\vee\subseteq p^s A^\vee .
```
右侧用 $`M^\vee=(I^\vee)^{\otimes n}`$、$`A^\vee=\theta^{-1}\prod\mathfrak D^{-1}`$ 计算。前者在每个分量的最小赋值为 $`nc`$，可取同一个最小元素的纯张量达到。后者的全部分量都是最小赋值为 $`-\lambda-d`$ 的分式理想。因此 $`s_A=\lfloor nc+\lambda+d\rfloor`$。在坏处 $`c=0`$，故为 $`\lceil\lambda\rceil`$，不超过 $`\theta M`$ 对应的区域大小。在好位，$`M`$ 和 $`R^\nu`$ 的全体保格像取并再取包，结果恰为
```math
 p^{nu+\min(0,\,\lfloor nc+d\rfloor)}R^\nu.
```
这里 $`p`$ 的分数幂仍只表示在正规化分量上的赋值下界。主检验不需要这些较精细的等式。

## 3　无穷处、全局代表与归一化

在唯一的无穷处，$`V=\mathbb C^{\otimes_\mathbb R n}`$ 分解为 $`2^{n-1}`$ 个 $`\mathbb C`$。记各分量单位圆盘的直积为 $`B_0`$。纯张量的各项由原复数或其共轭相乘得到。因每个对数壳的半径为 $`\pi`$，相应纯张量全在 $`\pi^n B_0`$。各因子上的复共轭与乘四次单位根、因子置换仍保持这个直积。按 [IV 第 15 页命题 1.5 和第 30 页步骤 (vii)](https://www.kurims.kyoto-u.ac.jp/~motizuki/Inter-universal%20Teichmuller%20Theory%20IV.pdf#page=30)，归一化体积至多 $`n\log\pi`$。

即便把全体纯张量扩大到以张量内积计的整个半径 $`\pi^n`$ 闭球，直和度量的长度是张量长度的 $`2^{(n-1)/2}`$ 倍。可直接在 $`\{1,i\}^{\otimes n}`$ 的实正交基上计算。固定第一个因子，其余因子独立选择是否共轭。两个不同基元的像在复直和的实内积下正交，每个基元的长度平方为 $`2^{n-1}`$。故整个球在 $`2^{(n-1)/2}\pi^n B_0`$ 中。每个分量同时放大 $`r`$ 倍的归一化位移为 $`\log r`$。取平均只多出 $`A'\log(2)/2`$，这正是主检验保留的余量。

[III 第 107–108 页例 3.6(ii)](https://www.kurims.kyoto-u.ac.jp/~motizuki/Inter-universal%20Teichmuller%20Theory%20III.pdf#page=107) 中按主因子更换理想代表时，对每个 $`j`$ 固定同一个 $`a_j\in F_{\rm mod}^\times=\mathbb Q^\times`$，在所有处使用。对整个区域乘 $`a_j`$ 与形成全纯包可交换，因为它对包的允许形状给出保包含的双射。全局位移为
```math
 \log|a_j|-\sum_p v_p(a_j)\log p=0
```
并不要求各处体积不变。同理各处最后乘局部单位不改变包。在无穷处单位指模为 1 的复数，只用上述直积界，不对纯张量作无限制加法。若让**每个候选分支分别任选**一个 $`a_j`$ 再取并，乘积公式不能如此使用。即使一开始各处全是单位球，只取两个全局代表 $`1,p`$ 就会令无穷处增加 $`\log p`$，在 $`p`$ 处的并却仍为原球。对所有代表取并则无界。这种操作需要另给限制，否则与 [III 第 175 页的紧性主张](https://www.kurims.kyoto-u.ac.jp/~motizuki/Inter-universal%20Teichmuller%20Theory%20III.pdf#page=175) 不相容。

## 4　明确到集合的一个版本

[山下刚 2024 年 6 月稿第 26 页](https://www.kurims.kyoto-u.ac.jp/~gokun/DOCUMENTS/abc2024Jun25.pdf#page=26) 定义 $`I`$ 和全纯包。[第 30–32 页引理 1.9](https://www.kurims.kyoto-u.ac.jp/~gokun/DOCUMENTS/abc2024Jun25.pdf#page=30) 对非阿基米德位置写出两个具体集合。将其专门化到本例，令 $`G=\{\phi\in\mathrm{GL}_{\mathbb Q_p}(V):\phi M=M\}`$，好位取 $`\theta=1`$，坏位在指定因子取赋值为 $`\lambda`$ 的生成元。则取包之前是
```math
 \bigcup_{\phi\in G}\left(\phi(\theta M)\cup\phi(\theta R^\nu)\right).
 \tag{3}
```
第二项的 $`\theta`$ 分式理想作用在整闭包上。无穷位用 $`\pi^n B_0`$ 和由各因子原始对称生成的 $`B_0`$ 的像。这里把山下第 31 页无穷处作用于壳的 $`\phi`$ 理解为各 $`\phi_i`$ 的张量积或保持该壳的实线性同构。第 2、3 节遂证明，按 **IV 的体积归一化**，此版本以及全纯包与总对数体积有定义的任意子族满足 $`B_\Theta\le U`$。这不需要接受 IV 第 28 页有关全纯包的论述。坏位即使让 (3) 第一项遍历所有 $`G`$，第 2 节也给出精确值。

[山下第 36 页命题 1.12](https://www.kurims.kyoto-u.ac.jp/~gokun/DOCUMENTS/abc2024Jun25.pdf#page=36) 用先前的显式计算汇总。[第 359–360 页推论 13.13](https://www.kurims.kyoto-u.ac.jp/~gokun/DOCUMENTS/abc2024Jun25.pdf#page=359) 再用相同记号和该汇总，要求 $`Q\le B_\Theta`$。对主检验通过的数据，这条下界在 (3) 的集合读法及 IV 的归一化下**不成立**。这将疑点落到了比较两种表示的推论上。

需要保留两点区别。[山下第 24 页](https://www.kurims.kyoto-u.ac.jp/~gokun/DOCUMENTS/abc2024Jun25.pdf#page=24) 的简述有把零点写在未正规化张量整环、又对无穷直和使用“和”的问题。本论证只采用望月 IV 命题 1.4(i) 的整闭包零点和第 30 页的无穷归一化，在这两种归一化上不借助山下的第 24 页。还有，第 359 页重新以抽象语言说可能像。若要断言 (3) 与 III 的每个允许构造完全等价，仍需独立论证。这里仅使用集合包含，且特别指出对哪一组集合实现可以下确定的判断。

## 5　如何核对望月原文

以下列出将第 2 节用于 III 的依据与边界。

- **输入。** [III 第 111–112 页命题 3.7(v)、定义 3.8(i)](https://www.kurims.kyoto-u.ac.jp/~motizuki/Inter-universal%20Teichmuller%20Theory%20III.pdf#page=111) 使用局部分式理想和坏位劈裂幺半群的除扭生成元。[III 第 153–156 页定理 3.11(i)(b)、(ii)(b)](https://www.kurims.kyoto-u.ac.jp/~motizuki/Inter-universal%20Teichmuller%20Theory%20III.pdf#page=153) 包含乘法作用以及跨各层的相容性。第 173 页图 3.4 的生成元指数是 $`j^2`$，额外歧义为单位根。第 27 页的 IV 亦将标号 $`j`$ 的赋值明确指定为 $`\lambda`$。
- **单位部分。** [III 第 93 页命题 3.1(ii)](https://www.kurims.kyoto-u.ac.jp/~motizuki/Inter-universal%20Teichmuller%20Theory%20III.pdf#page=93) 与 [第 101–103 页图 3.1 和命题 3.4(ii)](https://www.kurims.kyoto-u.ac.jp/~motizuki/Inter-universal%20Teichmuller%20Theory%20III.pdf#page=101) 将指定因子以其他因子张量 1 的方式纳入乘法作用。[III 第 104–106 页命题 3.5(ii)(a)–(c)](https://www.kurims.kyoto-u.ac.jp/~motizuki/Inter-universal%20Teichmuller%20Theory%20III.pdf#page=104) 给出单位部分的 Kummer 像、先作有定义的正向对数迭代再作 Kummer 的像、以及坏位的劈裂作用。[第 156 页 (Ind3)](https://www.kurims.kyoto-u.ac.jp/~motizuki/Inter-universal%20Teichmuller%20Theory%20III.pdf#page=156) 明确回指 (a)、(b)，所施加的是定理 3.11(ii)(a) 的那部分。[第 193–195 页注记 3.12.2(v) 及图 3.9](https://www.kurims.kyoto-u.ac.jp/~motizuki/Inter-universal%20Teichmuller%20Theory%20III.pdf#page=193) 又把第 0 列的壳作为各路单位像所在的区域，并将第 1 列的局部单位歧义交给取包。第 2 节将全部这些单位像先放宽成整个 $`M`$。
- **后续操作。** (Ind1)、(Ind2) 作用在对数壳上。即使把实际群扩大为任意线性保格群，(1)、(2) 也成立。若起点的格随候选改变，只需每个候选各有一个保持相应格的坐标同构。保格同构自动保持每个整数次 $`p`$ 幂的格。因此可在各自起点先证明 $`p^tM`$ 或 $`p^{\lfloor\lambda\rfloor}M`$ 的界，再在统一的目标格中取并。完全不要求存在一个将所有原始区域同时搬运到目标的集合函数。这一点对应 [III 第 162–163 页 (APT)、(HIS)](https://www.kurims.kyoto-u.ac.jp/~motizuki/Inter-universal%20Teichmuller%20Theory%20III.pdf#page=162)。
- **作者的解释。** [望月的讲义第 12 页](https://www.kurims.kyoto-u.ac.jp/~motizuki/On%20the%20Essential%20Logical%20Structure%20of%20IUT%20I,%20II,%20III,%20IV,%20V.pdf#page=12) 把 (Ind3) 解释为有定义的复合所给的单位像在壳中。[第 18–20 页](https://www.kurims.kyoto-u.ac.jp/~motizuki/On%20the%20Essential%20Logical%20Structure%20of%20IUT%20I,%20II,%20III,%20IV,%20V.pdf#page=18) 画出 $`q_v^{j^2}`$ 与模域乘法群作用在壳张量上的图式，依次处理 (Ind3)、(Ind1)、(Ind2)，然后取包。[第 28 页](https://www.kurims.kyoto-u.ac.jp/~motizuki/On%20the%20Essential%20Logical%20Structure%20of%20IUT%20I,%20II,%20III,%20IV,%20V.pdf#page=28) 明确利用后两类操作保持 $`p^sI`$。这支持上面的次序。由于 $`\mathbb Q^\times`$ 的作用要在有理张成空间内解释，图式本身尚不能单独充当一个逐集合的定义。
- **保留的疑问。** [III 第 131–132 页 (Ob1)、(Ob3-1-1)](https://www.kurims.kyoto-u.ac.jp/~motizuki/Inter-universal%20Teichmuller%20Theory%20III.pdf#page=131) 对壳张量的称呼并非处处都严格区分整格与其有理张成。第 174 页明确写的是 $`U\subseteq I^\mathbb Q`$。更要紧的是，即使知道 $`U\subseteq I`$，单凭这一句也得不到坏位还保留 $`p^{\lfloor\lambda\rfloor}`$。需要逐候选说明每个单位分支在坏位得到规定乘子。第 2 节不从 (Ob1) 的一个词推出这一结论。



## 6　把争议限制在更少的步骤

### 一条无需解释坏位可能像的检验

B 向量在 RAW.zh-CN.md 表中的 $`f=1,C_5=2`$ 一行有以下用法。

- **坏位**只引 [IV 第 28 页](https://www.kurims.kyoto-u.ac.jp/~motizuki/Inter-universal%20Teichmuller%20Theory%20IV.pdf#page=28) 专门在 $`e_i\le p-2`$ 时写出的数值 $`(-\lambda+nd+1)\log p`$。无须取小数部平均，无须另加本文对坏位的乘法次序假设。无穷位及不分歧的好位也直接使用 IV 第 29–30 页的上界。
- **分歧好位**只剩 $`2,3,5,7,\ell`$。按 [III 第 177 页步骤 (v)](https://www.kurims.kyoto-u.ac.jp/~motizuki/Inter-universal%20Teichmuller%20Theory%20III.pdf#page=177)，三项分别是各处单位、只在坏处才有的劈裂幺半群、全局 Frobenioid。好处若只放入所有单位复合的像、整闭结构及它们在任何保格传送下的像，第 2 节 (1) 已足够。原文 [III 第 93 页命题 3.1(ii)](https://www.kurims.kyoto-u.ac.jp/~motizuki/Inter-universal%20Teichmuller%20Theory%20III.pdf#page=93) 的整结构在这里取为直和的各个整数环。好位不涉及 $`\theta`$ 乘子的次序，更不涉及是否能把 $`q^{j^2}`$ 换回 $`q`$。

甚至可以在分歧好位加入另一种操作。允许每个候选在取包前的任意一个阶段，在指定的单个因子上乘一次任意的 $`O^\times`$ 元。这涵盖了另一种对 [III 第 102–103 页命题 3.4(ii)](https://www.kurims.kyoto-u.ac.jp/~motizuki/Inter-universal%20Teichmuller%20Theory%20III.pdf#page=102) 的单位乘法的读法。因为
```math
 p^{\lceil a+b\rceil}\,\xi L\subseteq p^aO\subseteq L
 \qquad(\xi\in O^\times),
```
每个分歧好位的 $`D_{p,j}`$ 至多需放大到 $`p^{-6}D_{p,j}`$，这里用 $`a+b\le6`$。这一损失每个张量包只算一次，所有候选合在一起仍在该包内。无穷处的单位倍不改变模。归一化增加量至多
```math
 \frac{6\log(210\ell)}{A'}<1.2\cdot10^{-7}.
```
即使如此，(7) 和 (8) 给出的差仍小于 $`-1.39`$。这是针对一次指定因子乘法的额外稳健性检验，并不声称好位处任意多次交错的非保格乘法都不会扩张。

这条推导的优点在于，若要同时保留 III 的下界和 IV 专门明写的坏位粗界，必须在别处找到足够大的改动。仅改变如何理解坏位的“识别正幂”，同时继续接受相同的坏位粗界，解决不了矛盾。

### 如何理解“识别正幂”

[作者长文第 101 页 (CnfInd3)](https://www.kurims.kyoto-u.ac.jp/~motizuki/Essential%20Logical%20Structure%20of%20Inter-universal%20Teichmuller%20Theory.pdf#page=101) 说 (Ind3) 可以使任意正幂理想被识别，[第 161 页 (logORInd)](https://www.kurims.kyoto-u.ac.jp/~motizuki/Essential%20Logical%20Structure%20of%20Inter-universal%20Teichmuller%20Theory.pdf#page=161) 讨论对诸可能性的饱和。这里要分开在一个商里被识别、作为具体像进入同一个包。

[II 第 72 页注记 2.5.1(i)](https://www.kurims.kyoto-u.ac.jp/~motizuki/Inter-universal%20Teichmuller%20Theory%20II.pdf#page=72) 给出第 $`j`$ 项恰为 $`q_0^{j^2}`$ 的 $`\mu_{2\ell}`$ 轨道。特别值得区分 [II 第 94–95 页推论 3.5(ii)](https://www.kurims.kyoto-u.ac.jp/~motizuki/Inter-universal%20Teichmuller%20Theory%20II.pdf#page=94) 并列的两种幺半群 $`\Psi_\xi`$ 与 $`\vphantom{\Psi}^\infty\Psi_\xi`$。除去单位，前者的幂是非负整数，后者才容许非负有理指数。[III 第 105 页命题 3.5(ii)(c)](https://www.kurims.kyoto-u.ac.jp/~motizuki/Inter-universal%20Teichmuller%20Theory%20III.pdf#page=105) 仍并列两种劈裂幺半群，定义 3.8(i) 与定理 3.11(i)(b) 在此处取前者。正整数倍的幂只会加强第 2 节的包含。要在同一个 $`j>1`$ 的分量直接恢复 $`q_0`$，则相当于取 $`1/j^2`$ 次幂，不能直接诉诸除扭后的同一生成元。

例如取 B 的 $`p=P`$ 和 $`j=m=3000000000`$。若 $`q_0`$ 为普通 Tate 参数的 $`2\ell`$ 次根，则 $`v_p(q_0)=25/(2\ell)<1`$。然而
```math
 \left\lfloor\frac{25m^2}{2\ell}\right\rfloor-n
 =18749999996-3000000001=15749999995.
```
所以 $`D_{p,j}`$ 中每一分量的赋值至少为 $`15749999995+n/e`$。把 $`q_0`$ 放到指定因子、其余因子放 1，不可能属于这个 $`D_{p,j}`$。若把“识别”解释成在最终的局部并中直接加入这样的较低幂，IV 的包含结论当场失效。若只压平壳里的理想，随后把整个壳乘 $`\theta`$，则压平 $`\theta I`$ 所识别的是乘过 $`\theta`$ 的诸理想，原来的小幂不自动成为其中的一个。另见 [ACTION.md 第 7 节](ACTION.md)。

[III 第 28 页注记 1.1.1(i)](https://www.kurims.kyoto-u.ac.jp/~motizuki/Inter-universal%20Teichmuller%20Theory%20III.pdf#page=28) 将对数链接迭代限制在各步定义域里的单位上。在本例坏位若 $`\lfloor\lambda\rfloor\ge1`$，则 $`\theta I\subseteq pI=\mathfrak m_k`$，单因子上已无单位可继续作这种正向迭代。若 $`\lfloor\lambda\rfloor=0`$，(2) 只用整壳界。这个观察只处理文字规定的单位迭代，未给整个张量强加一个新的对数。

## 7　精确到推理的分界

[III 第 183–184 页 (xi-d)–(xi-f)](https://www.kurims.kyoto-u.ac.jp/~motizuki/Inter-universal%20Teichmuller%20Theory%20III.pdf#page=183) 在 (xi-d) 得到同一实数轴上的 $`Q`$ 与区间 $`(-\infty,B_\Theta]`$。(xi-e) 将输出同输入通过同构联系，并要求算法可在固定输入体积的条件下执行。(xi-f) 进一步需要这个指定实数本身在区间内。

可以把作者[讲义第 28–30 页](https://www.kurims.kyoto-u.ac.jp/~motizuki/On%20the%20Essential%20Logical%20Structure%20of%20IUT%20I,%20II,%20III,%20IV,%20V.pdf#page=28) 提出的保持合取的检验写得更具体。设 $`P(x)`$ 是“输入体积为 $`x`$”，$`R(y)`$ 是“输出允许 $`y`$”。从最初的一对 $`P(Q)`$、$`R(y_0)`$ 增加更多可能的输出，确实不会破坏它们同时成立。需要核对的是这个合取是否还带有 $`y_0=Q`$ 的条件，或是否构造了另一个体积恰为 $`Q`$ 的允许输出。带标记的同构只有在保持所用实次数时才自动保证这种相等。原生乘法在平均次数上的比例为 $`\ell(\ell+1)/12`$，见 [ACTION.md 第 1 节](ACTION.md)，故不能直接从乘法同构推出。

若 (xi-e) 包含了某个输出的实次数就是 $`Q`$ 这一较强断言，(xi-f) 的形式推导本身正确，所需的实质证明就前移到了 (xi-e) 或更早的比较中。若只指同时可执行和抽象同构，(xi-f) 尚缺这一项。原文 [第 190–191 页 (etoy)–(ftoy)](https://www.kurims.kyoto-u.ac.jp/~motizuki/Inter-universal%20Teichmuller%20Theory%20III.pdf#page=190) 的简例也需要在同一实值变量上理解两项条件。上面只是量词辨析。给它增加数学约束的是 RAW.zh-CN.md 的端点检验，它能排除在所列原上界内用任何额外构造实现这个相等的可能，包括换用别的证明技术。

这不证明任何一条 abc 定理为假，也不把某个简化的六边形、LANA 的充分条件、或者无进一步约束的形式模型当成原推论。


## 8　再从 III 本文压缩可争议的范围

### 标号和归一化

- [III 注记 3.1.1(ii)–(iii)，第 94–95 页](https://www.kurims.kyoto-u.ac.jp/~motizuki/Inter-universal%20Teichmuller%20Theory%20III.pdf#page=94) 在模域为 $`\mathbb Q`$ 时给出权 $`[K_v:\mathbb Q_p]^{-n}`$。[注记 3.9.1(i)–(iii)，第 118–119 页](https://www.kurims.kyoto-u.ac.jp/~motizuki/Inter-universal%20Teichmuller%20Theory%20III.pdf#page=118) 对比两种不同整结构，明确采用分解后的各域整数环作全纯整结构。无穷处还列出两个 Hermitian 型之间的因子 2。因此第 3 节的额外容差涵盖了按张量内积取整个球的情形。
- 若 $`k/\mathbb Q_p`$ 正规，记 $`N=[k:\mathbb Q_p]`$。判别式乘法给 $`\log[R^\nu:R]/N^n=(n-1)d\log(p)/2`$，因为 $`R`$ 的判别式阶为 $`nN^nd`$，$`R^\nu`$ 为 $`N^nd`$。这一差额已经包含在将 $`R^\nu`$ 用作零点的计算中。不能又把 $`R`$ 当作零点而另加同一笔。
- [III 注记 3.9.3，第 119–120 页](https://www.kurims.kyoto-u.ac.jp/~motizuki/Inter-universal%20Teichmuller%20Theory%20III.pdf#page=120) 专门排除了标号重赋权。第 174 页的集合在含 0 的标号上定义，但[第 173 页](https://www.kurims.kyoto-u.ac.jp/~motizuki/Inter-universal%20Teichmuller%20Theory%20III.pdf#page=173)及[第 181 页步骤 (x)](https://www.kurims.kyoto-u.ac.jp/~motizuki/Inter-universal%20Teichmuller%20Theory%20III.pdf#page=181) 明定只平均 $`j=1,\ldots,m`$。由 [I 定义 4.10](https://www.kurims.kyoto-u.ac.jp/~motizuki/Inter-universal%20Teichmuller%20Theory%20I.pdf#page=119) 及 [III 注记 3.11.2(ii)](https://www.kurims.kyoto-u.ac.jp/~motizuki/Inter-universal%20Teichmuller%20Theory%20III.pdf#page=168)，同长度内槽位的选择与改变长度及其权重也应分开。

### 对所有有定义的正向复合的直接检验

[III 注记 3.9.4(iv)–(v)，第 124–125 页](https://www.kurims.kyoto-u.ac.jp/~motizuki/Inter-universal%20Teichmuller%20Theory%20III.pdf#page=124) 在坏位把单位与 $`q`$ 的幂分开，后一部分通过乘上该幂后 $`O_k`$ 的像来取体积。第 (v) 项推广到整闭的张量分量。[III 注记 3.11.4(i)–(iii)，第 171–173 页](https://www.kurims.kyoto-u.ac.jp/~motizuki/Inter-universal%20Teichmuller%20Theory%20III.pdf#page=171) 还说明对其所讨论的 Kummer 歧义枚举是穷尽的，劈裂生成元的歧义只在单位根，(Ind3) 对单位部分另行处理。

在本例所有坏位，有 $`e\le p-2`$，故在所取有限局部域的元素上
```math
 \log_k(O_k^\times)=\mathfrak m_k,\qquad
 O_k^\times\cup\log_k(O_k^\times)=O_k.
```
正向一步是未除以 $`p`$ 的对数。构造壳时再除以 $`p`$，见 [III 定义 1.1(i) 和注记 1.1.1](https://www.kurims.kyoto-u.ac.jp/~motizuki/Inter-universal%20Teichmuller%20Theory%20III.pdf#page=24)、[注记 1.2.2](https://www.kurims.kyoto-u.ac.jp/~motizuki/Inter-universal%20Teichmuller%20Theory%20III.pdf#page=36)。在单位上开始时，第一次的像已无单位，因而不能再接一次同类正向对数。[命题 3.5(ii)(a)](https://www.kurims.kyoto-u.ac.jp/~motizuki/Inter-universal%20Teichmuller%20Theory%20III.pdf#page=104) 这里列的是正次迭代。于是

1. 从局部主理想 $`\theta_j O_k`$ 自身的元素出发时，由 $`v_p(\theta_j)>0`$ 知没有一个单位，任意 $`j\ge1`$ 均不可能再接这种正向对数。
2. 先按劈裂处理单位，再施加 $`\theta_j`$ 时，零次和一次单位像都在 $`O_k`$。即使先放大到整个 $`I`$，第 2 节的界也涵盖它们。只用于乘法的实际单位像还可以任意多次插入，因为 $`O_k I\subseteq I`$。
3. 先给 $`\theta_j x`$ 选一个指数原像，又把它作为未乘生成元的单位按零次 Kummer 放入，改变了输入。原文的这些正向复合没有给出这项反向规则。

这三个判断是关于指定有限层有定义的操作。它们并未把绝对群作用前所有扩域的元素都当作 $`k`$ 的元素。[作者讲义第 11–12、18–20 页](https://www.kurims.kyoto-u.ac.jp/~motizuki/On%20the%20Essential%20Logical%20Structure%20of%20IUT%20I,%20II,%20III,%20IV,%20V.pdf#page=11) 支持劈裂后在壳上作乘法和按序处理三类歧义的解释。[III 第 150 页注记 3.10.1(i)](https://www.kurims.kyoto-u.ac.jp/~motizuki/Inter-universal%20Teichmuller%20Theory%20III.pdf#page=150) 又特别提醒，局部分式理想版本的相容同构存在问题。因此还不能用生成元在 Kummer 层的穷尽性取代关于**输出区域**的穷尽性。

### 全局有理因子

第 3 节已处理共同代表、所有代表两种极端。另有一种可直接排除的情形。若 $`aT`$ 是某个非零紧并 $`U`$ 到自身的双射，其中 $`a\in\mathbb Q_p^\times`$，$`T`$ 保持 $`M`$，则 $`v_p(a)=0`$。对任一非零 $`x\in U`$，有 $`N((aT)^r x)=N(x)+r v_p(a)`$，对所有正负整数 $`r`$ 成立，紧性要求其有共同下界。故从保持同一并的自同构群得到的主因子无碍。有限个随分支另选的代表不能仅凭紧性排除，须说明这些额外分支由哪种允许操作产生。

最小待证包含可写为，对坏位每个 $`j`$，所有会进入最终并的候选在统一目标格中都具有至少 $`\lfloor q_pj^2/(2\ell)\rfloor`$ 的 $`M`$ 阶，或者至少在第 2 节的 $`D_{p,j}`$ 中。在好位、无穷位亦采用本节所核的范围时，RAW.zh-CN.md 的实数矛盾将排除 III 的下界。若有超出这组界的实际分支，应给出其构造及对第四篇上界的影响。
