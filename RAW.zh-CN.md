# 对 IUT III 推论 3.12 与 IV 定理 1.10 证明的数值相容性检验

[English](RAW.md) · **简体中文** · [中文索引](README.zh-CN.md) · [研究报告](REPORT.zh-CN.md) · [复算说明](REPRODUCING.zh-CN.md)

本研究稿未经外部同行审查。第 4 节的全区间验算已经在 A、B 两组通过。按第 1 节对原文的解读，两项估计存在数值冲突。仅凭这一点无法确定问题在 III 还是 IV。

## 1　必要条件

$`Q`$ 表示望月新一的 $`-|\log(q)|`$，$`B_\Theta`$ 表示 $`-|\log(\Theta)|`$。后者由原文定义为有符号的对数体积。要检验的是下面两个主张能否同时成立。

- [IUT III，推论 3.12，第 173–174 页](https://www.kurims.kyoto-u.ac.jp/~motizuki/Inter-universal%20Teichmuller%20Theory%20III.pdf#page=173) 给出下界 $`Q\le B_\Theta`$。
- [IUT IV，定理 1.10 证明的步骤 (iv)–(vii)，第 26–30 页](https://www.kurims.kyoto-u.ac.jp/~motizuki/Inter-universal%20Teichmuller%20Theory%20IV.pdf#page=26) 为同一个体积给出逐处上界。本文只用第 28 页开头所指的**最右端分式理想的体积**。计算中无需重新界定“可能像”，也无须假设它们全在第 27 页的某个中间格内。

具体地，取模域 $`\mathbb Q`$，$`m=(\ell-1)/2`$，$`j=1,\ldots,m`$，$`n=j+1`$。每个有理素数 $`p`$ 上只有一个模域位置，故 IV 第 27 页的元组只是这个位置重复 $`n`$ 次。选中完备域记为 $`k`$，$`O=O_k`$，$`e=e(k/\mathbb Q_p)`$，$`d=v_p(\mathfrak D_{k/\mathbb Q_p})`$，归一化为 $`v_p(p)=1`$。$`J`$ 为椭圆曲线的 $`j`$ 不变量。令 $`q_p=\max(0,-v_p(J))`$，本例全部极点都选为坏位。按 [IV 第 9–10、13 页，命题 1.1、1.2、1.4](https://www.kurims.kyoto-u.ac.jp/~motizuki/Inter-universal%20Teichmuller%20Theory%20IV.pdf#page=10)，令
```math
 a_p=\begin{cases} 2,&p=2,\\ \lceil e/(p-2)\rceil/e,&p>2,\end{cases}
 \quad b_p=\lfloor\log_p(pe/(p-1))\rfloor-1/e,\quad
 \lambda_{p,j}=q_p j^2/(2\ell).
```
在 $`K`$ 上分歧的有理素数处，令 $`\widetilde R`$ 为 $`O^{\otimes_{\mathbb Z_p}n}`$ 的整闭包。IV 所用最右端理想为
```math
 D_{p,j}=p^{\lfloor\lambda_{p,j}-n(d+a_p)\rfloor-nb_p}\widetilde R.
```
分数次幂仅指每个分量上的赋值下界。各分量都含 $`k`$ 的拷贝，指数在 $`e^{-1}\mathbb Z`$ 内。对 $`r\in e^{-1}\mathbb Z`$，每个分量上乘一个赋值为 $`r`$ 的元，取 $`e`$ 次幂后即为乘 $`p^{er}`$ 再乘单位。单位保持整数环，Haar 模数乘法性给出原归一化体积位移 $`-r\log p`$。由 $`\mu(\widetilde R)=0`$ 和 $`\mu(p\,\widetilde R)=-\log p`$，其体积恰为
```math
 W_{p,j}:=\big(-\lfloor\lambda_{p,j}-n(d+a_p)\rfloor+nb_p\big)\log p .
 \tag{1}
```
其余有限处令 $`W_{p,j}=0`$，无穷处令 $`W_{\infty,j}=n\log\pi`$。IV 第 28 页开头说计算上述右端的体积上界就给出所求全纯包的体积上界，第 29、30 页给另两类位置的上界。合起来，只需
```math
 B_\Theta\le U:=\sum_{p\le\infty}\frac1m\sum_{j=1}^m W_{p,j}.
 \tag{2}
```
[III 命题 3.9，第 115–117 页](https://www.kurims.kyoto-u.ac.jp/~motizuki/Inter-universal%20Teichmuller%20Theory%20III.pdf#page=115) 指定乘 $`p`$、乘 $`\exp(1)`$ 的位移、按标号取平均和跨处求和。IV 第 26–30 页按同一规则计算。第 28 页说可用右端体积上界，随后举出一个。第 29 页步骤 (vi) 和第 30 页步骤 (vii) 在明确包含之后用相同的推理，第 30 页步骤 (viii) 将各地上界相加。另有一项不需要使用 (1) 的精确值。按 [IV 第 14 页，命题 1.4(iii) 证明最后一组公式](https://www.kurims.kyoto-u.ac.jp/~motizuki/Inter-universal%20Teichmuller%20Theory%20IV.pdf#page=14)，作者对同一个右端体积列出的第一个上界正是
```math
 W_{p,j}\le\big(-\lambda_{p,j}+n(d+a_p+b_p)+1\big)\log p .
 \tag{2a}
```
下文 B 组 $`f=1`$ 的一行只需把 (2a) 用于全部分歧位置，其他位置照第 29–30 页。

**必要条件是 $`Q\le U`$。** 这两个端点全由通常的数域和局部域算术确定，已经消去抽象的 $`B_\Theta`$。为允许无穷处的整个 Hermitian 张量球相对于复直和范数有 $`2^{(n-1)/2}`$ 的半径因子，下文还把右端增至 $`U+\frac{A'}2\log 2`$，其中 $`A'=(\ell+1)/4=\operatorname{avg}(n-1)`$。

这里检验的 (2) 在 IV 证明中出现于多次放宽之前。IV 定理 1.10 **最终陈述**中常数更大。即使 $`Q>U`$ 也不能直接否定那条终式。

## 2　输入的有理点

令
```math
 P=3305847422693,\quad R=1312719545984323365517,\quad
 D=7^3 PR,\quad B=432D,\quad\ell=6000000001 .
```
三数 $`P,R,\ell`$ 都是素数，$`\ell\equiv1\bmod4`$，$`60\ell+1<P<R`$。有 $`B/16\equiv5\bmod8`$，$`B/27\equiv2\bmod9`$，$`B\equiv6\bmod25`$。$`B`$ 是辅助曲线的常数，与 $`B_\Theta`$ 区别。

在 $`w^2=t^3+B`$ 上，取下面 17 个有理数分别乘以 4 作为 $`t_i`$，取正的 $`w_i=\sqrt{t_i^3+B}`$。
```math
\begin{gathered}
757573329793,\ -2116705797555,\ -769203050657,\ 2783979928513,\\
2922536900145,\ 3388626073785,\ -1851211719105,\ -246871020695/4,\\
184903737432015,\ 635766945574845,\ 69692757769369/9,\ -31027514938215/16,\\
49022929756479/25,\ -31778006424891/25,\ 558760636828569/100,\\
124844700337874265/64,\ 7757407459613095/41209.
\end{gathered}
```
这些横坐标来自 [ICARM 的 Mordell 曲线表](https://elliptic-rank.icarm.cloud/curves?family=mordell)，[公开 JSON 数据](https://elliptic-rank.icarm.cloud/api) 的第 5355 号记录，提交者 wgxli，2026 年 10 月 21 日。原模型为 $`y^2+y=x^3+b`$，$`b=10047375884514418897613567832949774835`$，变换为 $`t=4x,w=\pm(8y+4)`$，有 $`16(4b+1)=B`$。感谢 ICARM 和 NSF Grant DMS 2425401 维护公开数据。只使用点坐标，全部由 raw_data.py 重新验算，无需假设秩和生成性。

用通常的椭圆曲线群律定义
```math
 (t,w)=\sum_i v_i(t_i,w_i)=(u/z^2,v/z^3),\qquad
 z>0,\quad\gcd(u,z)=\gcd(v,z)=1.
```
整数向量如下。

- A 为 $`(5357,9325,8028,-5187,-2322,2618,-11248,-1605,-3181,-1381,4529,-2849,-8378,3108,-3980,-5335,3904)`$。
- B 为 $`(-5285,-8953,-5861,846,-17306,1345,11958,12479,3068,1632,12293,-19200,25819,861,-1520,16039,-5694)`$。

取
```math
 T=\mathbb Q(\sqrt B),\quad
 \lambda=\frac{1+w/\sqrt B}{2},\qquad
 E_\lambda:\ y^2=x(x-1)(x-\lambda).
```
记 $`s=\lambda(\lambda-1)=t^3/(4B)`$，则
```math
 J=256\frac{(1+s)^3}{s^2}
  =64\frac{(t^3+4B)^3}{Bt^6}\in\mathbb Q .
 \tag{3}
```
因此可以用一个整数 $`uz`$ 的素因子控制坏位。两个指定大素数处的高重数放大了 $`\log(q)`$，在不同素数的对数之和中却只各计一次。


## 3　素性、赋值与高度证书

raw_data.py 对每个 $`p-1`$ 递归核验完整素因子集，再检查一个阶为 $`p-1`$ 的单位。这里
```math
 P-1=2^2\cdot617\cdot34147\cdot39227,\quad
 R-1=2^2\cdot3\cdot163\cdot4991843\cdot134444234777,\quad
 \ell-1=2^{10}\cdot3\cdot5^9 .
```
对点的线性组合，在整数模 $`p^k`$ 上以 Jacobian 坐标作加法。校约时将 $`X,Y,Z`$ 分别除以 $`p^{2a},p^{3a},p^a`$，同时丢掉 $`3a`$ 位精度。程序逐步核验曲线方程和本原性，最终检查各分子和分母的阶严格低于保留的精度。raw_local.py 得

| $`p`$ | A 的 $`(v_p(t),v_p(w),v_p(J))`$ | B 的 $`(v_p(t),v_p(w),v_p(J))`$ |
|---|---|---|
| 2 | $`(2,2,17)`$ | $`(2,2,23)`$ |
| 3 | $`(1,2,6)`$ | $`(1,2,6)`$ |
| 5 | $`(0,1,0)`$ | $`(0,0,0)`$ |
| 7 | $`(1,2,0)`$ | $`(1,2,0)`$ |
| $`P`$ | $`(-4,-6,-13)`$ | $`(-8,-12,-25)`$ |
| $`R`$ | $`(-4,-6,-13)`$ | $`(-2,-3,-7)`$ |

在 5 处取两种根号，$`\lambda\bmod25`$ 分别为 $`\{8,18\}`$、$`\{2,24\}`$。

记 $`h(t)=\log\max(|u|,z^2)`$，则 $`\log|uz|\le3h(t)/2`$。用 [Silverman，VIII.9](https://www.math.ens.psl.eu/~obenoist/refs/Silverman.pdf#page=264) 的规范高度二次型 $`\widehat h(S)=\lim_{r\to\infty} h(t(2^rS))/(2\cdot4^r)`$。若 $`t=X/Z`$ 已约分，倍点横坐标为
```math
 \frac{X(X^3-8BZ^3)}{4Z(X^3+BZ^3)}.
```
分子分母公因子整除 $`36B^2`$。分子与 $`Z`$ 互素，模 $`X^3+BZ^3`$ 余 $`-9BXZ^3`$，且 $`\gcd(X,X^3+BZ^3)\mid B`$。在实处，记 $`H=\max(|X|,|Z|)`$，未约分的分子和分母绝对值的最大值在 $`H^4/(4B)`$ 和 $`(8B+1)H^4`$ 之间。若 $`|X|\le|Z|`$ 则分母已足够大。否则分子小于 $`H^4/2`$ 时有 $`1/2<8B(Z/X)^3<3/2`$，仍由分母得下界。故一次倍点与四倍高度之差的绝对值不超过 $`\log(144B^3)<300`$。求和即得
```math
 \left|\widehat h(S)-\frac{h(t(2^rS))}{2\cdot4^r}\right|
 \le\frac{300}{6\cdot4^r}.
```
对 17 个点和 136 个两两和取 $`r=7`$。利用
```math
 \widehat h\!\left(\sum v_i S_i\right)
 =\sum_i v_i(2v_i-\sum_k v_k)\widehat h(S_i)
 +\sum_{i<j}v_iv_j\widehat h(S_i+S_j),
```
依系数符号取区间上、下端点。raw_height.py 只用约分的整数、分数和带余项的对数估计。正下界排除了无穷远点。

| 向量 | 规范高度区间 | $`\log\lvert uz\rvert\le3\widehat h+150`$ 的严格上界 | 采用的松界 $`L_0`$ |
|---|---|---:|---:|
| A | $`(1452177076,1477786113)`$ | 4433358489 | 4450000000 |
| B | $`(3609296717,3697223972)`$ | 11091672065 | 11200000000 |

[四次倍点的独立证书](HEIGHT_ALT.md) 换用 $`h_*=\log\max(|u|,B^{1/3}z^2)`$，证明第四次倍点后的约分因子稳定。raw_height_alt.py 只依赖标准库，给出更低的严格上界 $`4404589115`$ 和 $`10990293576`$。两法任取一种即够。

## 4　全部相关素数的有限检验

需验证
```math
 p\nmid uz\qquad(11\le p\le10\ell+1=60000000011,\quad p\text{ 为素数}).
 \tag{4}
```
这些素数都不除 $`6B`$。辅助曲线在各处光滑，约化是群同态。约化为无穷远点等价于 $`p\mid z`$，约化有横坐标零等价于 $`p\mid u`$。故只需在有限域上计算点的和，也可理解为检查约化是否落入三同源的核。

raw_support.py 对 $`11\le p\le100000`$ 直接用仿射弦切法，素数共 9588 个。后半段由 wide_support.cpp 运行分段埃氏筛，枚举每个素数，检查 Jacobian 坐标的 $`X,Z`$。取基点加权射影坐标 $`z_i`$ 的公倍数 $`Z_0=12180`$，将各基点换成整数坐标 $`(Z_0^2t_i,Z_0^3w_i)`$。在后半段各素数处这只是曲线同构，保持无穷远点和横坐标零的条件。

第二段所用基数为 $`2^{64}`$，将 $`a`$ 存为 $`a2^{64}\bmod p`$。两数相乘后，求使 $`x+cp`$ 被 $`2^{64}`$ 整除的 $`0\le c<2^{64}`$，取商并按需再减一个 $`p`$。输入 $`x<p2^{64}`$，故中间和小于 $`2p2^{64}<2^{103}`$，用无符号 128 位整数足够。大坐标分成高低两个 64 位字，先逐个约化再相加。带符号二进位展开在使用前反向验证为输入的系数。各分段的高低端点覆盖全部奇数，程序另核实实际素数个数。

独立的整数计数在所有 $`\lfloor N/i\rfloor`$ 及不超过 $`\sqrt N`$ 的整数上维护 $`c(x)`$，初值 $`x-1`$。按素数 $`p\le\sqrt N`$ 递增，对 $`x\ge p^2`$ 递减更新
```math
 c(x)\leftarrow c(x)-c(\lfloor x/p\rfloor)+c(p-1).
```
这正好删去最小素因子为 $`p`$ 的合数。后半段应有 2,524,028,563 个素数，两段共 2,524,038,151 个。此计数仅验证覆盖范围，不能替代逐素数的点运算。

另有一套独立实现 independent_support.cpp。在 $`p>100000`$ 上逐个约化各点原来的分数，采用齐次平面坐标 $`(X:Y:Z)`$、普通二进制系数和不同的分段素数筛。每一步都在普通剩余类中进行，最后还检查
```math
Y^2Z=X^3+B Z^3\pmod p.
```
具体取 $`2^j<p<2^{j+1}`$，$`r=\lceil 2^{64+j}/p\rceil`$，对 $`0\le w<p^2`$ 取 $`q=\lfloor \lfloor w/2^j\rfloor r/2^{64}\rfloor`$。内层取整使未取整的商减少不到 $`2^j/p<1`$，倒数向上取整使之增加不到 $`2p/2^{64}`$。因此 $`-p<w-pq<2p`$，用无符号 64 位回绕区分负值后，加减一次 $`p`$ 即得。两套算法均只用整数作判定，计时用的浮点数不参与判定。


## 5　IUT I 和 IV 的假设

### 域、扭点与约化

令
```math
 E_0:\ Y^2=(BX^2-1)(BX-w),\qquad
 F=T(i,E_\lambda[15]),\quad E_F=E_\lambda\times_T F,\quad
 K=F(E_\lambda[\ell]).
```
$`E_0`$ 是 $`E_\lambda`$ 几何同构类的一个有理模型，二扭点域为 $`T`$。令 $`x=(1+\sqrt B X)/2`$，则 $`x(x-1)(x-\lambda)=(BX^2-1)(BX-w)/(8\sqrt B)`$。二者在 $`T(\sqrt{8\sqrt B})`$ 上同构。由 (3) 和两个指定极点，$`J\in\mathbb Q-\{0,1728\}`$，去原点所得曲线的模域为 $`\mathbb Q`$。$`T`$ 的非平凡共轭送 $`\lambda`$ 到 $`1-\lambda`$，变换 $`(x,y)\mapsto(1-x,iy)`$ 给出两方程的同构。故 $`F,K`$ 都对 $`\mathbb Q`$ 正规，且 $`F`$ 的次数整除 $`4\cdot48\cdot480`$，与 $`\ell`$ 互素。

$`E_F[30]`$ 全有理。因 3 和 5 的满扭点均有理，处处半稳定，见 [IV 命题 1.8](https://www.kurims.kyoto-u.ac.jp/~motizuki/Inter-universal%20Teichmuller%20Theory%20IV.pdf#page=20)。$`J`$ 整的地方都好。全部极点都选作坏位，均为乘法约化，且已有满 3 扭点，非分裂时 Frobenius 在 Tate 商上按 $`-1`$ 作用，故这里均分裂。$`K`$ 中的满 $`2\ell`$ 扭点保证相应的 Tate 参数在局部 $`K`$ 内有 $`2\ell`$ 次根。于是 $`\lambda_{p,j}\in e^{-1}\mathbb Z`$。

$`p\notin\{2,3,5,7,P,R\}`$ 时，(3) 给出
```math
 q_p=6v_p(|uz|).
```
若 $`p\mid u`$，分子 $`t^3+4B`$ 为单位。若 $`p\mid z`$，则该分子阶为 $`3v_p(t)`$。其余情形 $`J`$ 整。由 (4)，所有极点严格大于 $`10\ell+1`$。除 $`P,R`$ 外的极点满足 $`k_p=v_p(|uz|)\le L_0/\log(10\ell+1)<\ell`$，故 $`\ell\nmid6k_p`$。在 $`P,R`$ 上分别为 $`6v_P(z)+1,6v_R(z)+1`$，也与 $`\ell`$ 互素。至 $`F`$ 的扩域只乘与 $`\ell`$ 互素的分歧指数，故 [I 定义 3.1(c)](https://www.kurims.kyoto-u.ac.jp/~motizuki/Inter-universal%20Teichmuller%20Theory%20I.pdf#page=62) 的参数阶条件成立。

这里按 [IV 定理 1.10 第 22 页](https://www.kurims.kyoto-u.ac.jp/~motizuki/Inter-universal%20Teichmuller%20Theory%20IV.pdf#page=22) 中定义等号右端及其后紧接的文字，$`F_{\rm tpd}=T`$，$`F=T(i,E_\lambda[3\cdot5])`$，$`E_\lambda`$ 是单个 Legendre 模型。这也符合 [山下 2024 年 6 月稿第 28–29 页条件 (7)](https://www.kurims.kyoto-u.ac.jp/~gokun/DOCUMENTS/abc2024Jun25.pdf#page=28)。若对 IV 另加一个要求，即某个有理模型的实际 30 扭点域添 $`i`$ 也须等于 $`F`$，则本例不满足。在 $`P`$ 处 $`T`$ 的分歧指数为 2，$`\lambda`$ 的阶是 $`-q_P/2`$，相对 $`T`$ 的整数阶为负奇数。局部变换 $`x\mapsto x/\lambda`$ 给出参数 $`1/\lambda`$ 的乘法模型，再按 $`\lambda`$ 作分歧二次扭曲。故 $`F/T`$ 的惯性阶为 $`2r`$，其中 $`r=15/\gcd(15,q_P)`$ 为奇数，绝对分歧指数为 $`4r`$。任意有理模型在此处至多是乘法曲线的二次扭曲，其实际 30 扭点惯性阶至多 $`2r`$，因为 2 扭点惯性阶至多 2，15 扭点惯性阶整除 $`2r`$，两者在驯惯性上取最小公倍数。本文采用原文明确写出的 Legendre 定义。

### 模 $`\ell`$ 像

对 A，$`(t,w)\equiv(11,0)\bmod19`$，在 $`\mathbb F_{19}`$ 上 $`E_0`$ 有 20 点，迹为 0。对 B，$`(t,w)\equiv(17,8)\bmod23`$，有 28 点，迹为 $`-4`$。两者的 Frobenius 多项式判别式恰好都是 $`-76`$，在 $`\mathbb F_\ell`$ 为非平方。小域计数及 Euler 判据均由 raw_local.py 检验。因此有理域的模 $`\ell`$ 像不可约。$`P`$ 处 $`E_0`$ 有潜在乘法约化，Tate 参数阶与 $`\ell`$ 互素，所以在至多二次扩张后惯性像中有阶 $`\ell`$ 的幺幂元。不可约性给出另一条共轭不动线。以这两条线取基，两幺幂元各自的幂给出全部上下三角初等矩阵，故像含 $`\mathrm{SL}_2(\mathbb F_\ell)`$。

$`M=F(\sqrt{8\sqrt B})`$ 在 $`\mathbb Q`$ 上正规，因 $`\sqrt B`$ 只变号且 $`i\in F`$。$`[M:\mathbb Q]`$ 仍与 $`\ell`$ 互素，故限制到 $`M`$ 的像是正规子群，商的阶与 $`\ell`$ 互素，全部阶 $`\ell`$ 的元仍在其中。两曲线在 $`M`$ 上同构，得到 $`E_F`$ 在 $`F`$ 上所需的像。

### 几何核、局部商和尖点

取 $`X_F=E_F-\{0\}`$ 和 $`C_F=[X_F/\{\pm1\}]`$。按 [Explicit Estimates 命题 2.1，第 21 页](https://www.kurims.kyoto-u.ac.jp/~motizuki/Explicit%20estimates%20in%20IUTeich.pdf#page=21)，无核只可能出现在四个 $`J`$ 值 $`488095744/125,\ 1556068/81,\ 1728,\ 0`$，都没有 $`P`$ 处的极点，所以本曲线有核。由 [Canonical Liftings 命题 2.7](https://www.kurims.kyoto-u.ac.jp/~motizuki/Canonical%20Liftings.pdf#page=14)，有核的情形下几何的去原点符号商本身就是核。由[同文命题 2.3(i)](https://www.kurims.kyoto-u.ac.jp/~motizuki/Canonical%20Liftings.pdf#page=10)，这个结论在 $`K`$ 上成立。亦见 [EtTh 第 25 页条件 (II) 后的论述](https://www.kurims.kyoto-u.ac.jp/~motizuki/The%20Etale%20Theta%20Function%20and%20its%20Frobenioid-theoretic%20Manifestations.pdf#page=25)。所取各有限 étale 覆盖与符号商有相同的局部化范畴。

还可直接核对有核时该核即符号商。几何上 $`C_F`$ 的粗曲线是射影直线，有三个二阶点和一个尖点，负的轨形 Euler 特征数为 $`1/2`$。若再有非平凡有限 étale 轨形商，目标的粗曲线必须是射影直线，仍恰有一个尖点，且负 Euler 特征数至多 $`1/4`$。由分歧指数求和，目标只能为 $`(2,4,\infty)`$ 或 $`(2,3,\infty)`$，次数分别为 2 或 3。二次时有非平凡覆盖自同构。三次时在尖点及三阶点处必须全分歧，粗映射取坐标后为三次幂，三个二阶点是同一普通纤维，故也有非平凡自同构。任何这样的自同构会提升到四点分歧的椭圆双覆盖，固定原点，且在符号商上非平凡，与 $`J\ne0,1728`$ 矛盾。

在 $`K`$ 上取非零泛函 $`f:E_\lambda[\ell]\to\mathbb F_\ell`$。将乘 $`\ell`$ 的覆盖按 $`\ker f`$ 取中间商，原点上纤维全 $`K`$ 有理，故尖点分解群到这个循环商的像平凡。取原点上方的零作反演中心，再取符号商，以 $`\pm1`$ 的类标记尖点。由 [EtTh，定义 2.1 及命题 2.2，第 33–34 页](https://www.kurims.kyoto-u.ac.jp/~motizuki/The%20Etale%20Theta%20Function%20and%20its%20Frobenioid-theoretic%20Manifestations.pdf#page=33)，得到所需的 $`(1,\ell\text{-tors})^\pm`$ 类型。

在每个坏位先选 $`F`$ 中的提升。改变它到 $`K`$ 的提升时，$`\operatorname{Gal}(K/F)`$ 的作用可以将局部 Tate 商映射按上述泛函对齐，因 $`\mathrm{SL}_2`$ 对非零泛函传递。该局部商的核为 $`\mu_\ell`$，相应覆盖为 $`\mathbb G_m/q^{\ell\mathbb Z}\to\mathbb G_m/q^\mathbb Z`$，尖点按要求对应于 $`\pm1`$。每个坏位剩余特征为奇数，由 $`i\in F`$ 和 Weil 配对有 $`\mu_{12}\subset F`$。用 [EtTh 第 28 页定理 1.10(iii) 及注记 1.10.1(ii)](https://www.kurims.kyoto-u.ac.jp/~motizuki/The%20Etale%20Theta%20Function%20and%20its%20Frobenioid-theoretic%20Manifestations.pdf#page=28) 的标准型所定的符号结构。投到 $`K_v^\times/(K_v^\times)^\ell`$ 时两个符号代表同一类，因为 $`\ell`$ 是奇数。局部使用 [EtTh，定义 2.5(i)，第 36 页](https://www.kurims.kyoto-u.ac.jp/~motizuki/The%20Etale%20Theta%20Function%20and%20its%20Frobenioid-theoretic%20Manifestations.pdf#page=36) 指定的与符号结构相容的局部劈裂。对所有其他位置任选提升。这些选择互不制约，给出 [I 定义 3.1(d)–(f)](https://www.kurims.kyoto-u.ac.jp/~motizuki/Inter-universal%20Teichmuller%20Theory%20I.pdf#page=62) 的覆盖、截面及尖点。对这些初始数据再按 [III 定义 3.8](https://www.kurims.kyoto-u.ac.jp/~motizuki/Inter-universal%20Teichmuller%20Theory%20III.pdf#page=112) 使用带不同标记的剧场副本及满链接。数值端点不依赖额外选定的单个同构。

这里只用原系列给出的存在性构造。由 [I 定义 3.6](https://www.kurims.kyoto-u.ac.jp/~motizuki/Inter-universal%20Teichmuller%20Theory%20I.pdf#page=87) 对例 3.2–3.5 的模型作组织，分别用例 4.3–4.4、例 6.2–6.3 和定义 5.5、6.11 构造两种桥。由 [I 推论 5.6(iii)](https://www.kurims.kyoto-u.ac.jp/~motizuki/Inter-universal%20Teichmuller%20Theory%20I.pdf#page=154) 和 [I 推论 6.12(ii) 及注记 6.12.2(ii)](https://www.kurims.kyoto-u.ac.jp/~motizuki/Inter-universal%20Teichmuller%20Theory%20I.pdf#page=173) 取非空的选择并粘合。取 $`\mathbb Z^2`$ 个带不同标号的副本，参照 [III 注记 3.11.1(vii)–(viii)](https://www.kurims.kyoto-u.ac.jp/~motizuki/Inter-universal%20Teichmuller%20Theory%20III.pdf#page=164)。[III 命题 1.3](https://www.kurims.kyoto-u.ac.jp/~motizuki/Inter-universal%20Teichmuller%20Theory%20III.pdf#page=42) 给竖边，[II 推论 4.10(iii)](https://www.kurims.kyoto-u.ac.jp/~motizuki/Inter-universal%20Teichmuller%20Theory%20II.pdf#page=160)、II 定义 4.9(vi)、III 命题 3.7(iii) 和定义 3.8(ii)–(iii) 给横边。按 [III 注记 1.4.1(i)](https://www.kurims.kyoto-u.ac.jp/~motizuki/Inter-universal%20Teichmuller%20Theory%20III.pdf#page=46)，无须另要求方块交换。若质疑这些先行构造本身，本文的结论以它们成立为前提，未对整套前置理论另行逐命题证明。


## 6　原分式理想所需的局部常数

以下一律使用 (1) 的原 $`b_p`$。记 $`C_p=d+a_p+b_p`$。若 $`p`$ 好且分歧，则
```math
W_{p,j}\le(n C_p+1)\log p.
```
记 $`N`$ 为相应 $`\mathbb Q_p`$ 的最大非分歧扩张。论证中出现的各个有限数据均在某个有限的非分歧扩张上实现。归一化的分歧指数和不同指数不受这种扩域影响。可在 $`N`$ 上计算。

### 全部极点及其他非特殊素数

若 $`p\mid uz`$ 且 $`p\nmid 2\cdot3\cdot5\cdot7PR`$，则 $`T`$ 不分歧。$`\lambda`$ 与 $`1-\lambda`$ 中一个可能有零点，或二者有相同阶的极点。前者为乘法模型，后者变为乘法模型的至多二次扭曲，见 [IV 命题 1.8(vi)](https://www.kurims.kyoto-u.ac.jp/~motizuki/Inter-universal%20Teichmuller%20Theory%20IV.pdf#page=20)。在 $`N`$ 上单位可开与 $`p`$ 互素的次根。因此由 Tate 参数开 $`15\ell`$ 次根产生的分歧指数是 $`15\ell/\gcd(15\ell,q_p)`$。因 $`3\mid q_p`$，在至多二次扭曲后 $`e\le10\ell`$。在 $`P,R`$ 处再计入 $`T`$ 的分歧，保守地有 $`e\le 2\cdot2\cdot15\ell=60\ell`$。由 (4) 和 $`P>60\ell+1`$，
```math
 e\le p-2\quad\text{对每一个极点都成立}.
 \tag{5}
```
于是 $`d=1-1/e,\ a_p=1/e,\ b_p=-1/e`$。所有其他不在 $`2,3,5,7,\ell`$ 中的好素数，$`T`$ 不分歧，$`\lambda`$ 和 $`1-\lambda`$ 均为单位，曲线在该奇剩余特征已好。$`15\ell`$ 扭点不分歧，故这些好位全部用零上界。

### $`2`$ 处

$`B/16\equiv5\bmod8`$，故 $`T`$ 非分歧。$`s=t^3/(4B)`$ 为单位，故 $`\lambda,1-\lambda`$ 都为单位。由 (3) 有 $`v_2(1+s)\ge2`$。把 Legendre 方程平移消去二次项，写为 $`y^2=x^3+A x+C`$，其中
```math
 A=-(1+s)/3,\qquad C=(2-s)(2\lambda-1)/27.
```
所以 $`v_2(A)\ge2`$，$`C`$ 是单位且模 2 为 1。取 $`\rho^3=2,\ c_0^2=C`$，代 $`x=\rho^2X,\ y=2Y+c_0`$，得到
```math
Y^2+c_0Y=X^3+(A/\rho^4)X.
```
系数整，特殊纤维光滑。由于 $`15\ell`$ 为奇数，$`KN\subset N(i,c_0,\rho)`$，$`e\le12`$。

$`N(i)/N`$ 的归一化不同指数为 1。令 $`\varpi=i-1`$，$`(c_0-1)/\varpi`$ 满足
```math
Z^2+(2/\varpi) Z+(1-C)/\varpi^2=0.
```
系数整，导数的归一化阶为 $`1/2`$，所以若再扩二次，其相对不同指数至多 $`1/2`$。当双二次部分次数为 4 时，再添驯三次贡献 $`1/6`$。当次数只有 2 时，驯三次贡献 $`1/3`$。由不同的传递性，两种情况都有 $`d\le5/3`$。于是
```math
C_2\le5/3+2+4-1/12=91/12.
```

### $`3`$ 处

由 $`v_3(w)=2,\ v_3(B)=3`$，得 $`v_3(w/\sqrt B)=1/2`$，$`\lambda,1-\lambda`$ 都为单位，$`v_3(1+\lambda)=1/2`$。$`TN`$ 是驯二次域，含 $`\mu_3`$，Legendre 曲线在其上已好。$`KN/TN`$ 的分歧只来自 3 扭点。

由三分多项式
```math
 \psi(X)=3X^4-4(1+\lambda)X^3+6\lambda X^2-\lambda^2
```
的 Newton 多边形可知，四条 3 扭点直线的横坐标中，三个的赋值为 $`-1/6`$，一个为 $`-1/2`$。前三个的纵坐标赋值为 $`-1/4`$，故 $`12\mid e`$。在 $`TN`$ 上，Galois 群保持唯一横坐标赋值 $`-1/2`$ 的直线，且 Weil 配对的行列式平凡。在 $`\mathrm{SL}_2(\mathbb F_3)`$ 中一条线的稳定子阶为 6，所以 $`e\le2\cdot6=12`$。

为求 $`d`$，取四根 $`x_1,\ldots,x_4`$，令 $`z_0=x_1x_2+x_3x_4`$。对 $`\psi/3`$ 的初等对称式展开得到
```math
 (3z_0-2\lambda)^3=-16\lambda^2(1-\lambda)^2=-t^6/B^2.
```
所以 $`KN`$ 包含 $`\sqrt[3]{B/27}`$，例如取 $`-B(3z_0-2\lambda)/(3t^2)`$。$`B/27\equiv2\bmod9`$，将 $`X^3-B/27`$ 的变量换成 $`X-1`$ 后为 Eisenstein 多项式，导数在根处阶为 1。由此三次中间域的归一化不同指数为 1。余下扩张为驯四次，再加 $`1/3-1/12`$。故
```math
 e=12,\qquad d=5/4,\qquad C_3=5/4+1+2-1/12=25/6 .
```


### $`5,7,\ell`$ 处

在 5 和 $`\ell`$，$`T`$ 不分歧，$`\lambda,1-\lambda`$ 是单位，曲线已有好约化。只需考虑 $`p`$ 扭点对相应位置 $`p`$ 的分歧。有
```math
 p-1\mid e,\qquad e\le p^2-1,\qquad d<1+1/(p-1).
 \tag{6}
```
第一项由 Weil 配对。第二项可直接从 $`\mathrm{GL}_2(\mathbb F_p)`$ 得出。像中野惯性平凡时，驯惯性像为循环群，其生成元在二次有限域内对角化。野惯性非平凡时，其像阶为 $`p`$，唯一固定直线被全惯性保持。除去幺幂部分，对角像为循环群，阶至多 $`p-1`$。第三项由 [Fontaine 1985，第 516 页推论](https://www.imo.universite-paris-saclay.fr/~fontaine/varabZ.pdf#page=2) 取 $`n=1`$。取包含 $`T_v`$ 的有限非分歧底，好约化模型上乘 $`p`$ 的核为有限平坦群概形，符合推论假设。关于 $`n=1`$ 也见[同文第 525 页 §2.1 定理 1](https://www.imo.universite-paris-saclay.fr/~fontaine/varabZ.pdf#page=11)。其他层不分歧，不改变归一化不同指数。

故在 $`\ell`$ 处，原 $`b_\ell\le2`$，$`a_\ell\le1/(\ell-2)+1/(\ell-1)`$，取
```math
C_\ell\le3+3/(\ell-2).
```
在 5 处 $`e\in\{4,8,12,16,20,24\}`$，逐一检查 $`\lceil e/3\rceil/e-1/e\le1/3`$，而 $`b_5\le2-1/e`$，故可取 $`C_5\le5/4+2+1/3=43/12`$。这个松界已足够给出主检验，无需分普通或超奇异。

在 7 处，$`v_7(B)=3,\ v_7(t)=1,\ v_7(w)\ge2`$，$`\lambda,1-\lambda`$ 均为单位。$`T`$ 是驯二次扩张，曲线在其上好，故 $`e=2,d=1/2`$。于是 $`a_7=1/2,b_7=-1/2`$，$`C_7=1/2`$。该处实际 $`W_{7,j}=n\log(7)/2`$。

### B 组的附加检验可取 $`C_5=2`$

这个检验只在希望进一步放松坏位取整时使用。由第 3 节，$`\lambda\bmod25`$ 为 $`2`$ 或 $`-1`$。前者将 $`x`$ 平移 1，后者无需平移，在模 25 的意义下两者都是 $`y^2=x^3-x`$。在 5 的非分歧扩张中取 $`i^2=-1`$ 且 $`i\equiv-2\bmod5`$，取
```math
 x^2=-i/(2-i),\qquad y^2=x^3-x.
```
右端各为单位，$`x^2\bmod5=3`$，所以可以在某个有限非分歧扩张上选根。由 $`5x^4-2x^2+1=0`$ 和倍点公式，$`x(2S)=-x(S)`$。故 $`2S=\pm[i]S`$，其中 $`[i](x,y)=(-x,iy)`$，从而 $`4S=-S`$。这是约化仍非零的 5 点。

将其模 25 点经光滑性提升到 $`E_\lambda`$ 上的 $`S'`$。由于曲线模 25 同构，$`[5]S'`$ 在模 25 的约化核内。非分歧域的形式对数给出 $`[5]E_1=E_2`$，其中 $`E_r`$ 是模 $`5^r`$ 的约化核。可在 $`E_1`$ 内修正 $`S'`$，得到一个定义在非分歧扩张上且约化非零的 5 点。这也说明约化普通。惯性固定该点，且保持形式群的阶 5 直线，故在一组基下由 $`1`$ 和模 5 分圆特征给出。因此 $`e=4,d=3/4`$，$`a_5=1/2,b_5=3/4`$，得到 $`C_5=2`$。

## 7　全局不等式

记 $`a=v_P(z),b=v_R(z)`$，$`H_0=\sum_{p\ {\rm pole}}v_p(|uz|)\log p`$，$`H_0\le L_0`$。在 $`P`$ 和 $`R`$ 处，$`u`$ 是单位。由第 5 节的极点阶及 [IV 第 23 页](https://www.kurims.kyoto-u.ac.jp/~motizuki/Inter-universal%20Teichmuller%20Theory%20IV.pdf#page=23) 对推论 3.12 记号的明确换算，
```math
 Q_*=\sum_{p\ {\rm pole}} q_p\log p=6H_0+\log(PR),\qquad
 Q=-Q_*/(2\ell).
```
$`A'=(\ell+1)/4`$。以下用横线表示 $`1\le j\le m`$ 上的普通平均。有
```math
 \overline{j+1}=A'+1,\qquad
 \overline{j^2}=\ell(\ell+1)/12,\qquad
 \overline{\lambda_{p,j}}=A'q_p/6.
```
所以合计 $`-\lambda_{p,j}`$ 项后再减去 $`Q`$，除以 $`A'`$，结果为 $`-\beta Q_*/6`$，其中
```math
 \beta=1-\frac{12}{\ell(\ell+1)},\qquad W=1+1/A'.
```

由 (1) 和 (5)，在每个坏位
```math
 W_{p,j}/\log p=n(1-1/e)-\lfloor\lambda_{p,j}\rfloor
 \le n-\lambda_{p,j}+\{\lambda_{p,j}\}.
```
若 $`p\nmid PR`$，则 $`\lambda_{p,j}=3k_pj^2/\ell`$。因 $`\ell\equiv1\bmod4`$，取 $`r^2\equiv-1\bmod\ell`$。乘 $`r`$ 给 $`\mathbb F_\ell^\times/\{\pm1\}`$ 一个置换。$`3k_p`$ 与 $`\ell`$ 互素，故同一项和其置换项的分数部之和恰为 1。于是这些分数部平均为 $`1/2`$。在 $`P,R`$ 上直接用 1。

置 $`T_0=W+f/A'`$，$`V_0=W+1/A'`$。一般取 $`f=1/2`$。若连坏位也一律使用第 28 页的 $`(-\lambda_{p,j}+nd+1)\log p`$ 粗界，则取 $`f=1`$。其余每个极点都满足 $`v_p(|uz|)\ge1`$，故其余不同极点的 $`\log p`$ 之和至多 $`H_0-a\log P-b\log R`$。又因 $`T_0>\beta`$，可把汇总后的 $`(T_0-\beta)H_0`$ 放宽到 $`(T_0-\beta)L_0`$。得到
```math
 \frac{\sum_{\rm bad}\overline W_p-Q}{A'}
 \le(T_0-\beta)L_0
 +(V_0-\beta/6-aT_0)\log P
 +(V_0-\beta/6-bT_0)\log R .
 \tag{7}
```
注意 $`-Q`$ 的贡献已全部计在这里。其余各处上界为
```math
 \frac{\sum_{\rm good}\overline W_p}{A'}
 \le W\left(\log\pi+\sum_{p\in\{2,3,5,7,\ell\}}C_p\log p\right)
 +\frac{\log(210\ell)}{A'}.
 \tag{8}
```
加上额外的 $`\tfrac12\log2`$ 容差后，raw_margin.py 得出以下逐项向上取整的界，最后一列独立向上取整。

| 候选 | $`f`$ | $`C_5`$ | (7) 上界 | (8) 加容差上界 | $`(U-Q)/A'+(\log 2)/2`$ 上界 |
|---|---:|---:|---:|---:|---:|
| A | $`1/2`$ | $`43/12`$ | −85.911952 | 85.610405 | −0.301547 |
| B | $`1/2`$ | $`43/12`$ | −88.188992 | 85.610405 | −2.578587 |
| B | $`1`$ | $`2`$ | −84.455658 | 83.062128 | −1.393531 |
| B | $`1/2`$ | $`2`$ | −88.188992 | 83.062128 | −5.126864 |

对数通过有理数区间计算。先用 2 的幂将参数化到 $`1\le x\le2`$，设 $`y=(x-1)/(x+1)`$。使用 $`2\sum_{j=0}^{13} y^{2j+1}/(2j+1)`$，正余项不超过 $`2y^{29}/(29(1-y^2))`$。$`\pi`$ 取上界 $`355/113`$。负系数均乘对数下端点。所有高度搜索所用浮点近似都已脱离最终证明。

## 8　逻辑后果

两组都已通过 (4)。对上表中任一行，有
```math
 U+\tfrac12 A'\log2<Q .
```
于是 $`Q\le B_\Theta`$ 和 (2) 不可能同时成立。这是**一个对两篇论文间推理链的检验**。即使不同意某种对“可能像”的具体解释，仍须回答同一个实数 $`B_\Theta`$ 怎样同时满足两个端点。

若只接受 III 的下界，必须放弃 IV 在至少一处给出的逐分量上界或其汇总规则。若只接受 IV 这一步，则 III 对同一数据要求的下界失败。单凭端点矛盾无法确定错误独立落在哪个陈述。若将 IV 第 28 页的说法削弱为只认可某个更松的最后常数，而不承认使用原分式理想体积控制全纯包，则尚须给出替代推导。这里的推理始终用整闭结构上的体积，从未将未取包的张量格体积当成包的上界。


## 9　如何复核

[关于域条件的单独复核](FIELDS.md) 覆盖有理模型的实际扭点域和两个模型的合成域。[Zhou 的显式版本](ZHOU.md) 有另一组小得多的反例。[作用范围说明](SCOPE.md) 分析三个不同的命题，给出显式集合版本的独立证明，并单列 B 的 $`f=1`$ 检验。[幂图和线性读数](LINEAR.md) 说明与 OpenAI 的局部检验相接时，应该测量哪一个差额。

在项目目录内用 Python 3.10 或更高版本和支持 128 位整数的 C++17 编译器运行，保留 Python 断言。短检验无需下载任何数据。不需要构造有数十亿位的整数 $`uz`$。脚本只使用主稿列明的 17 个有理点和向量。Python 标准库足够完成四次倍点方案。七次倍点可选用 gmpy2 加速。

~~~sh
mkdir -p .work
TMPDIR="$PWD/.work" c++ -O3 -Wall -Wextra -std=c++17 wide_support.cpp -o .work/wide_support
TMPDIR="$PWD/.work" c++ -O3 -Wall -Wextra -std=c++17 independent_support.cpp -o .work/independent_support
python3 -B raw_data.py
python3 -B raw_local.py
python3 -B raw_affine.py
python3 -B raw_height_alt.py
python3 -B raw_margin.py
python3 -B raw_controls.py
~~~

raw_controls.py 包含故意让判据失败的四个对照。两套 C++ 程序应在 11162713 和 33498635089 发现无穷远点，在 63774167 和 40775658349 发现横坐标零。两种情况均有超过 $`2^{32}`$ 的输入。该脚本还用试除判素、逐点标量乘法、倒序相加独立重算不超过 100000 的素数。两组小范围检查均应报告 9588。若要复核七次倍点方案，可另运行 python3 -B raw_height.py。

全区间检验用时较长，单独复核 B 组可运行

~~~sh
python3 -B raw_support.py B
python3 -B independent_support.py B
~~~

前者含小范围仿射检验，后者的小范围部分见 raw_controls.py。把两条命令的参数 B 都改成 A 即复核 A 组。第二段合格输出应有如下末行，忽略置于首位的组名。

~~~text
PASS 100001 60000000011 2524028563
OK 100001 60000000011 2524028563
~~~

程序退出码应为零。只有区间完整、数量正确且未出现 HIT 或 FOUND，才计作通过。大范围检验和四个对照检验使用同样的二进制程序。两个程序独立实现了有限域乘法、点加法、点坐标、标量展开和区间筛，但共用同一输入表。这里的“独立”只指计算路径，不代表外部同行验证，也不代表机器形式化证明。


### 本轮完整运行记录

2026 年 12 月 26 日巴黎时间确认完成。计时取程序自身输出，是各自的墙钟用时，并行部分有重叠。

| 组别 | 方法 | 确认完成 | 区间 $`[100001,60000000011]`$ 素数个数 | 秒 | 末行及退出码 |
|---|---|---|---:|---:|---|
| A | wide_support | 06:48:38 | 2524028563 | 6671.14 | PASS, 0 |
| B | wide_support | 06:53:48 | 2524028563 | 6806.88 | PASS, 0 |
| A | independent_support | 07:42:22 | 2524028563 | 8429.58 | OK, 0 |
| B | independent_support | 07:43:19 | 2524028563 | 9171.12 | OK, 0 |

加上 $`[11,100000]`$ 的 9588 个素数，每组各条路线都核对 2524038151 个素数。这里检验的是 §4 的支撑条件，未逐个求出更大素因子，也没有从有限样本对任意曲线作外推。


## 附记　好约化时不同指数的一条初等核算

以下可完全替代第 6 节式 (6) 所引的 Fontaine 不等式在这里的应用。只针对非分歧底上好约化的椭圆曲线的 $`p`$ 扭点。设 $`H`$ 为相应的分裂域，$`N`$ 为其中的最大非分歧子域。其他素于 $`p`$ 的扭点扩张不改变分歧数据。若 $`H/N`$ 驯，则 $`d<1`$。若野，野惯性在 $`\mathrm{GL}_2(\mathbb F_p)`$ 中的阶为 $`p`$。取不被它固定的一个 $`p`$ 扭点 $`P`$，令 $`L=N(P)`$。野群的轨道大小是 $`p`$，且该群正规。所以 $`p\mid[L:N]`$，$`H/L`$ 驯。

$`H,N`$ 有相同剩余域，故可取 $`S\in E(N)`$ 提升 $`P`$ 的约化。令 $`t`$ 是形式群参数，$`z=t(P-S)`$，于是 $`L=N(z)`$，且
```math
 f(z)=0,\qquad f(T)=[p](T)-t(-pS)\in O_N[[T]] .
```
$`-pS`$ 约化为零。形式群不变微分的系数是单位，乘 $`p`$ 映射将微分拉回为原来的 $`p`$ 倍，故 $`v_p(f'(z))=1`$。$`z`$ 的极小多项式 $`g`$ 的非首系数均在极大理想内，因为所有共轭的赋值都正。用 $`g`$ 在整系数形式幂级数环中作 Weierstrass 除法，余式在 $`z`$ 处为零且次数小于 $`g`$，故余式为零。得到 $`v_p(g'(z))\le1`$。不同指数不超过此数，可用整环包含 $`O_N[z]`$ 后判别式只会减小来核对。由不同的塔式公式，
```math
 d(H/N)\le 1+\frac{1}{[L:N]}-\frac{1}{[H:N]}
 \le 1+\frac1p-\frac1e <1+\frac1{p-1}.
```
该推导不要求判定曲线是否普通，也不需要计算 $`p`$ 扭点的实际坐标。

### 更松的终端常数的影响

若在 B、$`f=1`$ 的检验中，对 2、3、5、$`\ell`$ 一律只用 IV 第 28 页第二个较松的常数 $`\{d\log p+3+\log e\}`$，而不再使用该页开头对最右端分式理想的控制，按第 6 节的上界代入得到约 $`+7.65`$。这个正的上界不能证明下界成立，也不能由它本身推出本稿的矛盾。此处特意记录哪一条较早的论证有实质作用。
