# 一组检验 IUT III 推论 3.12 与 IUT IV 局部上界的初始数据

这是一项待独立审查的数学论证。检验对象是两个可明确表述的命题能否同时成立。本文只用原文的有符号对数体积。数值上界在取整环包以后计算。

## 1　结论及其作用域

以下 $`B`$ 表示 [III 推论 3.12，第 173–174 页](https://www.kurims.kyoto-u.ac.jp/~motizuki/Inter-universal%20Teichmuller%20Theory%20III.pdf#page=173) 记作 $`-|\log(\Theta)|`$ 的量，$`Q`$ 表示 $`-|\log(q)|`$。该推论包含

```math
Q\le B.\tag{L}
```

取模域 $`\mathbb Q`$，用下文的 **LEG41** 初始数据，$`\ell=182900009`$。令 $`A'=(\ell+1)/4`$。记 $`U_{p,j}`$ 为所有可能像在有理素数 $`p`$、标号 $`j`$ 上的局部投影。令 (C) 为第 2 节所列局部包含及无穷处上界。将原结论中 $`B`$ 的求和规则写清后，有如下可检验的必要条件。

```math
 {\rm(C)}\Longrightarrow (B-Q)/A'<-0.66 .
 \tag{1}
```

精化 2、3、5 的处理可将右端降为 $`-4.21`$。所有乘号都是普通实数乘法，所有对数为自然对数。给无穷处额外预留 $`\tfrac12\log 2`$ 的变动，结论仍成立。若在除 $`\ell`$ 外的各处只用 [IV 命题 1.2 第 10 页](https://www.kurims.kyoto-u.ac.jp/~motizuki/Inter-universal%20Teichmuller%20Theory%20IV.pdf#page=10) 所列 $`b_i`$，在 $`\ell`$ 处用同一格的直接幂级数估计，仍有 $`(B-Q)/A'<-0.24`$。

这给出以下区别。

- 给出一个**明确的集合**作为可能像，取 [山下刚 2024 年 6 月稿第 30–32 页引理 1.9](https://www.kurims.kyoto-u.ac.jp/~gokun/DOCUMENTS/abc2024Jun25.pdf#page=30) 的两类并集，使用 III、IV 指定的归一化，(C) 由普通局部代数直接证明。该显式数值不满足 (L)。
- 对抽象多径向表示，若按 [IV 第 26–30 页定理 1.10 证明 (iv)–(vii)](https://www.kurims.kyoto-u.ac.jp/~motizuki/Inter-universal%20Teichmuller%20Theory%20IV.pdf#page=26) 的两次包含所共用的中间格来解释，则 (1) 和 (L) 矛盾。若不同意这个解释，必须另证从抽象可能像到显式上界的联系。特别要说明允许怎样的像脱离中间格，在求包后为何还能用原上界。具体的逻辑分界见 SCOPE.md。
- **不从 (1) 单独断定抽象的 (L) 为假。** 也未否定 IV 定理 1.10 末尾放宽很多的数值不等式。对 LEG41 在各处只用最右端原分式理想、而不经过中间格时，本次的上界为正。第 9 节另给一组只要求 I 的初始数据而保留全部原 $`b_i`$ 的检验。

## 2　精确的局部命题

记 $`m=(\ell-1)/2`$，$`1\le j\le m`$，$`n=j+1`$。选定的完备域为 $`k=K_{\underline v}`$，$`O=O_k`$，$`e`$ 是绝对分歧指数，$`d=v_p(\mathfrak D_{k/\mathbb Q_p})`$，$`v_p(p)=1`$。写

```math
 R=O^{\otimes_{\mathbb Z_p} n},\qquad
 \widetilde R=\text{其在总商环中的整闭包},\qquad
 L=\log_p(O^\times),\qquad L_n=L^{\otimes_{\mathbb Z_p} n}.
```

$`R`$、$`\widetilde R`$ 和 $`L_n`$ 是三个不同定义的格。记 $`q_p`$ 为该处 $`j`$ 不变量的极点阶，非极点取零。本例选中全部极点。令

```math
 \lambda=q_p j^2/(2\ell),\qquad
 \alpha=
 \begin{cases}
  2,&p=2,\\
  \lceil e/(p-2)\rceil/e,&p>2 .
 \end{cases}
```

$`\lambda`$ 是把相应的标量放在最后一个因子时的赋值。这里恰有一个模域位置在每个 $`p`$ 之上，因此没有好坏位置混合带来的权重选择。

(C) 要求以下各项。

1. 在 $`p\mid 30\ell`$ 或 $`q_p>0`$ 处，成立
```math
 U_{p,j}\subset M_{p,j}:=
 p^{\lfloor\lambda-n(d+\alpha)\rfloor} L_n .
 \tag{2}
```
2. 在其他有限处，$`U_{p,j}\subset\widetilde R`$。
3. 无穷处局部对数体积不超过 $`n\log\pi+(n-1)\log(2)/2`$。

这里 (2) 是 IV 命题 1.4(iii) 第一条包含的右端、第二条包含的左端。IV 第 27 页说将 $`p^{\lfloor\lambda\rfloor-n}2^{-n}L_n`$ 乘适当非正整数次的 $`p`$ 可容纳可能像，随即以这两条包含计算外界。(2) 指明采用那两条式子共用的幂次。第 3 项比 IV 第 30 页 (vii) 的 $`n\log\pi`$ 宽。即便把无穷处的纯张量扩为整个张量积 Hermitian 球，在分解到 $`2^{n-1}`$ 个复分量时，直和范数至多引入 $`2^{(n-1)/2}`$，各分量半径都在此界内。

**显式并集的验证。** 置 $`p^*=p`$（奇素数）或 $`4`$（偶素数），$`I=(p^*)^{-1}L`$。取 $`\theta`$ 为最后一个因子中赋值 $`\lambda`$ 的元素，好位取 $`1`$。考虑所有保持 $`I^{\otimes n}`$ 的 $`\mathbb Q_p`$ 线性自同构 $`\phi`$ 下
```math
 \bigcup_\phi\left(
 \phi(\theta I^{\otimes n})\;\cup\;\phi(\theta\widetilde R)
 \right).
 \tag{3}
```
这正是要测试的两类集合。$`\phi`$ 也保持 $`L_n`$，故 IV 命题 1.2(ii) 直接将第二类放进 (2)。第一类在好位由 $`d+\alpha\ge1`$（奇）或 $`\ge2`$（偶）即可。在本例每个坏位 $`e\le p-2`$，故 $`L=\mathfrak m_k`$，$`I=p^{-1}\mathfrak m_k`$，$`\theta I\subset p^{\lfloor\lambda\rfloor}I`$ 且 $`d+\alpha=1`$，同样落在 (2)。其余有限处 $`p`$ 为奇数且不分歧，$`I=O`$，$`R=\widetilde R`$。整个验证允许全部保格线性自同构，缩小为某个更小的允许子群不影响上界。无穷处按 IV 命题 1.5 的保范数作用取并即可。

## 3　取包与归一化

[III 第 115–117 页命题 3.9](https://www.kurims.kyoto-u.ac.jp/~motizuki/Inter-universal%20Teichmuller%20Theory%20III.pdf#page=115) 和 [IV 第 13 页命题 1.4(i)](https://www.kurims.kyoto-u.ac.jp/~motizuki/Inter-universal%20Teichmuller%20Theory%20IV.pdf#page=13) 指定整闭格归零，乘 $`p`$ 减去 $`\log p`$，复分量整体乘 $`\exp(1)`$ 加一。按标号取平均，再跨位置求和。[III 第 127 页注记 3.9.5(i)](https://www.kurims.kyoto-u.ac.jp/~motizuki/Inter-universal%20Teichmuller%20Theory%20III.pdf#page=127) 的包按各域分量的整环结构取。凡 $`U`$ 已落在某分式理想之内，该理想也包含这个包。

取
```math
 b_*=\max_{r\ge0}(r-p^r/e).
```
任意单位去掉 Teichmüller 因子后写成 $`1+z`$，$`v_p(z)\ge1/e`$。对 $`k`$ 次项，若 $`v_p(k)=r`$，则 $`v_p(z^k/k)\ge p^r/e-r`$。所以 $`L`$ 的赋值至少 $`-b_*`$。每个简单分量上，纯张量映到各因子像的乘积。加法不能降低最小赋值，故 $`L_n\subset p^{-nb_*}\widetilde R`$。指数带分数的记号仅表示各分量的赋值界。于是
```math
 H(U_{p,j})\subset
 p^{\lfloor\lambda-n(d+\alpha)\rfloor-nb_*}\widetilde R,
 \qquad
 \frac{B_{p,j}}{\log p}\le
 -\lfloor\lambda-n(d+\alpha)\rfloor+nb_* .
 \tag{4}
```

此处 $`H`$ 为取包操作，$`B_{p,j}`$ 为包的对数体积。(4) 逐项估计取包后的体积，未用包前格的 Haar 体积代替。也可用原文较松的 $`b=\lfloor\log_p(pe/(p-1))\rfloor-1/e`$ 代替 $`b_*`$。两者差距在 $`p=\ell`$ 时尤其重要。


## 4　构造大分母及其独立核验

设
```math
 P_1=2195745961,\quad P_2=413891567044514092637683,\quad
 D=P_1P_2,\qquad C=27D .
```
取辅助曲线 $`A_C:y^2=x^3+C`$。点 $`P_i'`$ 的横坐标按 [Elkies, ANTS XVI，式 (43) 下面的 17 个坐标](https://antsmath.org/ANTSXVI/papers/Elkies.pdf#page=13) 排列，纵坐标均取正。各点只需代入方程核查。未使用秩等于 17、广义黎曼猜想或点生成整个群的假设。

令
```math
 v=(-1286,-6218,8,2316,-4136,2917,4460,6124,-5133,
 -835,7185,-1510,-2266,5083,410,2197,797).
```
定义约分的坐标
```math
 \sum v_i P_i'=(a/c^2,b/c^3),\quad c>0,\quad
 (a,c)=(b,c)=1,\qquad b^2=a^3+27Dc^6.
```
关键证书如下。$`v_p(c)`$ 指通常整数阶。

| 项目 | 确切检验或严格界 |
|---|---|
| $`P_1,P_2,\ell`$ | 素数，$`\ell\equiv1\bmod 4`$，$`D\equiv3\bmod8`$，$`D\equiv1\bmod9`$ |
| $`v_2(c),v_3(c),v_{P_1}(c),v_{P_2}(c)`$ | $`1,0,4,1`$ |
| $`3\mid a`$ | 否 |
| $`5\le p\le10\ell+1=1829000091`$ | 全部 90,222,211 个素数均不除 $`c`$ |
| $`\log c`$ | $`<777506236<778000000`$ |
| $`X^3-3aX-2b`$ | 恰有一个有理根 |

### 4.1　前四项

cert_data.py 对小素数直接试除，对较大素数 $`p`$ 递归检查 $`p-1`$ 的完整素因子集，检查存在一个单位的阶为 $`p-1`$，从而 $`\varphi(p)\ge p-1`$。cert_local.py 用模素数幂的 Jacobian 坐标加法。如果三坐标同时含 $`p^{2t},p^{3t},p^t`$，除去它们后把已知精度统一减 $`3t`$。每步核验方程和本原性。对 LEG41 在上述四处最终保留的精度分别为 588、895、40、40。给定本原 Jacobian 坐标，若分母为非单位，方程保证两个分子同为单位。否则若两个分子都被 $`p`$ 整除，由方程先得纵坐标被 $`p^2`$ 整除，进而横坐标被 $`p^2`$ 整除、纵坐标被 $`p^3`$ 整除，违背本原性。

试除区间内各素数都大于 3 且不除 $`D`$。辅助曲线在这些地方光滑，有理点的和约化为无穷远点当且仅当 $`p\mid c`$。检索时用 point_sieve.cpp 的 Jacobian 公式。证书程序 cert_support.cpp 换成平面齐次坐标，带正负号的二进展开和分段筛。在每个素数重新计算 17 个点的和，核查其射影方程和非零末坐标。cert_support.py 另以 $`\lfloor N/i\rfloor`$ 上的动态规划核对素数个数。判定不要求分解整个 $`c`$，其余素数总贡献用第 8 节的对数界覆盖。

### 4.2　高度界完全用有理数区间

若 $`x=X/Z`$，$`(X,Z)=1`$，记 $`h(x)=\log\max(|X|,|Z|)`$。倍点的横坐标为 $`f/g`$，其中
```math
 f=X(X^3-8CZ^3),\qquad g=4Z(X^3+CZ^3).
```
有 $`|h(x(2P))-4h(x(P))|\le250`$。证明如下。设 $`H=\max(|X|,|Z|)`$。显然 $`\max(|f|,|g|)\le(8C+1)H^4`$。若 $`|X|\le|Z|`$，则 $`|g|\ge4(C-1)H^4`$。否则，当 $`|f|<H^4/2`$，有 $`1/2<8C(Z/X)^3<3/2`$，从而 $`|g|>4(16C)^{-1/3}H^4`$。合起来可用下界 $`H^4/(4C)`$。又令 $`W=X^3+CZ^3`$，则 $`\gcd(f,Z)=1`$，$`\gcd(f,W)=\gcd(9CXZ^3,W)\mid9C^2`$，故 $`\gcd(f,g)\mid36C^2`$。由 $`\log(144C^3)<250`$ 即得所述误差。

按 [Silverman, *The Arithmetic of Elliptic Curves*, VIII.9](https://www.math.ens.psl.eu/~obenoist/refs/Silverman.pdf#page=264) 的规范高度，$`\widehat h(P)=\lim h(x(2^rP))/(2\cdot4^r)`$ 是二次型。上述误差逐项相加给
```math
 \big|\widehat h(P)-h(x(2^rP))/(2\cdot4^r)\big|\le250/(6\cdot4^r).
```
对 17 个基点及 136 个不同的两点和，取 $`r=7`$。令 $`s=\sum_i v_i`$，二次型的精确表达式为
```math
 \widehat h\left(\sum v_iP_i'\right)=
 \sum_i v_i(2v_i-s)\widehat h(P_i')
 +\sum_{i<j}v_iv_j\widehat h(P_i'+P_j').
```
cert_height.py 按各系数符号选区间端点。对大整数只取最高 50 位和移位的上下界，调用 legendre_check.py 中有显式余项界的对数级数。得到规范高度介于 $`768489394`$ 和 $`777506194`$ 之间，正性也排除无穷远点。取 $`r=0`$ 得 $`\log c\le h(x)/2\le\widehat h+250/6<777506236`$。

### 4.3　有理二阶扭点的证明

在 $`A_{-D}: w^2=t^3-D`$ 上考虑三同源
```math
 \phi(t,w)=((t^3-4D)/t^2,\;w(t^3+8D)/t^3).
```
代入即得目标为 $`A_C`$。作为非恒定的光滑射影曲线态射，它送原点到原点，核为原点和横坐标为零的两点。因此是次数 3 的同源。其对偶给出 $`3A_C(\mathbb Q)\subset\phi(A_{-D}(\mathbb Q))`$。亦可用同一公式把 $`-D`$ 改成 $`C`$，再按 $`(x,y)\mapsto(x/9,y/27)`$ 缩放，直接得到对偶。

把每个 $`v_i`$ 换成同余于它的 $`0,1,-1`$ 之一，按通常弦切法相加得 $`P_0=(x_0,y_0)`$。代入
```math
 t_0=\frac{5129195266198249729343399104788739410432724401531257}
 {21209149531807732908321140284863990366784},\qquad
 w_0=y_0t_0^3/(t_0^3+8D)
```
即有 $`w_0^2=t_0^3-D`$ 且 $`\phi(t_0,w_0)=P_0`$，由 cert_data.py 作精确分数核验。因此原来的和也有有理预像 $`(t,w)`$。对 $`(x,y)=\phi(t,w)`$，直接展开得
```math
 (2w/t)^3-3x(2w/t)-2y=0.
```
故 $`X^3-3aX-2b`$ 有有理根 $`2cw/t`$。判别式为 $`-54^2Dc^6`$，其余两根在 $`T=\mathbb Q(\sqrt{-D})`$ 中互为共轭。这一步使后续的单个 Legendre 模型就能满足正规性。


## 5　从这些整数得到原始 Θ 数据

### 5.1　良好模型、极点与 Legendre 域

取 $`s=\pm1`$ 使 $`sb\equiv-1\bmod4`$，取 $`u\equiv-sb/a\bmod1728`$。因 $`c`$ 恰含一次 2 而 $`3\nmid a`$，$`a,b`$ 都是 6 的单位，$`a^3\equiv b^2\bmod1728`$，$`a\equiv1\bmod8`$。所以 $`u\equiv1\bmod4`$，$`u^2\equiv a`$，$`u^3\equiv-sb\bmod1728`$。令
```math
 A_2=(u-1)/4,\quad A_4=(u^2-a)/48,\quad
 A_6=(-u^3+72uA_4-sb)/864 .
```
三者均为整数，且 $`36\mid A_4`$。取有理曲线
```math
 E_0:\ Y^2+XY=X^3+A_2X^2+A_4X+A_6.
```
由 Weierstrass 不变量公式有
```math
 c_4=a,\quad c_6=sb,\quad \Delta=-D(c/2)^6,\quad
 J=-64a^3/(Dc^6).
```
由于 $`P_1,P_2\mid c`$，所有判别式素因子处 $`c_4`$ 都是单位，因而是乘法约化，其他地方均好。此曲线在 2 也好且普通。所有极点均为奇素数，且与 $`30\ell`$ 互素。记 $`k_p=v_p(c/2)`$，则
```math
 q_p=6k_p+\mathbf1_{p\mid D},\quad
 q_{P_1}=25,\quad q_{P_2}=7,\quad
 Q_*=\sum_p q_p\log p=6\log(c/2)+\log D.
 \tag{5}
```
对 $`p\nmid D`$ 的极点，$`k_p\le\log c/\log(10\ell+1)<\ell`$，故 $`\ell\nmid q_p`$。

配方后 $`E_0`$ 的三次式为 $`f(X)=X^3+(u/4)X^2+A_4X+A_6`$。平移 $`u/12`$ 消去二次项，再置新坐标为 $`sX'/12`$，得到 $`(s/12)^3(X'^3-3aX'-2b)`$。故 $`E_0`$ 是短式曲线的 $`3s`$ 次二次扭曲，二扭点域为 $`T`$。写 $`f`$ 的根为 $`r_3\in\mathbb Q`$ 和共轭的 $`r_1,r_2`$。记
```math
 \delta=r_2-r_1,\qquad
 \lambda_0=(r_3-r_1)/\delta,\qquad
 E_L:\ y^2=x(x-1)(x-\lambda_0).
```
$`X=r_1+\delta x`$ 给出二次扭曲关系，$`E_L`$ 和 $`E_0`$ 在 $`T(\sqrt\delta)`$ 上同构。

置
```math
 F=T(i,E_L[15]),\quad E_F=E_L\times_T F,\quad
 K=F(E_L[\ell]),\qquad i^2=-1.
 \tag{6}
```
这是 [IV 第 22 页](https://www.kurims.kyoto-u.ac.jp/~motizuki/Inter-universal%20Teichmuller%20Theory%20IV.pdf#page=22) 紧随定义等号的 Legendre 解释，亦为 [山下 2024 第 28–29 页条件 (7)](https://www.kurims.kyoto-u.ac.jp/~gokun/DOCUMENTS/abc2024Jun25.pdf#page=28) 的等式。$`J`$ 有理且不为 $`0,1728`$，模域为 $`\mathbb Q`$。$`T`$ 的非平凡共轭把 $`\lambda_0`$ 送到 $`1-\lambda_0`$。坐标变换 $`(x,y)\mapsto(1-x,iy)`$ 把两个 Legendre 方程互换，所以 $`F,K`$ 都在 $`\mathbb Q`$ 上正规。$`[F:\mathbb Q]\mid 4\cdot48\cdot480`$，与 $`\ell`$ 互素。$`E_F[30]`$ 全有理。由两种不同奇素数的满扭点或 [IV 命题 1.8](https://www.kurims.kyoto-u.ac.jp/~motizuki/Inter-universal%20Teichmuller%20Theory%20IV.pdf#page=20)，$`E_F`$ 处处半稳定。对非极点，整 $`J`$ 排除乘法约化，所以全好。极点处均乘法约化，选中全部极点。Tate 阶扩域只乘相应分歧指数，仍与 $`\ell`$ 互素。因 3 扭点全有理，乘法约化是分裂的，非分裂时 Frobenius 在 Tate 循环商上按 $`-1`$ 作用。$`K`$ 含全部 $`2\ell`$ 扭点，因此相应 Tate 参数的 $`2\ell`$ 次根在局部域内，$`\lambda\in e^{-1}\mathbb Z`$。

### 5.2　模 $`\ell`$ 表示与几何标记

$`E_0`$ 在 2 的模型中 $`a_1=1`$，模 2 的 Frobenius 迹是奇数。直接地，在 $`X=0`$ 有一个仿射解，在 $`X=1`$ 有零个或两个解，加上原点共 2 或 4 点。Frobenius 多项式判别式为 $`-7`$。cert_data.py 检查 $`(-7)^{(\ell-1)/2}\equiv-1\bmod\ell`$。因此 $`E_0[\ell]`$ 的有理域像不可约。在 $`P_1`$ 处 Tate 参数阶 25 与 $`\ell`$ 互素，惯性给出非平凡幺幂元。不可约性保证有另一条共轭的不动线。以这两条直线取基，两个幺幂元的幂生成全部上下三角初等矩阵，因此像含 $`\mathrm{SL}_2(\mathbb F_\ell)`$。

将绝对 Galois 群限制到 $`F(\sqrt\delta)`$ 后，像的指数与 $`\ell`$ 互素。群中所有 $`\ell`$ 阶元在这些陪集上的每一轨道大小为 1 或 $`\ell`$，故每个都有不动陪集。更直接地，$`F(\sqrt\delta)/\mathbb Q`$ 正规，因为 $`\delta`$ 只变号且 $`i\in F`$。所以限制后的像是正规子群，商的阶与 $`\ell`$ 互素，原有全部 $`\ell`$ 阶元仍在其中。两曲线在此域同构，故 $`E_F[\ell]`$ 的像含所需的特殊线性群。

取 $`X_F=E_F-\{0\}`$。对照 [I 定义 3.1(a)–(f)，第 61–63 页](https://www.kurims.kyoto-u.ac.jp/~motizuki/Inter-universal%20Teichmuller%20Theory%20I.pdf#page=61)，还需核与局部尖点。$`J`$ 的分母含 $`P_1`$，避开 [Explicit Estimates 命题 2.1，第 21 页](https://www.kurims.kyoto-u.ac.jp/~motizuki/Explicit%20estimates%20in%20IUTeich.pdf#page=21) 列出的四个例外。按 [EtTh 第 2 节，定义 2.1 与 2.5](https://www.kurims.kyoto-u.ac.jp/~motizuki/The%20Etale%20Theta%20Function%20and%20its%20Frobenioid-theoretic%20Manifestations.pdf#page=33)，在 $`K`$ 上选非零的循环商映射 $`f_0:E_F[\ell]\to\mathbb F_\ell`$，将 $`[\ell]`$ 覆盖按 $`\ker f_0`$ 取中间商。以原点上方的零为反演中心，按符号取商并标记 $`\pm1`$ 对应的尖点。局部 Tate 商映射的核为 $`\mu_\ell`$，对应覆盖为 $`\mathbb G_m/q^ {\ell\mathbb Z}\to \mathbb G_m/q^\mathbb Z`$。对每个选中坏位，先选 $`F`$ 上方的一个位置，再在 $`K`$ 中选提升。改变后一选择可按 $`\operatorname{Gal}(K/F)`$ 的作用改变 Tate 循环商的标记。$`\mathrm{SL}_2`$ 对非零线性泛函传递，故可使其等于所选全局商映射，尖点对应 $`\pm1`$。各位置的选择彼此独立。其余位置任选提升即得所需截面。这里 2 点全有理，满足局部的分裂要求。取相同初始资料的带独立标号的剧场副本，按 [III 定义 3.8](https://www.kurims.kyoto-u.ac.jp/~motizuki/Inter-universal%20Teichmuller%20Theory%20III.pdf#page=112) 考虑满链接格。第 2 节的数值测试不依赖在这些标号中再挑选特殊同构。

**域等式的读法。** 本文明确使用 (6)。若另加条件，要求存在一个定义在 $`\mathbb Q`$ 的模型 $`E'`$，使 $`F`$ 也恰等于实际的 $`\mathbb Q(i,E'[30])`$，本例不满足这个更强的条件。事实上第 6 节的 $`P_1`$ 处，(6) 给 $`e(F/\mathbb Q)=12`$。有理模型均为 $`E_0`$ 的二次扭曲，那里 2 扭点惯性阶 2，15 扭点惯性阶至多 6，二者的合成仍至多 6。IV 的等式符号带有定义标志并紧随对右端的文字说明。若采用更强读法，关于 IV 的适用性应随之收窄。III 的定义未加这种条件。


## 6　分歧和不同理想

计算均可在局部最大非分歧扩张 $`N`$ 上进行。实际只需有限的非分歧扩张，归一化不同指数及分歧指数不变。

**极点。** 在 $`p>3`$ 处，$`E_0`$ 经过至多非分歧二次扩张即为分裂 Tate 曲线。其 $`r`$ 扭点（$`p\nmid r`$）在 $`N`$ 上由参数的 $`r`$ 次根给出，分歧指数为 $`r/\gcd(r,q_p)`$。这是因为单位在此域可开所有与 $`p`$ 互素次的根。由 (6)，$`KN`$ 包含于
```math
 N\big(E_0[2],\sqrt\delta,E_0[15\ell]\big).
```
当 $`p\nmid D`$ 时 $`T`$ 非分歧，$`3\mid q_p`$，故 $`e\le10\ell`$。在 $`P_1`$、$`P_2`$ 上，$`T`$ 至多贡献 2，扭曲至多贡献 2，而 $`q_p=25,7`$，因此
```math
 e_{P_1}\le12\ell,\qquad e_{P_2}\le60\ell.
```
$`12\ell=2194800108<P_1-1`$，$`60\ell<P_2-1`$。其余极点有 $`p>10\ell+1`$。故各极点均有 $`e\le p-2`$，均为驯分歧。要核对上一节的较强域解释，注意 $`P_1`$ 处 $`f`$ 有一个简单根和一个二重根模 $`P_1`$，共轭两根必为相碰的那对。$`\delta`$ 在 $`T`$ 的整数赋值为 25。由此引入相对二次分歧，且 15 扭点的非扭曲部分的相对惯性为阶 3 的幺幂，在扭曲后再乘阶 2 的负单位，故 $`e(F/\mathbb Q)=2\cdot 2\cdot3=12`$。

**其余好位。** 若 $`p\nmid 30\ell`$ 也非极点，$`T`$ 非分歧，$`f`$ 的根差是单位，扭曲按非分歧扩张即分裂。好约化的素于 $`p`$ 的扭点不分歧，故 $`K`$ 不分歧。

**位置 2。** $`-D\equiv5\bmod8`$，因此 $`T`$ 在 2 是非分歧二次扩张。上节 $`f`$ 的两个根是整的，第三根赋值 $`-2`$。例如看 $`4f`$ 的牛顿多边形，最高两项的赋值分别为 2 和 0，低次项的赋值至少 2。唯一非整根为有理根。$`\operatorname{disc}(f)=\Delta/16`$ 的赋值 $`-4`$，故整根之差的赋值为 2。于是 $`KN\subset N(i,\sqrt{\delta/4})`$，因 $`E_0`$ 在 2 好且 $`15\ell`$ 为奇数。两个根号均为单位的平方根，$`e\le4`$。每层不同指数按 $`v_2(2)=1`$ 计至多 1，由 $`X^2-\eta`$ 在根处的导数即可，故 $`d\le2`$。用 $`b_*\le1`$，得 $`d+\alpha+b_*\le5`$。

更精确地，整个双二次扩张的每个二次子域由一个单位的平方根生成，判别式指数不超过 2。由局部导子判别式公式，双二次时总判别式指数至多 6。化到没有非平凡非分歧部分后，$`d\le6/4=3/2`$。次数降为 2 或 1 时同样有此界。于是 $`d+\alpha+b_*\le9/2`$，而 $`b\le 3-1/4=11/4`$ 给 $`d+\alpha+b\le25/4`$。第一个粗检验不需要这项精化。

**位置 $`p=3,5,\ell`$。** 三处 $`E_0`$ 好，$`T`$ 非分歧，$`\delta`$ 为单位，扭曲在非分歧扩张上分裂。去掉非分歧扩张后，只需讨论 $`E_0[p]`$。有
```math
 p-1\mid e,\qquad e\le p^2-1,\qquad d<1+1/(p-1).
 \tag{7}
```
第一项由 Weil 配对。第二项可直接从 $`\mathrm{GL}_2(\mathbb F_p)`$ 的惯性像得到。若野惯性平凡，像为素于 $`p`$ 的循环群，对角化后阶至多 $`p^2-1`$。否则野惯性像阶为 $`p`$，唯一固定直线被全惯性保持，模去幺幂后为对角群中的循环群，阶至多 $`p-1`$。第三项用 [Fontaine 1985，第 516 页推论](https://www.imo.universite-paris-saclay.fr/~fontaine/varabZ.pdf#page=2)，代入 $`n=1`$。良好模型上乘 $`p`$ 的核是有限平坦群概形，正满足其条件。

(7) 给 $`b_*\le1`$。事实上 $`r=0,1`$ 的项显然小于 1，$`r=2`$ 也小于 1，后续严格递减。取 $`\alpha\le1/(p-2)+1/(p-1)`$，在 $`\ell`$ 处得到
```math
 d+\alpha+b_*\le 2+3/(\ell-2),\qquad
 d+\alpha+b\le 3+3/(\ell-2).
```
在 5 处可用 $`d+\alpha+b_*\le17/6`$，在 3 处取 $`\alpha=1`$ 得 $`d+\alpha+b_*\le7/2`$。这些是粗检验的全部特殊常数。

## 7　仅精化 $`\ell`$ 处时所需的小素数检验

在 5 处，逐个代入 $`e=4,8,12,16,20,24`$ 有 $`\alpha+b_*\le13/10`$、$`\alpha-1/e\le1/3`$，$`b\le 2-1/e`$。故 $`d+\alpha+b_*\le51/20`$，$`d+\alpha+b\le 5/4+2+1/3`$。

在 3 处还可证 $`e=2`$。由 $`D\equiv1\bmod9`$ 得 $`\gamma=\sqrt[3]D\in\mathbb Q_3`$，因 $`(1+3z)^3=1+9(z+3z^2+3z^3)`$ 可用 Hensel 提升。短式 $`Y^2=X^3-3aX-2b`$ 的三分多项式除以 3 为
```math
 g(X)=X^4-6aX^2-8bX-3a^2 .
```
在 $`N'=N(\zeta_3)`$ 中令 $`u_h=a+3\gamma\zeta_3^h c^2`$，$`h=0,1,2`$。$`a\equiv1\bmod3`$，故 $`u_h`$ 都有平方根 $`w_h`$。$`\prod u_h=a^3+27Dc^6=b^2`$，可调符号使 $`\prod w_h=b`$。把 $`\sum\pm w_h`$ 中负号数为偶数的四个值代入即得 $`g`$ 的四根。也可用 $`\sum u_h=3a`$、$`\sum_{h<k}u_hu_k=3a^2`$ 直接展开核验。$`g\bmod3`$ 有简单根 $`0`$，对应的 $`Y^2`$ 为单位，故在 $`N'`$ 中有一个非零 3 点。绝对群固定所有 3 点的四条直线，因而按标量作用，又固定一个非零向量，所以在 $`N'`$ 上的作用平凡。$`3s`$ 在 $`N'`$ 成平方，Legendre 的单位扭曲也已分裂。故 $`e\le2`$，结合 (7) 得等号。此处 $`d=1/2`$，$`\alpha=1`$，$`b_*=-1/2`$，$`b=1/2`$。这就给出精化后的常数 1 和照用原 $`b`$ 的常数 2。

这里“只精化 $`\ell`$ 处”专指从 IV 局部格到分式理想时，只有 $`\ell`$ 处把 $`b`$ 换成直接由对数级数得到的界。仍然可以精确计算其他处的 $`e,d`$ 和取整项。


## 8　全局求和

写 $`\overline{B_p}=m^{-1}\sum_{j=1}^m B_{p,j}`$，$`B=\sum_{p\le\infty}\overline{B_p}`$。由 [IV 第 23 页](https://www.kurims.kyoto-u.ac.jp/~motizuki/Inter-universal%20Teichmuller%20Theory%20IV.pdf#page=23) 和 (5)，$`Q=-Q_*/(2\ell)`$。所需平均是
```math
 \overline{j+1}=A'+1,\qquad
 \overline{j^2}=\ell(\ell+1)/12,\qquad
 \overline{\lambda}=A'q_p/6.
```
因此减去 $`Q`$ 后，负的 $`\lambda`$ 项相当于 $`-\beta q_p/6`$，其中
```math
 R_0=1+1/A',\qquad
 \beta=1-12/(\ell(\ell+1)).
```

**坏位取整。** 每一坏位有 $`d+\alpha=1`$，$`b_*=b=-1/e`$，所以 (4) 变成
```math
 B_{p,j}/\log p\le n(1-1/e)-\lfloor\lambda\rfloor .
```
若 $`p\nmid D`$ 则 $`\lambda=3k_p j^2/\ell`$。由 $`\ell\equiv1\bmod4`$，存在 $`r^2\equiv-1\bmod\ell`$，乘 $`r`$ 在 $`\mathbb F_\ell^\times/\{\pm1\}`$ 上为置换。置换前后的分数部之和为 1，因为 $`\ell\nmid3k_p`$。所以分数部的平均恰为 $`1/2`$。在 $`P_1,P_2`$ 用上界 1。

取
```math
 T_0=R_0(1-1/(10\ell))+1/(2A'),\qquad
 U_0=R_0+1/A'.
```
已知对其他坏位 $`\sum_{p\nmid D,\,p\mid c/2}\log p\le\log(c/2)-4\log P_1-\log P_2`$。因 $`T_0>\beta`$，可以用 $`L_0=778000000`$ 代替 $`\log(c/2)`$，得到
```math
 \begin{aligned}
 \frac{\sum_{\rm bad}\overline{B_p}-Q}{A'}
 &\le(T_0-\beta)L_0+(U_0-\beta/6-4T_0)\log P_1\\
 &\qquad +(U_0-\beta/6-T_0)\log P_2\\
 &<-52.0808709 .
 \end{aligned}
 \tag{8}
```
$`-Q`$ 在这里已经计入。所有其余极点即使都是一次素因子，也已覆盖在这个上界内。

**好位与无穷位。** 令 $`C_p`$ 为相应 $`d+\alpha+b_*`$ 或 $`d+\alpha+b`$ 的上界。好位 $`\lambda=0`$。由 $`\lceil x\rceil\le x+1`$，连同无穷处得到
```math
 \frac{\sum_{\rm good}\overline{B_p}}{A'}\le
 R_0\left(\log\pi+\sum_{p\mid30\ell} C_p\log p\right)
 +\frac{\log(30\ell)}{A'}+\tfrac12\log 2 .
 \tag{9}
```
其他好位均用 IV 的零上界。表格末列为两项合计的严格上界，独立向上取整。记 $`\eta=3/(\ell-2)`$。

| 取法 | $`C_2`$ | $`C_3`$ | $`C_5`$ | $`C_\ell`$ | (9) 上界 | $`(B-Q)/A'`$ 上界 |
|---|---:|---:|---:|---:|---:|---:|
| 保守的直接对数界 | $`5`$ | $`7/2`$ | $`17/6`$ | $`2+\eta`$ | 51.411159 | −0.669712 |
| 精化 2、3、5 | $`9/2`$ | $`1`$ | $`51/20`$ | $`2+\eta`$ | 47.862048 | −4.218823 |
| 只在 $`\ell`$ 换用 $`b_*`$ | $`25/4`$ | $`2`$ | $`43/12`$ | $`2+\eta`$ | 51.836753 | −0.244118 |
| 原式 $`b`$ 的松界 | $`25/4`$ | $`2`$ | $`43/12`$ | $`3+\eta`$ | 70.861204 | +18.780333 |

第三行还可以作一个反向检验。若要求 (L)，接受除 $`\ell`$ 外的原分式理想上界，以及表内给无穷处的额外容差，则必须有
```math
 \overline{B_\ell}/(A'\log\ell)>2.012 .
```
这超过了 $`\ell`$ 处由壳直接计算得到的上界。该处 $`J`$ 没有极点，标量 $`\theta=1`$。只要这里接受 (3) 或只接受 $`I^{\otimes n}`$，其余各处都不必假设 (2)，用 IV 的原分式理想体积界即可。

**复算。** cert_margin.py 全程用分数。$`\log x`$ 先按 2 的幂缩到 $`[1,2]`$，再取 $`z=(x-1)/(x+1)`$，用 $`2\sum_{r=0}^{13}z^{2r+1}/(2r+1)`$ 和不超过 $`2z^{29}/(29(1-z^2))`$ 的尾项。$`\pi`$ 取上界 $`355/113`$。全部负系数都乘对数的下界。末行正值只是一个较宽的上界，不能作为实际体积的正下界。


## 9　仅在 I 的条件下保留原 $`b`$ 的补充例

用同一条辅助曲线和同一组点，把 $`v`$ 改取 cert_data.py 中 GEN41 所列
```math
 (-2275,729,511,-133,2106,-1867,142,-461,-1623,
 -711,-971,44,3933,-2458,451,27,-3004),
```
改取 $`\ell=170000009`$，保持 $`P_1,P_2`$ 处的次数为 4 和 1。cert_height.py 得 $`\log c<194510350`$，取松界 $`200000000`$。cert_support.py 检验从 5 至 $`170000010`$ 的 9,503,082 个素数均不除 $`c`$。2、3 处条件同前。在 7 处 $`(a/c^2,b/c^3)=(6,3)\bmod7`$，对应短曲线的迹为 $`-4`$，扭曲可能改号，判别式 $`-12`$ 在 $`\mathbb F_\ell`$ 不是平方。故 §5.2 的不可约性和幺幂论证仍成立。

这次用 $`F=\mathbb Q(i,E_0[6])`$，$`K=F(E_0[\ell])`$。$`[F:\mathbb Q]\mid 2\cdot6\cdot48`$，所有 I 定义 3.1 要求仍可满足。主张仅为在该初始资料上测试与 IV 相同的局部容器。IV 定理 1.10 声明中还要求 5 扭点及特定域生成条件，故此例不能单独代替 LEG41。

- 极点处 $`e=6\ell/\gcd(6\ell,q_p)`$，非 $`D`$ 极点恰为 $`\ell`$，其余为 $`6\ell`$。所有极点均 $`e\le p-2`$，§8 的 $`10\ell`$ 改为 $`\ell`$。
- 2 处，三次式 $`f`$ 的牛顿多边形仍给唯一非整根，故其在 $`\mathbb Q_2`$ 上有根。判别式平方类为 $`-D\equiv 5\bmod8`$，二扭点域在 2 非分歧。只有 $`i`$ 贡献，故 $`e=2,d=1`$，原 $`b=3/2`$，总常数 $`9/2`$。
- 3 处按 §7 得原常数 2。5 好且不分歧。$`\ell`$ 处由 (7) 保留原 $`b`$，总常数至多 $`3+\eta`$。

按 cert_margin.py，在所有位置**只用原右端分式理想界**时，归一化差仍小于 $`-7.63`$。这说明即使将 IV 的论证抽出为关于一般初始资料的逐处断言，保留其右端数值也有冲突。

还有一个较小的交叉检验 GEN31。其规范高度不必估计，cert_point.py 直接计算了整个约分点，$`c`$ 有 28,731,105 个二进位，$`\log c<20000000`$，在 $`P_1,P_2`$ 的次数为 3 和 1。$`F=\mathbb Q(i,E_0[6])`$ 时，即使所有分数部都用 1 作界，保留 $`\ell`$ 处的对数级数改进，归一化差小于 $`-9.03`$。若用 $`\mathbb Q(i,E_0[30])`$，非 $`D`$ 极点 $`e\le5\ell`$，在 5 处取 §7 的松界，改回分数部平均，归一化差仍小于 $`-4.27`$。这里也不主张满足特定的 Legendre 等式。

## 10　复算说明

在本项目目录使用 Python 3.10 或以上。请保持断言开启。高度与直接大整数脚本可使用 gmpy2，后者必需该库。素数检验程序需要带 128 位整数的 C++17 编译器，按顺序运行。以下均为本地计算，不需网络。

~~~sh
mkdir -p .work
python3 -B cert_data.py
python3 -B cert_local.py
python3 -B cert_height.py
TMPDIR="$PWD/.work" c++ -O3 -std=c++17 -Wall -Wextra cert_support.cpp -o .work/cert_support
python3 -B cert_support.py leg41 gen41 gen31
python3 -B cert_margin.py
python3 -B cert_point.py
~~~

LEG41 的证书无需 cert_point.py，亦无需检索程序、浮点近似、秩下界或分解大整数 $`c`$。本轮做过两套不同坐标和加法代码的分母检验。两套代码共用同源的点数据。这里没有独立同行评审或 Lean 形式化。
