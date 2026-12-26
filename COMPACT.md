# 可用一个脚本核查的比较检验

本稿给出较短的第三组证书 GEN50。所有数都由 [compact.py](compact.py) 计算，数学上的局部域与图式条件见下文。无需下载数据或运行搜索。使用 Python 3.10 以上和 gmpy2，保留断言，运行

~~~sh
python3 -B compact.py
~~~

巴黎时间 2026 年 12 月 26 日在本机运行通过，两次分别由主代理和第 48 位代理执行。脚本的三个分项用 $`10^{-7}`$ 为单位向上取整。算术区间与群律检验均采用整数或有理数。没有据此声称独立外部审查或 Lean 形式验证。

## 1　检验目标

统一记 $`m=(\ell-1)/2,\ A'=(\ell+1)/4`$，$`Q=-Q_*/(2\ell)`$，$`Q_*=\sum q_p\log p`$，$`q_p=\max\{0,-v_p(J)\}`$。取全部极点为指定坏位。$`J`$ 为下文有理椭圆曲线的 $`j`$ 不变量。记 $`B`$ 为按 III 同一归一化所得的有符号对数体积。每项的标号为 $`1\le j\le m`$，$`n=j+1,\ a=q_pj^2/(2\ell)`$。

下文对以下**明确范围**证明
```math
 \boxed{(B-Q)/A'<-0.6412798.}\tag{1}
```

- 各坏位上的输入可以是整个对数壳张量 $`M`$ 或整个极大整环 $`R^\nu`$，在任一槽乘一个阶至少 $`a`$ 的元素。乘法前后均可任意施加保持 $`M`$ 的线性同构，取并再作全纯包。
- 好位上允许 $`M`$ 与 $`R^\nu`$ 的全部保 $`M`$ 像。无穷处可以取半径 $`\pi^n`$ 的整个 Hermitian 张量球。也允许 [SCOPE.md §2–3、6](SCOPE.md) 所列的保格、共同全局代表和有限处一次额外单位乘法。小于这些界的任意其他定义同样适用。第 5 节另外检验了 Zhou 的显式公式。
- 这是 [IUT I 定义 3.1](https://www.kurims.kyoto-u.ac.jp/~motizuki/Inter-universal%20Teichmuller%20Theory%20I.pdf#page=61) 的输入。**未要求** [IV 定理 1.10 第 22 页](https://www.kurims.kyoto-u.ac.jp/~motizuki/Inter-universal%20Teichmuller%20Theory%20IV.pdf#page=22) 的额外 Legendre 域及 5 扭点条件。凡要援用第四篇原证明中的局部上界作前提，均应看另一组 [RAW.zh-CN.md](RAW.zh-CN.md) 的 A、B。这里用局部代数自行给出上述明确集合的上界。尚须独立说明第三篇的抽象输出全被这个范围覆盖，才能从本例单独否定原始 III。

## 2　可复核的有理点和输入

令
```math
 P=2195745961,\quad R=413891567044514092637683,\quad
 D=PR,\qquad \ell=10000121.
```
在 $`y^2=x^3+27D`$ 上用 [Elkies, ANTS XVI，式 (43) 后 17 个点](https://antsmath.org/ANTSXVI/papers/Elkies.pdf#page=13)，按脚本 XS 所列横坐标和正纵坐标，取以下系数线性组合
```math
 (28,-428,221,53,-199,468,137,-125,-40,58,0,-276,-224,480,40,60,73).
```
得到 $`(a_0/c^2,b_0/c^3)`$。这里用下标 0 区分标号 $`a`$。脚本按二进制展开同时做倍点与加法。若约分前坐标为 $`(x/z^2,y/z^3)`$，程序直接核查 $`d^2=\gcd(x,z^2)`$ 为完全平方、$`d\mid z,\ d^3\mid y`$，再精确相除。最后验证曲线方程和互素性。

| 检验 | 结果 |
|---|---|
| $`P,R,\ell`$ | 素数，$`6\ell+2<P<R`$，$`D\equiv3\bmod8`$ |
| $`b_0^2=a_0^3+27Dc^6`$，$`\gcd(a_0b_0,c)=1`$ | 成立，$`c>0`$ |
| $`\lvert a_0\rvert,\lvert b_0\rvert,c`$ 的二进制位数 | $`12212022,\ 18318035,\ 6105993`$ |
| $`v_2(c),v_3(c),v_P(c),v_R(c)`$ | $`1,0,5,0`$ |
| $`a_0\bmod8,\ a_0\bmod3`$ | $`1,1`$ |
| $`\gcd(c,\prod_{p\le\ell+1}p)`$，只乘素数 | 2 |
| $`H=\log(c/2)`$ | $`<4300000`$，只需 $`\log 2<0.7`$ |

按 [CERTIFICATE.md §5.1](CERTIFICATE.md) 的整系数模型构造，取 $`s=\pm1`$ 使 $`sb_0\equiv-1\bmod4`$，$`u\equiv-sb_0/a_0\bmod1728`$。令
```math
 A_2=(u-1)/4,\quad A_4=(u^2-a_0)/48,\quad
 A_6=(-u^3+72uA_4-sb_0)/864,\qquad
 E_0:\ Y^2+XY=X^3+A_2 X^2+A_4 X+A_6.
```
上述整除关系均由脚本核验。$`c_4=a_0,\ c_6=sb_0,\ \Delta=-D(c/2)^6`$。$`R`$ 虽不除 $`c`$，仍是乘法约化位，因为 $`R\nmid a_0`$ 且 $`v_R(\Delta)=1`$。其余判别式素因子处 $`a_0`$ 也为单位，故 $`E_0`$ 处处半稳定，有
```math
 q_P=31,\quad q_R=1,\quad
 q_p=6v_p(c/2)\ (p\nmid D),\qquad Q_*=6H+\log(PR).
 \tag{2}
```
取 $`F=\mathbb Q(i,E_0[6])`$，$`E_F=E_0\times F,\ K=F(E_0[\ell])`$。$`F`$ 正规，次数整除 $`2\cdot6\cdot48`$，与 $`\ell`$ 互素。所有极点都大于 $`\ell+1`$，且 $`\ell\nmid q_p`$，因为不除 $`D`$ 时非零的 $`v_p(c/2)\le H/\log(\ell+1)<\ell`$。到 $`F`$ 的赋值整数阶只再乘与 $`\ell`$ 互素的分歧指数。曲线在 2 好，模 2 的 $`x=0`$ 有一个 $`y`$，$`x=1`$ 有零个或两个 $`y`$，故迹为 $`\pm1`$，判别式 $`-7`$ 在 $`\mathbb F_\ell`$ 非平方。模 $`\ell`$ 像不可约。$`P`$ 处惯性给非平凡幺幂元，故像含 $`\mathrm{SL}_2`$，限制到 $`F`$ 后仍然如此。详见 [RAW.zh-CN.md §5](RAW.zh-CN.md) 的初等矩阵论证。

模域为 $`\mathbb Q`$。$`J`$ 在 $`P`$ 有极点，排除 [Explicit estimates 第 21 页命题 2.1](https://www.kurims.kyoto-u.ac.jp/~motizuki/Explicit%20estimates%20in%20IUTeich.pdf#page=21) 的全部例外。应用 [RAW.zh-CN.md §5](RAW.zh-CN.md) 的符号商、核、非零泛函和局部提升构造，得到 [I 第 61–62 页](https://www.kurims.kyoto-u.ac.jp/~motizuki/Inter-universal%20Teichmuller%20Theory%20I.pdf#page=61) 使用的几何数据。因有满 3 扭点，所有乘法位在 $`F`$ 上分裂。$`K`$ 含满 $`2\ell`$ 扭点，故所需的 Tate 参数根在各局部域内。

## 3　自足的局部上界

极点处先过非分歧扩张，单位和单位根不增加分歧，Tate 参数开 $`6\ell`$ 次根给
```math
 e=6\ell/\gcd(6\ell,q_p)=
 \begin{cases}6\ell,&p=P,R,\\ \ell,&p\nmid D.\end{cases}
```
由第 2 节可知 $`e\le p-2`$。定义 $`L=\log O^\times,\ I=L/(2p)`$，$`M=I^{\otimes n}`$，$`R^\nu`$ 是张量积的极大整环。此时 $`I`$ 为逆不同理想，$`R^\nu\subseteq M`$，乘子将 $`M`$ 送入 $`p^{\lfloor a\rfloor}M`$。[SCOPE.md §2](SCOPE.md) 给出局部上界
```math
 (n(1-1/e)-\lfloor a\rfloor)\log p\le(n-a+1)\log p .\tag{3}
```

好位只需看 $`2,3,\ell`$，其余 $`M=R^\nu`$。取 $`d=v_p(\mathfrak D)`$，令 $`a'=(\lfloor e/(p-1)\rfloor+1)/e,\ r=\min_{h\ge0}(p^h/e-h)`$。$`p^{a'}O\subseteq L\subseteq p^r O`$ 分别由指数、对数级数得到。第一项要用严格大于 $`1/(p-1)`$，第二项对每个整数 $`k>0`$ 使用 $`k/e-v_p(k)\ge r`$。由 [SCOPE.md §2 的迹对偶论证](SCOPE.md)，把其中 $`a_p,b_p`$ 改用本段 $`a',-r`$，保格作用后取包给出
```math
 (n(d+a'-r)+1)\log p .\tag{4}
```
这里 $`d+a'\ge v_p(2p)`$。即使再允许在一个槽额外乘一次 $`O^\times`$，因为 $`p^{\lceil a'-r\rceil}\xi L\subseteq L`$，把常数 1 放宽到 12 也足够。

- 在 2，$`E_0[2]`$ 非分歧。[ZHOU.md §4](ZHOU.md) 的模 2 单根和判别式平方类论证只需 $`D\equiv3\bmod 8`$。其余奇数扭点非分歧。故只由 $`i`$ 得到 $`e=2,\ d=1`$，有 $`a'=3/2,\ r=0`$。
- 在 3 和 $`\ell`$，只有对应特征的扭点能引入分歧。[RAW.zh-CN.md §6 和附记](RAW.zh-CN.md) 给 $`e\le p^2-1,\ d\le1+1/p`$。在 3 有 $`2\mid e,\ e\le8,\ a'\le1,\ r\ge-1`$，故 $`d+a'-r\le4`$。
- 在 $`p=\ell`$，Weil 配对给 $`p-1\mid e`$，故 $`a'\le2/(p-1)`$。$`e\le p^2-1`$ 给 $`r\ge-1`$，因 $`h\ge2`$ 时 $`p^h/e\ge h-1`$。所以 $`d+a'-r\le 2+1/p+2/(p-1)<2.001`$。此项并不需要普通性。

无穷处用 [SCOPE.md §3](SCOPE.md)，即使取整个张量球，对数体积也至多 $`n\log\pi+(n-1)\log 2/2<1.5n`$。

## 4　求和

设 $`W=1+1/A',\ V=W+1/A',\ \beta=1-12/(\ell(\ell+1))`$。平均后 $`\overline n=A'+1`$，$`\overline a=A'q_p/6`$，故把 $`-Q`$ 也计入后所有的 $`-\overline a`$ 项总计为 $`-\beta Q_*/6`$，已除以 $`A'`$。除 $`P,R`$ 外的极点的不同素数的对数和至多为 $`H-5\log P`$。于是
```math
 \begin{aligned}
 (\text{极点合计}-Q)/A' &\le
 (V-\beta)4300000+(-4V-\beta/6)\log P+(V-\beta/6)\log R\\
 &<-40.8676062,\\
 \text{其余项}/A' &\le 1.5W+
 \sum_{p=2,3,\ell}(C_pW+12/A')\log p<40.2263264,
 \quad(C_2,C_3,C_\ell)=(3,4,2.001).
 \end{aligned}
```
这就给出 (1)。脚本用 $`\log x=2\operatorname{arctanh}((x-1)/(x+1))`$ 和几何级数尾界计算。全程不需分解 $`c`$ 中的大素因子，不需素数分布假设，也不需把任何差当作渐近误差。


## 5　Zhou 的显式数值命题

本节另选相同曲线的 $`\mu_6`$ 数据，按 [ZHOU.md §3](ZHOU.md) 给定该版本的劈裂。应用 [Zhou I 第二版第 9–13 页](https://arxiv.org/pdf/2503.14510v2#page=9) 的记号。由 [ZHOU.md §2 式 (Z1)](ZHOU.md)，局部分数部一律用 1 控制即可。只须核对那里的 $`g_p/\log p`$ 也不超过上述三个常数。

- 极点有 $`e\le p-2`$，$`g_p/\log p=1-1/e`$。2 处代入 $`e=2,d=1`$ 得 $`5/2`$。3 处由 [ZHOU.md §4](ZHOU.md) 得 $`g_3/\log 3\le2+1/8+\log_3 4<4`$。
- 在 $`p=\ell`$ 处，约化 $`(a_0/c^2,b_0/c^3)=(4571676,4149846)=(x,y)`$。脚本逐元计数短曲线 $`Y^2=X^3-3xX-2y`$，得到迹 $`-105`$。由 $`c_4,c_6`$ 比例可知它是 $`E_0`$ 的 $`12s/c`$ 二次扭曲，故 $`E_0`$ 的迹也不被 $`p`$ 整除。于是有普通约化。若只核查普通性，短曲线的点 $`(10909,285)`$ 的 $`[p+1]`$ 倍为 $`(6053527,1084332)`$，不为零，结合 Hasse 界也足够。
- 普通约化给出 $`p`$ 扭点上一维约化核和一维约化商。也可从特殊纤维上 $`p`$ 次乘法的不可分次数 $`p`$ 及形式群 $`[p](T)`$ 模 $`p`$ 的首项次数为 $`p`$ 来理解。惯性在商上平凡，在核上作用于 Weil 配对所给出的圆分特征。故 $`e\mid p(p-1)`$，Zhou (1.9) 中要求严格大于 $`p(p-1)`$ 的额外对数项不出现。由 $`d\le1+1/p`$ 得 $`g_p/\log p\le2+1/p+1/(p-1)<2.001`$。

结论是按 Zhou 的定义，对 GEN50 有
```math
 \frac{B_Z-Q}{A'}\le\beta\,(\operatorname{RHS}_{1.9}-\operatorname{LHS}_{1.9})<-0.6412798.
```
这对该预印本的 (1.7)、(1.9) 都给出反例。也可对 [Zhou II 第二版第 4 页](https://arxiv.org/pdf/2510.05448v2#page=4) 取 $`M=N=D(c/2)^6,\ N'_\ell=N`$，依据同文命题 2.1(b) 与 2.2 的式 (3) 作相同检验。与 [ZHOU.md](ZHOU.md) 的 GEN41 相互独立之处为系数向量、辅助素数、完整坐标规模以及是否需要普通性，所用基点和局部理论有共同部分。

## 6　对公开的具体化方案

按 [LANA 2026 年 12 月 25 日版本的 ThetaRegion.lean 第 370–385 行](https://github.com/lana-agents/iut/blob/f1d9708eefeb26de1c79638a944c658bce1b605a/Iut/Concrete/ThetaRegion.lean#L370-L385)，两个命题对所有 InitialThetaData 量化。按 [Existence.lean 第 279–316 行](https://github.com/lana-agents/iut/blob/f1d9708eefeb26de1c79638a944c658bce1b605a/Iut/Concrete/Existence.lean#L279-L316)，本例有 $`\ell\ge7`$、$`[F:\mathbb Q]\mid576`$、全体坏位的阶与 $`\ell`$ 互素、至少一个异于 $`2,\ell`$ 的坏位、要求的模 $`\ell`$ 像和不在四个例外中的 $`J`$。约化和 Tate 商条件见第 2、3 节。

在这个具体模型中全用 $`M`$，分槽作用群为 $`\mathrm{GL}_{\mathbb Z_p}(I)`$。在坏位，[GAP.md 的局部等式](GAP.md) 给出 (3) 第一项的确切取包体积。只放在最后一槽和对全部可能位置取并得到相同的包，因为各槽的局部域相同，且这个理想在所有分量的半径一样。好位保格作用不改变 $`M`$，直接用 $`v_p(2p)-r\le2`$ 即可。无穷处同第 3 节。故两种读法都被 (1) 排除，即使在第 3 节放宽到任意保格作用后仍被排除。对 [Wall/EtaAlg.lean](https://github.com/lana-agents/iut/blob/f1d9708eefeb26de1c79638a944c658bce1b605a/Iut/Wall/EtaAlg.lean) 使用的接口，这也排除了同时满足其实现条件和通往该比较的 Wall 假设。没有对换了实现条件的任意抽象关系作此断言。

这里是将已核实的算术代入源代码定义的书面推导。尚未在 Lean 中构造 GEN50 的数据项。该项目[明确区分其版本和望月原文](https://github.com/lana-agents/iut/blob/f1d9708eefeb26de1c79638a944c658bce1b605a/README.md#L88-L98)。本节结论也按此区分。
