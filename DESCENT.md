# 第 (xi-e) 步到第 (xi-f) 步所需的整体比较

## 1　一个可以逐项验算的目标

固定 [IUT III 第 173–175 页](https://www.kurims.kyoto-u.ac.jp/~motizuki/Inter-universal%20Teichmuller%20Theory%20III.pdf#page=173) 的一套数据。令 $`Q=-|\log q|<0`$，$`B=-|\log\Theta|`$。在已得有限性之后只需讨论 $`B<0`$。设按 [第 132–134 页 (Ob3)–(Ob5)](https://www.kurims.kyoto-u.ac.jp/~motizuki/Inter-universal%20Teichmuller%20Theory%20III.pdf#page=132) 调整参考行列式，清除全部权重和幂的分母，所得总行列式对象为 $`H`$，相同倍数的 q 对象为 $`A_q`$。在同一全局实化范畴中写
```math
  \deg H=M B,\qquad \deg A_q=M Q,\qquad M>0 .
```
这里只将书中要求的规范化当作前提。若逐项保留对象，可先张量成共同的总行列式再应用以下检验。取总和之后的检验比逐项要求包含更弱。

在这个范畴的固定底上，存在一个 Frobenius 次数 1、盖恒等的箭头 $`A_q\to H`$，**当且仅当** $`Q\le B`$。它的零除子可自由选择为任何次数等于 $`M(B-Q)`$ 的有效实除子。故要修复该步，一条途径是构造这样的箭头。单独假设它存在会把目标重新写一遍。

## 2　原范畴的具体计算

以下只用与算术线丛相关的模型，保持底和各素点标号固定。[《The Geometry of Frobenioids I》定理 5.2(ii)、命题 5.5(iv)](https://www.kurims.kyoto-u.ac.jp/~motizuki/The%20Geometry%20of%20Frobenioids%20I.pdf#page=100) 给出模型和实化的公式。固定底、Frobenius 次数为 1 时，从实除子 $`\alpha`$ 到 $`\beta`$ 的箭头由
```math
 \alpha+D=\beta+b,\qquad D\ge0,\qquad b\in B_{\rm rat}
 \tag{1}
```
给出。$`D`$ 为箭头的零除子，$`B_{\rm rat}`$ 是主除子的实线性张成，在实化中已嵌入实除子群。对给定的 $`D`$，若存在箭头，它是唯一的。两个线性箭头复合时零除子相加。

- 局部的 $`B_{\rm rat}`$ 是整条实线，见 [《Frobenioids II》例 1.1](https://www.kurims.kyoto-u.ac.jp/~motizuki/The%20Geometry%20of%20Frobenioids%20II.pdf#page=7)。所以在局部实化之后，任何两个同底对象之间都有唯一的盖恒等的同构，即 $`D=0`$。要展示下述自由度只须在一个好有限处作此运算。
- 全局的 $`B_{\rm rat}=\ker\deg`$，见 [《Frobenioids I》例 6.3 与定理 6.4(i)](https://www.kurims.kyoto-u.ac.jp/~motizuki/The%20Geometry%20of%20Frobenioids%20I.pdf#page=114)。故全局 (1) 的充要条件恰为 $`\deg D=\deg\beta-\deg\alpha`$。任意非负实数都可作为某个有效实除子的次数，例如固定一处并改变其非负实系数。因此得第一节。

在实化之前还有单位和离散性的约束。特别是 [III 例 3.6(ii)，第 107–108 页](https://www.kurims.kyoto-u.ac.jp/~motizuki/Inter-universal%20Teichmuller%20Theory%20III.pdf#page=107) 用同一 $`f\in F_{\rm mod}^{\times}`$ 在各处给出箭头。下面不把实化后存在的箭头擅自提升为这种更强的箭头。

## 3　(cQ3) 有哪些连通分支

[第 141–142 页 (cQ3)、(lc-gl1)–(lc-gl3)、(fQ1)](https://www.kurims.kyoto-u.ac.jp/~motizuki/Inter-universal%20Teichmuller%20Theory%20III.pdf#page=141) 规定的对象包含一族局部对象 $`X_v`$、指向所固定目标 $`H_v`$ 的线性结构箭头（按目标自同构取轨道）、全局实化对象 $`A_X`$，以及实化局部化后的同构。取底固定、各结构箭头盖恒等的部分，并要求局部零除子 $`E_{X,v}`$ 只有有限多个非零。这个限制避免了无穷求和的问题，本文例子都在其中。按已给的局部化尺度 $`\rho_v`$ 将这些零除子合为 $`E_X`$。目标的底恒等自同构不会改变零除子。

定义
```math
 \boxed{\delta(X)=\deg A_X+\deg E_X-\deg H.}\tag{2}
```

**命题。** 在上述固定底的部分，$`\delta`$ 在每条相容态射上不变。$`X`$ 与标准对象 $`(H_v,\mathrm{id}_{H_v},H)`$ 同一连通分支，当且仅当 $`\delta(X)=0`$。这里连通指可沿有限条态射正走或反走。

**证明。** 在 $`X\to Y`$ 上，局部结构箭头相容迫使局部箭头的 Frobenius 次数为 1。局部化同构的相容性迫使全局箭头也有次数 1。设其全局零除子为 $`D`$，则
```math
 E_X=D+E_Y,\qquad \deg A_X+\deg D=\deg A_Y .
```
相减即得不变性。标准对象的值为零。反过来，若 $`\delta(X)=0`$，全局 (1) 给出零除子为 $`E_X`$ 的全局箭头 $`A_X\to H`$，配上局部结构箭头即成到标准对象的态射。实化局部的相容性由相同零除子时的唯一性保证。证毕。

更一般地，如果同底全局实化对象按实除子模型表示，可固定一个好有限处，取任意给定实次数 $`t`$ 的实除子 $`C_t`$。将 $`H`$ 改为 $`H+C_t`$ **只作全局对象**，局部结构箭头仍取 $`\mathrm{id}_{H_v}`$，局部化同构按唯一性取。这得到 $`\delta=t`$ 的对象。对任意 $`\delta(X)=t`$ 的 $`X`$，零除子为 $`E_X`$ 的箭头 $`A_X\to H+C_t`$ 如上存在，配上相同局部结构箭头，给出到该对象的态射。因此这些连通分支恰由实数 $`t`$ 分类。

**推论。** 仅仅属于拼接范畴，允许全局次数取任意实值。即使只看负次数也没有上界 $`\deg H<0`$ 的约束。忘掉局部结构箭头得到的 (fQ2) 对象中，每个全局次数都有来自 (fQ1) 的对象。若想把 *所有* 这些对象的像都视为包内的候选，并体现为 $`(-\infty,\deg H]`$，就会出错。若只选标准分支，$`\deg A_X=\deg H-\deg E_X\le\deg H`$ 确实成立。若只要求 $`\deg A_X\le\deg H`$，也可以用较弱的 $`\delta(X)\le\deg E_X`$，不必要求给定的一族结构箭头全部下降。

### 3.1　保持真正的 q 对象固定也能测试这一区别

保持 $`A_q`$ 和固定的 prime-strip 不动。在一个选定好有理素数处取各域分量上的包为 $`p^N O`$，其余处取标准包，含无穷位。按 [第 127 页 (i)](https://www.kurims.kyoto-u.ac.jp/~motizuki/Inter-universal%20Teichmuller%20Theory%20III.pdf#page=127) 这些都是合法包，亦为自身的等体积近似。按相同的行列式和幂得到 $`H_N`$，其次数随 $`N`$ 趋于 $`-\infty`$。局部取 $`\mathrm{id}_{H_{N,v}}`$，全局取 $`A_q`$，即可满足三个局部整体拼接条件。$`N`$ 足够大时全局箭头不存在。**这个试验没有证明任意给定的 $`H_N`$ 是定理 3.11 的实际输出。** 它单独检验的是 (cQ3) 中的范畴条件。

### 3.2　真正的候选本身可以满足整体条件

若 $`H'`$ 是一个具体的整体子包，其行列式由与 $`H`$ 相同的标架及归一化给出，包含 $`H'\subseteq H`$ 诱导的行列式箭头天然有一族有效零除子。取 $`A_X=\det(H')`$（包括约定的幂与调整）时，(2) 正好为零。此时不能把 $`A_X`$ 任意改成另一条实线上的点，又声称仍保持同一个具体候选。问题在于让 **$`A_q`$** 也成为这样的候选，或证明它的度有相应的上界。

## 4　固定胶合后仍须区分的两个映射

[III 第 89–91 页注记 2.4.2(iv)–(vi)](https://www.kurims.kyoto-u.ac.jp/~motizuki/Inter-universal%20Teichmuller%20Theory%20III.pdf#page=90) 用一个有序 Picard 群 $`M_{\rm Pic}\simeq\mathbb R`$ 和不同负标记 $`\eta`$ 重构不同的刚化。取任一 $`c>0`$，全局 $`x\mapsto cx`$，各局部拷贝也同乘 $`c`$，即把有限处的 $`\mathbb N\eta`$ 搬到 $`\mathbb N(c\eta)`$，同各处给定的比例映射相容。全局实化范畴上这种变换将 (1) 所有除子同乘 $`c`$，对一般 Frobenius 次数的公式也一样。反向用 $`1/c`$。这给出不同刚化之间的同构。**它不提供固定刚化的自同构。** 若必须保持同一个非零标记，在 Picard 实线上只能有 $`c=1`$。

更精确地，设固定胶合 $`g`$ 在相应 Picard 线上送 $`\eta_\Theta`$ 到 $`Q`$，某次重构 $`r`$ 送 $`\eta_\Theta`$ 到 $`\eta`$。只要这两条比较均为有序实加法群同构，则 $`r g^{-1}`$ 在目标实线上是乘以 $`c=\eta/Q`$。由连续性或有序性，这也是唯一可能的倍数。使用 [《Frobenioids I》定理 6.4(ii)](https://www.kurims.kyoto-u.ac.jp/~motizuki/The%20Geometry%20of%20Frobenioids%20I.pdf#page=114) 可直接读到同类的正比例。若 $`Q<0`$ 且 $`\eta\le B`$，只需其中一次有 $`c\le1`$ 即推得 $`Q\le\eta\le B`$。特别地，若闭环是在保留刚化的意义下成立，则 $`c=1`$。若闭环仅在某种商中成立，则必须说明这个商如何约束 $`c`$。

[第 129–131 页注记 3.9.5(v)–(vi)](https://www.kurims.kyoto-u.ac.jp/~motizuki/Inter-universal%20Teichmuller%20Theory%20III.pdf#page=130) 的集合商把 $`S`$ 压成一点，保持外部各点不动。设 $`S=(-\infty,B]`$。对 $`\eta\in S`$ 与给定 $`Q`$，两点在商中的像相同当且仅当 $`Q\in S`$。所以若能独立构造经该商后两点确实相同的比较，论证即完成。仅说明两个都位于 $`S`$ 内的非空集合在商中有相同的像，尚不能把 $`Q`$ 放进 $`S`$。同样，从 (fQ1) 中抽象的局部化同构直接识别两者，会遇到第三节的严格反例。

## 5　原文的最强解释与尚未解决的问题

[III 第 143–144 页](https://www.kurims.kyoto-u.ac.jp/~motizuki/Inter-universal%20Teichmuller%20Theory%20III.pdf#page=143) 说闭环容许形式商的不确定性。[第 182–185 页](https://www.kurims.kyoto-u.ac.jp/~motizuki/Inter-universal%20Teichmuller%20Theory%20III.pdf#page=182) 先讲 IPL、SHE、APT，随后把固定输入数值下仍可执行的构造，视为该同一输入数值的近似构造。[第 189–191 页 (fitw)、(etoy)、(ftoy)](https://www.kurims.kyoto-u.ac.jp/~motizuki/Inter-universal%20Teichmuller%20Theory%20III.pdf#page=189) 以同一符号给出两项约束。在逻辑上需区分以下两种情况。

1. 固定同一实变量 $`x`$，同时有 $`x=Q`$ 和 $`x\le B`$。当然推出 $`Q\le B`$。这里必须证明两条运算在同一尺度上约束同一实变量。
2. 固定同一输入 $`X`$，同时有 $`f(X)=Q`$ 和 $`r(X)\le B`$。即使两种运算在同一实线上取值、$`r`$ 可由 $`f`$ 构造，也不够。取 $`Q=-1`$，$`r(X)=2f(X)=-2`$，$`B=-3/2`$ 即可看出。该例只检验逻辑强度。

[作者后续解释 §3.10，Stp4 至 Stp8、FxGl 与 Englf](https://www.kurims.kyoto-u.ac.jp/~motizuki/Essential%20Logical%20Structure%20of%20Inter-universal%20Teichmuller%20Theory.pdf#page=150) 要求保持原胶合，并依次扩大左边可行范围。固定胶合确实保留了原来的对应，扩大左端也保留原来的左端像。[同文例 3.10.2(ii)](https://www.kurims.kyoto-u.ac.jp/~motizuki/Essential%20Logical%20Structure%20of%20Inter-universal%20Teichmuller%20Theory.pdf#page=159) 可用来逐项检验何时得到右端也被覆盖。若“覆盖右端”已经作为额外条件给出，则不能拿不满足该条件的抽象例子反驳它。真正有待证明的是从所给结构中得到这条条件。

本篇的肯定结论是原始拼接对象条件在固定底上的精确分支计算。未判定完整的多径向算法是否已借助别的结构限制到合适的分支，也未构造违反数值不等式的原始数据。


## 6　同一真实目标上的检验，含全部拉回

本节既不改变目标包 $`H`$，也不改变输入 $`A_q`$ 的同构类。按 [III 第 141–143 页](https://www.kurims.kyoto-u.ac.jp/~motizuki/Inter-universal%20Teichmuller%20Theory%20III.pdf#page=141)，用 $`C_1,C_2`$ 分别记 (⊼fQ1)、(⊼fQ2)，$`F:C_1\to C_2`$ 忘掉结构多态射。用第 3 节的固定底部分。只在一个有限好位 $`v`$ 操作。模型中可用给定的分裂取一个有正零除子 $`D_v`$ 的线性自态射 $`s:H_v\to H_v`$。由局部化尺度得正的全局次数 $`d>0`$。对任意全局对象 $`A`$ 和整数 $`n\ge0`$，取
```math
 X_n(A)=\left(\{(H_w,[\mathrm{id}])\}_{w\ne v},
       (H_v,[s^n]), A,\text{实化局部化同构}\right).
```
这是真正固定的目标 $`H`$ 和 (lc-gl1) 至 (lc-gl3) 条件内的对象。由实化局部同构的唯一性可得
```math
 F X_n(A)=F X_0(A),\qquad
 \delta(X_n(A))=\deg A-\deg H+nd. \tag{3}
```
在 $`A=A_q`$ 时，输入及每个底层局部对象都未变，$`\delta`$ 可以趋于正无穷。不论所求不等式本身是否成立，总有这样的提升不允许将指定的结构箭头下降成一个全局箭头。

**拉回与单位。** 由 CQU.md 式 (1)、(2)，各 $`n`$ 的局部拉回塔的垂直稳定子相同，底态射及其与拉回相容的作用也相同。按该文第 5 节的外部解释，真实单位模、Galois 作用及其全部指定的 Kummer 整格可以保持原样，每一支结构箭头都等变。它们不强制 (3) 为零。进一步，在任一处只改变全局对象而保持所有局部结构箭头不变，实化局部化同构仍存在，因此局部相容数据也不强制 $`\deg A\le\deg H`$。这没有任意移动真正输入的标记。第一种操作只改变同一 $`A_q`$ 的提升，第二种操作检验投影至局部的数据能否检测全局次数。

**商上的精确反例。** 令 $`b=\deg H`$，$`\pi_b:\mathbb R\to\mathbb R/(-\infty,b]`$ 为 [III 第 129–130 页](https://www.kurims.kyoto-u.ac.jp/~motizuki/Inter-universal%20Teichmuller%20Theory%20III.pdf#page=129) 的集合商。不能将全部 $`C_1`$ 的像压到 $`\pi_b(b)`$，甚至不能要求 $`\pi_b\deg`$ 在 $`F`$ 下每个 $`C_1`$ 连通分支的像上为常数。取 $`\deg A=b-d/2`$，令 $`A'=A+D`$，其中 $`D`$ 是 $`D_v`$ 所定的全局有效除子。实际有相容箭头
```math
 X_1(A)\longrightarrow X_0(A')
```
局部在 $`v`$ 取 $`s`$，在别处取恒等，全局用零除子为 $`D`$ 的箭头，实化后的方块由零除子相同而交换。但 $`\pi_b(b-d/2)\ne\pi_b(b+d/2)`$。若 $`b<0`$ 而要求所有次数均负，可将 $`d`$ 选小于 $`-2b`$。若有限位的格步长过大，直接用无穷位的非负实除子即可。另一种不动有限步长的作法是把两次幂一起提升到足够大的 $`M`$，再于有限处取一步。更一般地，两种提升 (3) 给出跨分支的同一 $`C_2`$ 像，合并分支后至少会把任意 $`x`$ 与 $`x+d`$ 识别。若允许无穷位的全部正步长，会把全部实数识别。

这里的反例针对把全部结构箭头视为应被取商识别的资料。[第 142 页](https://www.kurims.kyoto-u.ac.jp/~motizuki/Inter-universal%20Teichmuller%20Theory%20III.pdf#page=142) 刻意区分形式图表商与集合商，并没有明说取全范畴的连通分支商。只把一对范畴和函子作为形式图表保存，当然不存在这个矛盾。反例的作用是指出，从这个图表走向指定的数值商时，不能把全部提升都当作包内候选。若限制为可从真实整体子包分解得到的对象，第 3.2 节给出正确分支。再次须证明 $`A_q`$ 也满足所需数值条件。单单存在不合适的提升不能排除合适提升的存在。

## 7　改变 q 端幂的量词

[III 注记 3.11.1(ii)](https://www.kurims.kyoto-u.ac.jp/~motizuki/Inter-universal%20Teichmuller%20Theory%20III.pdf#page=159) 和 [注记 3.12.1(ii)](https://www.kurims.kyoto-u.ac.jp/~motizuki/Inter-universal%20Teichmuller%20Theory%20III.pdf#page=186) 讨论只把 q 端改为 $`q^\lambda`$，$`\lambda\in\mathbb Q_{>0}`$。若所有 $`\lambda`$ 都用同一个端点 $`B`$，则全部广义结论 $`\lambda Q\le B`$ 等价于 $`B\ge0`$。然而作者第 174 页的 $`B<0`$ 是为证明原不等式所作的无损假设，没有断言存在这样一组数据。也须分别核对改胶合后定义的 $`B_\lambda`$ 和 $`B`$ 是否相同。此处没有用此极限推出矛盾，亦未用 [第 185 页 (xi-h)](https://www.kurims.kyoto-u.ac.jp/~motizuki/Inter-universal%20Teichmuller%20Theory%20III.pdf#page=185) 排除的高次 Θ 函数。


## 8　不预先假设局部族有限支撑

按 [I 例 3.5(i)](https://www.kurims.kyoto-u.ac.jp/~motizuki/Inter-universal%20Teichmuller%20Theory%20I.pdf#page=84)，这里全局实化底可取单态射范畴，各处局部实化的除子幺半群为常值，按给定尺度识别为 $`\mathbb R_{\ge0}`$。只在前述各底固定的部分取连通分支。令 $`E_X`$ 是所有局部零除子值的族，暂不作无穷和。

在未额外限制为特殊子包的 (lc-gl1) 到 (lc-gl3) 范畴中，同一连通分支的充要条件是
```math
 E_X-E_Y\text{ 有有限支撑},\qquad
 \deg A_X-\deg A_Y+\deg(E_X-E_Y)=0 .\tag{4}
```
一条态射已给出必要性，因为全局除子有有限支撑。有限条有向或逆向的路径仍有这个性质。反之，有限处逐个选择 $`X_v,Y_v`$ 中零除子较小的一方作为 $`Z_v`$。相等时任选。较大一方有相容箭头到较小一方，见 CQU.md 式 (2)，只需从两条结构箭头相减。这里有限处使用同底局部除子线序和有理函数坐标，参见 [FrdII 第 63 页](https://www.kurims.kyoto-u.ac.jp/~motizuki/The%20Geometry%20of%20Frobenioids%20II.pdf#page=63)。无穷处直接用目标 $`H_v`$ 及恒等结构，取原来的各支结构箭头，避免在实化之前跨越不同底对象类型。于是 $`D_X=E_X-E_Z`$ 和 $`D_Y=E_Y-E_Z`$ 都是有效且有限支撑的。取 $`A_Z=A_X+D_X`$，由式 (4) 得 $`\deg A_Z=\deg A_Y+\deg D_Y`$。第 2 节的同底实化模型给出 $`A_X\to A_Z\leftarrow A_Y`$ 所需的全局箭头，局部化相容性由同零除子的唯一性成立。得 $`X\to Z\leftarrow Y`$。

所以对有限支撑部分，第三节的分类无需任何放松。对无限支撑部分还要记住局部族模有限支撑的类，再在各类中选一个参考值，按式 (4) 取相对次数。这一计算没有把预先指定的实际 $`q`$ 数据放进标准分支。
