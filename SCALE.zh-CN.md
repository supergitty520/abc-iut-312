# 从满同构到固定次数，检验 III 第 184 页的推理

[English](SCALE.md) · **简体中文** · [中文索引](README.zh-CN.md) · [研究报告](REPORT.zh-CN.md) · [复算说明](REPRODUCING.zh-CN.md)

以下将 [DESCENT.md](DESCENT.md) 第 4 节的伸缩检验放到原文定义的 prime-strip 上，再将它与 [RAW.zh-CN.md](RAW.zh-CN.md) 的同一算术输入结合。文中“固定次数”是指固定同一个由算术结构给出的实数坐标。这里证明一条形式蕴涵不成立。没有把下述人为构造的算法认作 [III 第 161 页](https://www.kurims.kyoto-u.ac.jp/~motizuki/Inter-universal%20Teichmuller%20Theory%20III.pdf#page=161) 指定的 Kummer 复合。

## 1　命题和检验对象

记 $`A`$ 为一个 $`\mathcal F^{\Vdash\blacktriangleright\times\mu}`$-prime-strip，全局实化范畴为 $`C`$，$`Q<0`$ 为其 pilot object 在给定 Picard 实线中的次数。考虑下面三项资料。

1. 固定输入 $`A`$、确定其算术次数的结构以及一条原有胶合 $`g:T\longrightarrow A`$。同构组成的集合可取为两个对象之间的全体同构。
2. 有构造对任一中间同构副本都可执行，在输入值仍为 $`Q`$ 的条件下仍可执行，给出经满同构联系到输入的输出。
3. 输出用同一 Picard 实线比较，读数集为向下闭的 $`S=(-\infty,b]`$。

**仅这三项不能推出 $`Q\in S`$。** 事实上对任何 $`c>1`$，可以取 $`b=cQ`$。即使加上一个原生负标记 $`c_0 Q`$ 必须位于 $`S`$ 内的条件，只要 $`c_0\ge c`$ 即可。本节以下给出同构、满同构、固定胶合的具体构造。在第 4 节另给出实际局部域、张量、区域、取包和行列式的实例。任意额外条件，尤其输出必须恰由原文特殊评价产生，仍须单独检查。

检验这条推理的依据为 [III 第 182 页 (xi-b)、(xi-c)](https://www.kurims.kyoto-u.ac.jp/~motizuki/Inter-universal%20Teichmuller%20Theory%20III.pdf#page=182) 的暂时遗忘 Θ 具体构造、第 183 页的同一实线比较，以及[第 184 页 (xi-e) 与 (xi-f)](https://www.kurims.kyoto-u.ac.jp/~motizuki/Inter-universal%20Teichmuller%20Theory%20III.pdf#page=184) 的固定输入下可执行和输出覆盖输入。若把“相容”直接定义为同一实数满足两项条件，本文第 1–3 项就比这种定义弱。此时仍要给出在取商后保住同一实数的独立证明。

## 2　真正的 prime-strip 同构

依 [I 定义 5.2(iv)](https://www.kurims.kyoto-u.ac.jp/~motizuki/Inter-universal%20Teichmuller%20Theory%20I.pdf#page=134)、[II 定义 4.9(viii)](https://www.kurims.kyoto-u.ac.jp/~motizuki/Inter-universal%20Teichmuller%20Theory%20II.pdf#page=158)，把资料记为
```math
A=(C,\operatorname{Prime}(C)\simeq\mathbb V,(L_v)_v,(\rho_v)_v).
```
其中 $`\rho_v`$ 是从全局实除子在 $`v`$ 的射线到局部实化除子射线的拓扑幺半群同构。取 $`t>0`$，设
```math
D_t A=(C,\operatorname{Prime}(C)\simeq\mathbb V,(L_v)_v,(\rho_v/t)_v).
```
**所有**位置都按同一个 $`t`$ 调整，包括有限好位。全局用原来的范畴，各局部 $`L_v`$ 均用原件，特别保留局部基本群、劈裂、单位模和相应 Kummer 结构。

在 [Frobenioids I 定理 5.2(i) 与命题 5.3](https://www.kurims.kyoto-u.ac.jp/~motizuki/The%20Geometry%20of%20Frobenioids%20I.pdf#page=100) 的实化模型中，定义
```math
H_t(X,\alpha)=(X,t\alpha),\qquad
 H_t(n,f,D,u)=(n,f,tD,tu).
```
这里 $`n`$ 为 Frobenius 次数，$`f`$ 为底态射，$`D`$ 为有效零除子，$`u`$ 在主除子的实线性张成中。箭头条件 $`n\alpha+D=f^*\beta+u`$ 和复合公式在同乘 $`t`$ 后严格保持。实线性张成保证 $`tu`$ 合法，逆为 $`H_{1/t}`$。素点标号不变。因 $`(\rho_v/t)H_t=\rho_v`$，得到真正的资料同构
```math
h_{t,A}=(H_t,\mathrm{id}_{L_v}): A\overset{\sim}{\longrightarrow}D_t A.
```
这也证明定义 5.2(iv)(f) 所需的标准型条件。一般呈现可以搬到模型上做，再搬回。若 $`u:A\to A'`$ 为任一同构，令 $`D_t u=h_{t,A'}u h_{t,A}^{-1}`$。这给出函子和自然同构，合成给相应的全部同构集之间的双射。无需在所选范畴呈现中预设任意同构和缩放严格交换。

局部坏位原始生成元未变。把它们沿新的 $`\rho_v`$ 的逆送回全局，各乘了 $`t`$，故在同一个 $`C`$ 的同一次数坐标下标记变成 $`tQ`$。[III 注记 2.4.2(iii)–(vi)](https://www.kurims.kyoto-u.ac.jp/~motizuki/Inter-universal%20Teichmuller%20Theory%20III.pdf#page=89) 可直接复核此事，所有局部比值 $`r_v^\blacktriangleright`$ 不动，$`\eta`$ 变成 $`t\eta`$。该注记专门讨论同一个有序 Picard 群上不同负标记的比较。若把次数坐标本身也沿同构推前，则新的函数为 $`\deg/t`$，读到的仍然是 $`Q`$。两种比较在这里完全明确。

[II 推论 4.10(v)，第 160–161 页](https://www.kurims.kyoto-u.ac.jp/~motizuki/Inter-universal%20Teichmuller%20Theory%20II.pdf#page=160) 对其所讨论的链接给出正实数轨道相容性，其中的正实数作用正是乘算术次数。[Frobenioids I 定理 6.4(ii)–(iv)](https://www.kurims.kyoto-u.ac.jp/~motizuki/The%20Geometry%20of%20Frobenioids%20I.pdf#page=114) 则区分实化、由完美化而来、由未实化的算术范畴而来的等价。三者容许的倍数依次为正实数、至多正有理数、仅 1。

## 3　固定胶合和一族输出

固定 $`g`$，用全部 $`t\ge c`$。取
```math
r_t=h_{t,A}g=D_t(g)h_{t,T}.
```
每个 $`t`$ 都有 $`h_{t,A}^{-1}r_t=g`$。同样的公式给出对所有代表的等变性，可同时作用于中间对象和已有箭头。若固定一个给出刚化的剧场 $`E`$，其 q 端为 $`A(E)`$，则对任一带有满同构到 $`A(E)`$ 的输入 $`X`$，可取 $`D_t A(E)`$ 作输出并保留从 $`X`$ 到该输出的全部同构。将输入限制到 $`X=A(E)`$ 后仍是同一输出。这个操作只用已给剧场中的 q 端和上述资料同构。原来的 $`g`$ 始终固定，局部结构同样如此。两边的构造在所给同构下可交换地写出。这里测试的是限制输入和同构相容的形式要求，参照[作者 2026 年 4 月讲义第 9–11 页](https://www.kurims.kyoto-u.ac.jp/~motizuki/Formalization%20of%20IUT%20(2026-04).pdf#page=10) 的第四组三角形。

输出标记在固定实线上的集合为 $`\{tQ:t\ge c\}=(-\infty,cQ]`$。它不含 $`Q`$。该构造没有把 $`H_t`$ 当作固定了所有 $`\rho_v`$ 的同一个 $`A`$ 的自同构。若再要求经同构返回后用**返回过的标记**读数，当然读到 $`Q`$。此时还须证明这个读数在对原区域先取包再取行列式所得的向下闭区间里，这正是原来的任务。

## 4　在真实局部张量空间上实现输出区间

取 [RAW.zh-CN.md](RAW.zh-CN.md) 的任一组输入和 $`\ell=6000000001`$。此处作为显式试验，**指定**一次新的允许像规则，要检验它能否通过上面的定性条件。有限位取 $`M_{p,j}=I_p^{\otimes(j+1)}`$，其中 $`I_p=(2p)^{-1}\log_p O_{K_v}^{\times}`$。在坏位选 $`\theta_{p,j}`$ 为 $`\widehat q^{j^2}`$，$`\widehat q`$ 是 Tate 参数的一个 $`2\ell`$ 次根。好位取 $`\theta=1`$。令
```math
P_{p,j}=\bigcup_{g M_{p,j}=M_{p,j}}g\left(\theta_{p,j} M_{p,j}\right),
```
其中乘法只在指定的一槽，$`g`$ 遍历全部线性保格自同构。也可把标号置换、单位根和不同指定槽的结果一并收入。好位时 $`P=M`$。由 $`O_{K_v}\subseteq I_p`$，每处均收入未加歧义的普通整数张量乘 $`\theta`$。坏位的 $`I_p=\mathfrak m^{1-e}`$ 是分式理想，故
```math
P_{p,j}=p^{\lfloor\lambda_{p,j}\rfloor}M_{p,j}.
```
确实，除去右端的 $`p`$ 幂后，左端剩余格在 $`M`$ 内且含本原向量，保格群在本原向量上传递，原来的子格又对 $`\mathbb Z_p`$ 乘法封闭。无穷位取张量内积下半径 $`\pi^{j+1}`$ 的球。这些原区域都是紧的。除有限多处外是标准整格，按 [SCOPE.md 第 2–3 节](SCOPE.md) 先并后包，再按权取行列式，得次数 $`b`$，已除去共同的正幂。由 [HULL_ORDER.md 式 (1)](HULL_ORDER.md) 及 RAW.zh-CN.md 第 7 节，
```math
 c_0Q\ \le b\ \le U+A'\log(2)/2\ <Q<0,\qquad
 c_0=\overline{j^2}=\ell(\ell+1)/12.
```
左侧只用原生各处普通整数张量的分量包，在坏位有次数 $`-\lambda_{p,j}\log p`$，在好位有次数 0。无穷位至少有单位球的分量包。右侧使用完整保格群的上界，保留额外无穷位误差。若先在固定坐标作[共同上界定理](SCOPE.md)所列的更多操作，保留原输入且末端仍取一次包，上式仍成立。

令有限处不变，全部无穷包的半径同乘 $`\exp(-x)`$，$`x\ge0`$。按 [III 命题 3.9](https://www.kurims.kyoto-u.ac.jp/~motizuki/Inter-universal%20Teichmuller%20Theory%20III.pdf#page=115) 的归一化，新次数恰为 $`b-x`$。这样得到的是真实子包，最大者仍是 $`x=0`$ 的包。其行列式有向最大者的结构箭头，在 DESCENT.md 第 3 节的标准连通分支中。由同一个全局 $`C`$ 中同次即同构，将每一个与第 3 节 $`t=(b-x)/Q`$ 的标记配对即可。若清除了权重分母，则比较相同正幂。$`t`$ 的范围正是 $`[b/Q,\infty)`$，而 $`b/Q>1`$。**这里连全部实际子包的输出次数都不能覆盖 $`Q`$。** 其中只有最大包被要求收入全部原生输入。

此例在刚化的剧场副本中按同一公式重算，改变保格代表不影响取并。这里用全局 Picard 类配对，未声称每处原始除子的系数逐个相等，也未把局部算术环的选择推广成在遗忘算术结构后对任意向量仍然良定义的等式。这个例子允许完全一般的保格群，同时对乘子的插入和取包顺序作了具体选择。若原算法的输出在此范围外，例子没有排除它。

## 5　反对意见和精确判据

**原算法有具体来源。** [III 第 160–161 页](https://www.kurims.kyoto-u.ac.jp/~motizuki/Inter-universal%20Teichmuller%20Theory%20III.pdf#page=160) 要求 IPL 由注记 3.10.2 图中确切的逆箭头、Kummer 及评价复合得到。[第 141–144 页](https://www.kurims.kyoto-u.ac.jp/~motizuki/Inter-universal%20Teichmuller%20Theory%20III.pdf#page=141) 要求经过规定的取包、竖向校正等步骤后，在形式商的意义下闭合。第 2 节的同构给出了相关范畴内完整的伸缩自由度。第 4 节按规定顺序给出了可比的负读数。两者没有证明这个伸缩就是指定复合的效果，也没有证明上述局部集合穷尽所有 log-Kummer 可能像。第 3 节的共轭保持既有图表，未将新添加的伸缩视为原图表内一条未标出的 Kummer 箭头。[第 164–166 页](https://www.kurims.kyoto-u.ac.jp/~motizuki/Inter-universal%20Teichmuller%20Theory%20III.pdf#page=164) 和[第 185 页 (xi-h)](https://www.kurims.kyoto-u.ac.jp/~motizuki/Inter-universal%20Teichmuller%20Theory%20III.pdf#page=185) 已特别警告，不能用任意高次 Θ 函数替代原有的第一幂。

**一个有限好位就足够。** 对一条比较同构 $`\psi:A\to A'`$，取任一有限好位的局部本原元 $`1_v`$，令
```math
d_v(A)=\deg(\rho_v^{-1}(1_v))>0.
```
局部除子幺半群 $`\mathbb N`$ 的同构固定 $`1`$，故按第 2 节的比例唯一性，所有这些比值
```math
c(\psi)=d_v(A')/d_v(A)
```
均相同，并等于两端 pilot 标记之比。于是只须有一项真实输出，其中一个好位这个数不增加，即 $`c(\psi)\le1`$，便有 $`Q\le c(\psi)Q\le b`$。保住任一这样的数更会强制 $`c(\psi)=1`$。原结构中确有标准归一化，见 [I 例 3.5(i)](https://www.kurims.kyoto-u.ac.jp/~motizuki/Inter-universal%20Teichmuller%20Theory%20I.pdf#page=84)。若比较同构提升成同原有实化交换的未实化算术范畴等价，定理 6.4(iv) 也给出倍数 1。应当检验这个条件在指定复合和固定次数读数下能否成立。第 4 节的每一次重构都违反这一条件。

**同一输入与同一个待定值。** [III 第 188–191 页 (citw)、(fitw)、(etoy)、(ftoy)](https://www.kurims.kyoto-u.ac.jp/~motizuki/Inter-universal%20Teichmuller%20Theory%20III.pdf#page=188) 讨论带不同标记的两项陈述如何传到同一实线。在原文的强读法下，若同一变量 $`z`$ 同时满足 $`z=Q`$ 与 $`z\in S`$，结论当然成立。按前面构造，固定同一 $`X`$，$`f(X)=Q`$ 和 $`r_t(X)\in S`$ 可以同时成立，两边都是同一条实线上的次数，仍缺少从两项读数到同一变量的理由。[作者后续论述第 152–155、159–160 页](https://www.kurims.kyoto-u.ac.jp/~motizuki/Essential%20Logical%20Structure%20of%20Inter-universal%20Teichmuller%20Theory.pdf#page=152) 的固定胶合与覆盖同样须区分。若在形式商后还能把同一 q 标记送到真正的输出下段，问题就解决了。仅能将两个都属于输出下段的候选识别，则还需证明 q 标记本身有这样的候选。
