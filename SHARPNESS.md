# 常数能否独立于辅助素数

以下给出两个族。第一个族满足 IUT I 初始条件，达到 EXCESS.md 中用原生成元估计的渐近常数。第二个族还满足 IUT IV 定理 1.10 的附加算术条件。全部量词都是先固定 $`\ell`$，再选任意大的高度，最后令 $`\ell`$ 趋于无穷。两个族都不构成推论 3.12 的反例。

## 1　比较的三个量

两族的 $`J`$ 都是有理数。取 $`h=h(J)`$，$`A'=(\ell+1)/4`$，$`A=A'+1`$，$`m=(\ell-1)/2`$，$`Q=-Q_* /(2\ell)`$。

- $`B_G`$ 只按 GENERATOR.md 的 (G) 中的原生成元及所有允许的局部绝对群自同构取极大整环包。在这个量的定义中允许全体此类自同构，在无穷处只用单位投影。该量本身的计算不依赖 (G) 属于原文的判断。有 (G) 和相同体积归一时 $`B_G\le B`$。
- $`B`$ 是原文要求的量。
- $`B_U`$ 用 [IUT IV 第 27–30 页 (v)–(vii)](https://www.kurims.kyoto-u.ac.jp/~motizuki/Inter-universal%20Teichmuller%20Theory%20IV.pdf#page=27) 所用容器的上界。只有使用相应的 (Ind3) 包含时才推断 $`B\le B_U`$。下文不使用 IV 中由 3.12 得出的最终高度不等式。

在选中位 $`p`$，设上层域分歧指数 $`E`$ 满足 $`E\le p-2`$，令 $`a_j=j^2 q_p/(2\ell)`$，假设每个 $`a_j`$ 都非整数，$`E\ge\ell`$。假定 $`p>\ell+1`$。记 $`t_j=j+1`$。则 $`B_G`$ 的该处分量对每个 $`j`$ 的系数为
```math
 t_j(1-1/E)-\lceil a_j\rceil .\tag{1}
```
确实 $`L=\pi^{1-E}O`$，$`1,p^{-\lceil a_j\rceil}\theta_j`$ 都在 $`L`$ 且模 $`pL`$ 非零，故格保持给出上界。该处没有 $`\mu_p`$，由 WILD.md 第 2 节或 GENERATOR.md 第 4、8 节，因 $`m+1<p`$，可用同一个群自同构把全部这些向量送到最低赋值。该纯张量在每个简单分量上都取到同一最低赋值，给出等号。

在 [IV 命题 1.4(iii)](https://www.kurims.kyoto-u.ac.jp/~motizuki/Inter-universal%20Teichmuller%20Theory%20IV.pdf#page=13) 的容器取 $`I^*=\varnothing`$，$`d_I=t_j(1-1/E)`$，$`a_I=-b_I=t_j/E`$，则 $`\lfloor a_j-d_I-a_I\rfloor-b_I=\lfloor a_j\rfloor-t_j+t_j/E`$。保留取整给出 $`B_U`$ 的系数
```math
 t_j(1-1/E)-\lfloor a_j\rfloor .\tag{2}
```
这一对容器每个标号恰差 $`\log p`$。原文下一行较粗的 $`+1`$ 上界会损失一部分信息。

以下总取 $`\ell>13,\ \ell\equiv5\bmod12`$ 的素数。可取无穷多个，因若 $`P`$ 为有限个这种素数的乘积，则 $`(2P)^2+1\equiv2\bmod3`$，且每个素因子都为 1 模 4，故至少一个是新的此类素数。因 $`-1`$ 为模 $`\ell`$ 的平方，若 $`a_j=v j^2/\ell`$，$`v\in\mathbb Z,\ell\nmid v`$，小数部分的均值**精确为 $`1/2`$**。故式 (1)、(2) 对 $`j`$ 取平均后分别为
```math
 A(1-1/E)-\tfrac12-A' q_p/6,\qquad
 A(1-1/E)+\tfrac12-A' q_p/6.\tag{3}
```
若 $`E=c\ell`$，扣去 $`A'`$ 这项基准后，两个非极点阶部分分别为 $`\tfrac12-A/(c\ell)`$ 和 $`\tfrac32-A/(c\ell)`$。这是下文常数不同的来源。

## 2　先实现原生成元的 $`1/6`$

### 2.1　点与原始资料

考虑椭圆曲线 $`Y^2=X^3-2`$ 及其点 $`P=(3,5)`$。$`P`$ 的阶无限，例如在 5、7 的好约化群的阶为 6、7，剩余特征以外的扭点约化单射足以排除所有素数阶有理扭点。固定 $`\ell`$，取无穷多不同的倍点在实位和所有 $`p\le\ell+1`$ 的位置同时接近 $`P`$。这只用有限个紧拓扑群的乘积中有一列互不相同的倍点趋向同一个点，取适当的两两差趋向零再加 $`P`$。写
```math
 x=a/c^2,\qquad y=b/c^3,\qquad a^3-b^2=2c^6,\quad c>0 .
```
此形状由 $`x`$ 在非整位置上 $`3\nu_p(x)=2\nu_p(y)`$ 得出。三个整数两两互素，2 处 $`a,b`$ 均为奇数，$`c`$ 没有 $`p\le\ell+1`$ 的素因子。可令 $`x,y`$ 在实位有正的上下界，故 $`c`$ 无界。令
```math
 \mathcal E:\ Y^2=X^3-3aX-2b,\quad
 \mathcal E_0:\ Y^2=X^3-9X-10,\quad
 F=\mathbb Q(i,\mathcal E[6],\mathcal E_0[5]),\quad K=F(\mathcal E[\ell]).
```
于是 $`\Delta=3456c^6,\ J=864x^3,\ h=6\log c+O(1)`$。$`F/\mathbb Q`$ 正规，次数整除 $`2\cdot6\cdot48\cdot480`$，素于 $`\ell`$。在 $`p\ne3`$ 时满 3 扭点保证半稳定，见 [IV 命题 1.8(v)](https://www.kurims.kyoto-u.ac.jp/~motizuki/Inter-universal%20Teichmuller%20Theory%20IV.pdf#page=19)。在 3 处把 $`(x,y)`$ 取足够接近 $`(3,5)`$，则 $`Y^2=X^3-3xX-2y`$ 的满 5 扭点有理于 $`\mathbb Q_3(\mathcal E_0[5])`$，因为特征零的乘 5 是 étale，每个 5 扭点可逐个用 Hensel 引理延拓。$`c`$ 为 3 进单位，在 $`\mathbb Q_3(i)`$ 中有平方根。用 $`(X,Y)\mapsto(cX,c\sqrt c Y)`$ 就回到 $`\mathcal E`$，故 3 处也半稳定。

选中所有 $`p\parallel c`$ 的位置。下文说明其非空。每处模型已在 $`\mathbb Q_p`$ 乘法约化，Tate 参数有阶 6。通过至多非分歧二次扩张可使之分裂，添加 6 扭点不引入分歧，$`\mathcal E_0`$ 在这里好约化。故 $`F`$ 在此处非分歧，$`K`$ 的绝对分歧指数恰为 $`\ell`$。$`p\mid c`$ 的其余位置也有 $`F`$ 非分歧，$`K`$ 分歧指数为 1 或 $`\ell`$。未选中的实际坏约化不违背 [IUT I 定义 3.1(b)](https://www.kurims.kyoto-u.ac.jp/~motizuki/Inter-universal%20Teichmuller%20Theory%20I.pdf#page=61)。

在 13 上 $`\mathcal E`$ 是 $`\mathcal E_0`$ 的至多二次扭曲。$`\mathcal E_0(\mathbb F_{13})`$ 有 16 个点，故迹为 $`-2`$，Frobenius 特征多项式判别式为 $`-48`$，扭曲不改判别式。$`\ell\equiv2\bmod3`$ 时 $`-3`$ 非平方，由 $`X^2+X+1`$ 不可约即得。因此模 $`\ell`$ 表示不可约。选中位给出非平凡幺幂惯性。共轭到另一条不动线后，两个幺幂子群生成 $`\mathrm{SL}_2`$，且各幺幂元限制到 $`F`$ 时仍在像中，因为 $`[F:\mathbb Q]`$ 素于 $`\ell`$。大素数极点还排除 [Explicit estimates 命题 2.1](https://www.kurims.kyoto-u.ac.jp/~motizuki/Explicit%20estimates%20in%20IUTeich.pdf#page=21) 中的核例外。与 GALOIS.md 第 4 节相同，用 $`\mathrm{SL}_2`$ 在非零泛函上的传递性独立选取每个坏位的提升，匹配同一个全局循环商和已固定的尖点。

### 2.2　使用 OpenAI 的有效 abc

对三元组 $`b^2+2c^6=a^3`$ 取 [OpenAI 的有效 abc](https://github.com/openai/math/blob/main/preprints/The-abc-conjecture-December-11-2026/build/main.tex#L120-L150)。给定任意大的正整数 $`N`$，每个 $`\ell`$ 取 $`\varepsilon=\ell^{-N}`$，取 $`c`$ 使 $`a^3`$ 超过相应明确的高度阈值并且 $`\log c\ge \ell^{2N}`$。有
```math
 \frac{6\log c+O(1)}{1+\varepsilon}
 \le \log\operatorname{rad}(2abc)
 \le 5\log c+\log\operatorname{rad}(c)+O(1).
```
故
```math
 0\le\log c-\log\operatorname{rad}(c)=O(\ell^{-N}\log c+1).
```
$`v_p(c)\ge2`$ 的所有项即使计重数也至多为右端两倍。因此选中位非空，且
```math
 R_*:=\sum_{p\parallel c}\log p=\log c+O(\ell^{-N}\log c+1),\qquad Q_*=6R_* .
```

### 2.3　达到常数

在每个选中位置用式 (3)，$`E=\ell,q_p=6`$。减去 $`Q`$ 的份额后，$`B_G-Q`$ 在该处的系数为
```math
 A(1-1/\ell)-1/2-A'+3/\ell=1/4+7/(4\ell).
```
$`p^2\mid c`$ 的未选中位置对 $`B_G/A'`$ 贡献至多 $`\alpha\log p`$，$`\alpha=A/A'`$。其余除了 $`2,3,5,\ell`$ 都无分歧且未选中，贡献为 0。这四个位置合计为 $`O(\log\ell)`$，因为 $`[K:\mathbb Q]\ll\ell^4`$，且由 LOCAL.md 的主单位对数首层，格内最坏的负赋值至多 $`\nu_p(2p)+\log_p E`$。合并得
```math
 \boxed{\frac{B_G-Q}{A'h}=
 \frac{\ell+7}{6\ell(\ell+1)}+O(\ell^{-N}).}\tag{4}
```
可取任意 $`N\ge3`$，每次随 $`N`$ 调整所取高度。这说明 EXCESS.md 式 (10) 的 $`1/(6\ell)`$ 在只用这些局部像并保留截断误差时有实质来源。为正面核对，$`J/1728=a^3/(2c^6)`$ 的三标记截断计数与 $`h`$ 之差确为 $`O(\ell^{-N} h+1)`$，这是同一个 abc 估计与平凡上界的结果。$`\log\ell/h=o(1/\ell)`$。因此对于 $`B_G`$ 不能把该式的首项常数改为绝对大于 $`1/6`$ 的数。

此处未要求 $`F`$ 由当前 $`\mathcal E`$ 的满 15 扭点给出，故不从 IV 定理 1.10 的全局结论推断上界。也未把 $`B_G`$ 自动等同 $`B`$。


### 2.4　可以固定数域

在每个 $`p\ge5`$，$`\mathcal E[6]`$ 在好约化时非分歧，在乘法约化时也非分歧，因为极点阶是 6 的倍数。故 $`\mathbb Q(\mathcal E[6])`$ 只可能在 2、3 分歧，次数整除 $`6\cdot48`$。以不同理想指数的标准界和 Hermite–Minkowski 有限性，只有有限多个可能的域。选子列即可固定 $`F`$。甚至可以同时采用这些域和 $`\mathbb Q(i,\mathcal E_0[5])`$ 的合成，仍在 $`p\ge7`$ 非分歧且次数只有 2、3、5 三种可能的素因子。上述构造对固定的这个 $`F`$ 仍成立。

单边上界还可以独立于 abc。先取一个充分接近 $`P`$ 于实及 $`2,3,5,13`$ 的倍点 $`P_0`$，其分母 $`c_0>1`$。对 $`\ell>c_0`$ 且 $`\ell>13`$ 按上法逼近 $`P_0`$，令所有 $`p\le\ell+1`$ 上 $`v_p(c)=v_p(c_0)`$。选中全部 $`p\mid c,\ \ell\nmid v_p(c)`$，此集合含 $`c_0`$ 的素因子。它给出幺幂惯性。可先将 $`P_0`$ 取为有一个充分大素数极点的倍点，例如先要求它在所有有界小素数都足够接近 $`P`$。对 $`p>\ell+1`$，若 $`\ell\mid v_p(c)`$，则 $`K`$ 也非分歧，$`B_G`$ 在此为零。否则式 (3) 的净系数成为
```math
 1/4+7/(4\ell)-(A'-3/\ell)(v_p(c)-1)
 \le (1/4+7/(4\ell))v_p(c).
```
余下有贡献的小位置个数有界，极点阶固定，负位移可不计，上界为 $`O_{P_0}(\log\ell)`$ 对 $`(B_G-Q)/A'`$ 而言，因 $`\theta_j`$ 的赋值非负，属于 $`L`$。这给出式 (4) 的单边上界加 $`O_{P_0}(\log\ell/h)`$。要同时使截断误差可忽略，仍用前节的 abc 论证。

## 3　满足 IV 定理 1.10 附加条件的族

现在给出另一族，[IUT IV 定理 1.10 的假设见第 22 页](https://www.kurims.kyoto-u.ac.jp/~motizuki/Inter-universal%20Teichmuller%20Theory%20IV.pdf#page=22)。先取奇素数到某个不断增大的阈值的乘积 $`m_0`$，包括 3、5。取上述同余类中的素数 $`\ell`$ 充分大，$`\ell>m_0`$。令 $`k=m_0\cdot3^r`$，$`r\ge0`$ 使
```math
 \ell/3\le\varphi(k)<\ell,\qquad
 15\mid k,\quad \ell\nmid k,\quad
 k/\ell\longrightarrow\infty,\quad k<\ell^2.
```
最后两项利用 $`\prod_{3\le p\mid m_0}(1-1/p)^{-1}\to\infty`$，且此乘积小于 $`m_0`$。发散性直接由展开得到所有奇数的调和和下界。

### 3.1　一次同余筛

固定 $`\ell,k`$。取 $`M=4\prod_{3\le p\le\ell^2}p`$，积按素数。对充分大 $`X`$，可取 $`b\in[X,2X]`$，$`b\equiv-1\bmod M`$，使
```math
 a=3b+4,\qquad u=a^k,\qquad v=b^k,\qquad z=u-v
```
满足 $`abz`$ 中任一素数的指数都小于 $`\ell`$。注意这里 $`abz`$ 用 $`a,b`$，并未给 $`u,v`$ 的指数作这个断言。事实上 $`a,b`$ 互素，$`a\equiv1\bmod M,\ z\equiv2\bmod M`$。对 $`p>\ell^2`$，$`p^\ell\mid abz`$ 只可能涉及至多 $`k+2`$ 个模 $`p^\ell`$ 的 $`b`$ 类。因为在 $`p\mid z`$ 时 $`b`$ 为单位，$`3+4/b`$ 为 $`k`$ 次单位根，且 $`p\nmid k`$，逐层提升唯一。

关键在于这里 $`k`$ 可以超过 $`\ell`$。将 $`z`$ 写成齐次圆分多项式 $`\prod_{d\mid k}\Phi_d(a,b)`$。因 $`p\nmid k`$，每个这样的素数至多整除其中一个因子。又
```math
 |\Phi_d(a,b)|\le(a+b)^{\varphi(d)}
 \le(9X)^{\varphi(k)} .
```
所以需排除的素数至多为 $`(9X)^{\varphi(k)/\ell}`$。总共排除的 $`b`$ 的个数至多
```math
 (k+2)\frac{X}{M}\sum_{n>\ell^2}n^{-\ell}
     +O_\ell(X^{\varphi(k)/\ell})<X/(2M)
```
当 $`X`$ 充分大时成立。故有任意大的可用 $`X`$。于是 $`uvz`$ 的每个奇素因子大于 $`\ell^2`$，其指数均素于 $`\ell`$，且 $`v_2(uvz)=1`$。

### 3.2　初始数据

取 $`\lambda=u/v`$，
```math
 \mathcal E:\ Y^2=X(X-1)(X-\lambda),\qquad
 F=\mathbb Q(i,\mathcal E[15]),\qquad K=F(\mathcal E[\ell]).
```
此处 $`X`$ 在曲线方程中是坐标。模域和二扭点域都是 $`\mathbb Q`$，$`F`$ 正规且次数素于 $`\ell`$，满 3、5 阶扭点保证处处半稳定。选全部 $`p\mid uvz`$ 的奇素数，Tate 参数在 $`\mathbb Q_p`$ 的阶为 $`2v_p(uvz)`$，在 $`F`$ 中仍素于 $`\ell`$。除这些位置及 2 外为好约化。3 上 $`\lambda\equiv-1`$，曲线有 4 点，迹为零，$`T^2+3`$ 在模 $`\ell`$ 下不可约。非平凡幺幂、满像、核和尖点条件与第 2 节同理。因而这组资料还纳入 IV 定理 1.10 指定的范围。

$`p\parallel z`$ 且 $`p`$ 奇时在 $`\mathbb Q_p`$ 为乘法约化，$`E=15\ell`$。其余奇极点处 $`\ell\le E\le30\ell`$，后者由至多作二次扭曲后乘法约化及添加 $`15\ell`$ 扭点立得。$`p\mid v`$ 时不能把 Legendre 模型直接当成整的 Frey 模型而忽略扭曲。$`p>\ell^2`$ 时在当前极限可用 $`E\le p-2`$。于是式 (3) 对所有这些位置都适用。

### 3.3　平均后给出两个不同的首项常数

令 $`R=\log\operatorname{rad}(uvz/2)`$。有
```math
 h=6k\log X+O(k),\qquad
 Q_*=2\log(uvz/2)=6k\log X+O(k),\qquad
 R\le k\log X+O(k+\log X).
```
取 $`\log X\gg\ell^3`$，再取 $`u`$ 大于有效 abc 取 $`\varepsilon=1/\ell^2`$ 的阈值。对 $`v+z=u`$ 应用该定理得到
```math
 0\le Z:=\log(z/2)-\log\operatorname{rad}(z/2)
 \le \log(ab)+\log(z/u)+\frac{\log u}{\ell^2+1}.
```
因此 $`Z=O(\log X+k\log X/\ell^2)=o(h/\ell)`$，$`R=Q_*/6+o(h/\ell)`$。除奇素数 $`p\parallel z`$ 外，奇极点的**支撑总权**至多为 $`\log(ab)+Z=o(h/\ell)`$。这些位置计重数的极点贡献可能占很大比例，故先对所有素数保留式 (3) 的 $`-A'q_p/6`$，只在其余部分略去对应的小量。

在 $`2,3,5,\ell`$ 处，$`\log E=O(\log\ell)`$，且 $`q_p=0`$ 表示未选中。这些位置的合计贡献对 $`B_G/A'`$ 为 $`O(\log\ell)`$。对 $`B_U/A'`$ 同样成立，由 IV 第 28 页逐项的不同理想与 $`\log E`$ 界，或由 $`d_p\le1+\nu_p(E)`$ 及 IV 命题 1.4(iii) 得到。其他非极点未分歧，无穷处的上界为 $`O(1)`$。因为 $`Q_*/(2\ell A')=O(h/\ell^2)`$，对式 (3) 求和有
```math
 \boxed{
 \frac{B_G-Q}{A'}=\left(\frac{29}{90}+o(1)\right)\frac h\ell,\qquad
 \frac{B_U-Q}{A'}=\left(\frac{89}{90}+o(1)\right)\frac h\ell .}\tag{5}
```
常数分别由 $`(2-1/15)/6`$ 和 $`(6-1/15)/6`$ 得到。若不使用 abc 而只需这两个量的上界，直接用 $`R`$ 的平凡上界，且 $`p\mid u`$ 或 $`p\mid v`$ 时支撑权 $`O(\log X)`$，$`p\mid z`$ 时 $`E\le15\ell`$，已经足够。

**限度。** 若 (G) 与 IV 第 27–30 页的上界读法同时成立，则在这族数据上 $`B`$ 的对应系数在 $`29/90-o(1)`$ 与 $`89/90+o(1)`$ 之间。没有宣称两端相同。两族分别排除了在原生成元模型或在 IV 容器内得到独立于 $`\ell`$ 的正比例 $`h`$ 余量。它们都不能排除更精细、能随输入控制 abc 亏损的推理。
