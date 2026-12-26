# 从普通整数环张量出发的高度估计

本篇保留 HEIGHT.md 第 1 节的算术条件，另加 [IUT I 定义 3.1(c)](https://www.kurims.kyoto-u.ac.jp/~motizuki/Inter-universal%20Teichmuller%20Theory%20I.pdf#page=62) 的选中坏位条件。这里去掉整个缩放对数壳必须出现在并集中的要求，改为普通整数的纯张量以及真正的局部群作用。第 1 节列明仍使用的包含关系。

## 1　所需的局部输入

在有理素数 $`p`$ 与固定标号 $`j`$ 处，取元组 $`(u_0,\ldots,u_j)`$，按 HEIGHT.md 的方式加权。令 $`K_i`$ 为相应完备域，$`O_i`$ 为整数环，$`\theta`$ 在最后一个因子中作用，$`\nu_p(\theta)=a=j^2q_{u_j}/(2\ell)`$。若未选中该位，令 $`\theta=1`$。对以下像要求其包含在投影到此元组后的全纯包中
```math
 (\alpha_0\otimes\cdots\otimes\alpha_j)
 \big(z_0\otimes\cdots\otimes z_{j-1}\otimes(\theta z_j)\big),\qquad z_i\in O_i .
 \tag{I}
```
这里 $`\alpha_i`$ 为绝对 Galois 群自同构所诱导的加性作用，扩张为 $`\mathbb Q_p`$ 线性作用。只需允许对每个不同的位独立选择，重复的位可用同一个选择。在 $`p<7`$ 只需恒等作用。包的计算与无穷位条件照 HEIGHT.md，不要求正的无穷位增益。若先取最大整数环 $`R`$ 再作 $`\theta R`$ 的操作，$`R`$ 含普通整数环的张量积，满足所需的起点条件。若各 $`z_i`$ 只许取单位，$`p\ge7`$ 亦足够，因为每个整数都是两个单位之差，作用在各因子上加性，最终包为加法子群。

这里 $`K`$ 恰取 $`F(E[\ell])`$，$`K_i`$ 为按定义 3.1(e) 所选的 $`K`$ 的完备域。体积须按每个元组的各域分量取包后加权，不从投影体积推出带额外线性关系的子集的体积。和原文的联系在第 6 节。本文不把 (I) 列为已独立形式化的 IUT 定理。

## 2　真实群作用的粗下界

暂省局部下标。写 $`E=e(K/\mathbb Q_p)`$，$`f`$ 为剩余次数，$`v=E\nu_p`$，$`L=(2p)^{-1}M`$，$`M=\log O^\times`$。对 $`p\ge7`$ 置
```math
 \gamma=-\min_{\alpha,z\in O\setminus\{0\}}\nu_p(\alpha z)
```
其中 $`\alpha`$ 遍历上述局部群自同构。对 $`p<7`$ 定 $`\gamma=0`$。$`O\subseteq L`$ 且各 $`\alpha`$ 保持 $`L`$，所以最小值存在，$`\gamma\ge0`$。由 GALOIS.md 与 LIFT.md，$`p\ge7`$ 时
```math
 \gamma=1-1/E\quad(E\le p-2),\qquad
 \gamma\ge1-4/E\quad(E\ge p-1).
 \tag{1}
```

下面证明第二式。先证 $`L/pL`$ 中 $`O`$ 的轨道所张成的子空间余维至多 2。若 $`\mu_p\not\subset K`$，$`O`$ 在 $`L/pL`$ 中像非零，因为 $`pL=M`$ 并不包含 $`O`$（见 LOCAL.md 第 2 节）。于是由 LIFT.md 至少得到迹核。

若 $`\mu_p\subset K`$，$`d_0=Ef`$ 为偶数。保留 JW 生成元 $`z_0,\ldots,z_{d_0}`$，此时先在主单位的交换化中写唯一关系 $`H z_0+p^s z_1=0`$，再把关系除去共同的 $`p`$ 幂以除去扭子。故 $`z_2,\ldots,z_{d_0}`$ 与来自 $`z_0,z_1`$ 的另一个向量构成 $`L`$ 的整基。$`O`$ 的模 $`pL`$ 像至少二维。确实，若 $`|\mu_{p^\infty}(K)|=p^w`$，则平常加性 Haar 体积在 $`\mu(O)=1`$ 下满足 $`\mu(M)=p^{-f-w}`$。取足够深的 $`U^a`$ 使对数同构至 $`\mathfrak m^a`$，则 $`[M:\mathfrak m^a]=p^{f(a-1)-w}`$。由此 $`[O:O\cap M]\ge p^{f+w}`$，且 $`w\ge1`$。在该二维或更大的像中取一个在 $`z_2,\ldots,z_{d_0}`$ 之一的方向非零的向量。若有非零尾部坐标，GALOIS.md 第 2 节的尾部剪切和交换给出整个 $`\langle z_3,\ldots,z_{d_0}\rangle`$。若只有 $`z_2`$ 坐标非零（允许另有来自 $`z_0,z_1`$ 的部分），则同一节保持 $`x_1,x_0`$ 的跨对代换先给出 $`z_3`$。从而余维至多 2。

再证 $`L\cap (2p)^{-1}\mathfrak m^5`$ 在 $`L/pL`$ 中的像余维至少 3。通过主单位 $`U^1`$ 的对数，模 $`U^5`$ 的商维数是 $`4f`$，且 $`(U^1)^p\subset U^5`$，因 $`p\ge7,\ E\ge p-1`$。若 $`1\le i\le4`$ 是单位减 1 的深度，LOCAL.md 第 1 节的 $`g(i)\le i`$。要使对数深度达到 5，必有两个最低项并列，故 $`E=(p-1)p^a i`$。四个 $`i`$ 中至多一个能满足，而在该层首项相消的空间维数至多 1。于是对数深度至少 5 的单位在 $`U^1/U^5`$ 中像维数至多 1，且包括全部主单位扭子。严格地，令 $`U_0=\{u\in U^1:\log u\in\mathfrak m^5\}`$，则
```math
 [M:(M\cap\mathfrak m^5)+pM]=[U^1:U_0(U^1)^p]
 \ge[U^1:U_0 U^5]\ge p^{4f-1}.
```
这里没有使用 $`\log U^5\subseteq\mathfrak m^5`$。前段轨道张成不可能包含于此子空间。故至少一个轨道元素的 $`2p`$ 倍有深度至多 4。这给出式 (1)。

## 3　平方标签抵消取整损失

令 $`\Gamma_0=\sum_{p,u\mid p} n_u\gamma_w\log p`$，$`A=(\ell+5)/4`$，$`A'=A-1=(\ell+1)/4`$，$`C=(\ell+1)/24=A'/6`$。取 $`p^{\lceil a\rceil}z`$ 作为乘上 $`\theta`$ 后的末因子是允许的，因为 $`p^{\lceil a\rceil}O\subseteq\theta O`$。各因子同时达到 $`\gamma`$ 后，在每个域分量都得到同样的赋值。故
```math
 B-Q\ge\sum_{p,u\mid p}n_u\left(A\gamma_w-Cq_u+\frac{q_u}{2\ell}-\delta_u\right)\log p ,
 \tag{2}
```
其中 $`\delta_u`$ 为 $`\lceil a\rceil-a`$ 对 $`1\le j\le m=(\ell-1)/2`$ 的平均。未选中则 $`\delta_u=0`$。在任何处还可只用恒等作用，避免把非整数幂改成上取整。

选中坏位时，$`E q_u`$ 为 Tate 参数在 $`K_w`$ 上的整数阶。满 $`6\ell`$ 阶扭点给 $`6\ell\mid E q_u`$。由于 $`F`$ 上的阶与 $`\ell`$ 互素，且 $`K/F`$ 的 Galois 群嵌入 $`\mathrm{GL}_2(\mathbb F_\ell)`$，其阶只含一个因子 $`\ell`$，所以 $`M_0=E q_u/(2\ell)`$ 为与 $`\ell`$ 互素的整数，且 $`\ell\mid E`$。于是
```math
 a=j^2M_0/E,\qquad
 E(1-\delta_u)=\frac1m\sum_{j=1}^m(j^2 M_0\bmod E)
 \ \ge\ \frac{m+1}2=A'.
```
余数取最小非负值，不为零，且模 $`\ell`$ 两两不同。这是以下抵消的关键。若 $`7\le p,\ E\le p-2`$，则
```math
 A\gamma_w-\delta_u\ \ge\ A'-1/E
 \ \ge\ A'-\frac{q_u}{6\ell}.
 \tag{3}
```
式 (3) 只用真实群可达到的整数轨道。若仅估计 $`\delta_u\le1`$，在大的固定 $`\ell`$ 下会失去所需斜率。

## 4　固定次数上界和辅助素数时的有限例外

设 $`[k:\mathbb Q]\le D`$，固定 $`\ell`$。取 $`p>24AD\ell+1`$，记 $`b_u,t_0,t_1,t_\infty`$ 如 HEIGHT.md 第 4 节。在选中坏位，$`b_u=1`$，$`t_\infty=q_u\ge1/D`$。若 $`E\ge p-1`$，由 $`4A/E\le q_u/(6\ell)`$ 及 $`\delta_u\le1`$ 得式 (3) 仍成立。在其他位，由式 (1) 和 HEIGHT.md 式 (2) 的证明，有
```math
 A\gamma_w\ge A'\left(b_u-\frac{t_0}3-\frac{t_1}2-
 \frac{t_\infty}{6\ell}\right).
```
大分歧时只需 $`4/E\le1/(6D\ell)`$。小素数的 $`b_u`$ 贡献（包括实际不同理想指数的修正）和取整损失均有只依赖 $`D,\ell`$ 的上界，第三节中未按域次数归一的极点幂项则仍对所有素数精确保留。

由 [OpenAI 的 Vojta 定理 A](https://github.com/openai/math/blob/main/preprints/Vojtas-conjecture-and-strong-Bombieri-Lang-December-11-2026/build/main.tex#L214-L274) 对 $`J`$ 与 $`0,1728,\infty`$ 的估计以及乘积公式，
```math
 \begin{aligned}
 B-Q&\ge C(1-1/\ell)(h-Q_*)+\frac{Q_*}{3\ell}
      -A'\varepsilon h-O_{D,\ell,\varepsilon}(1)\\
 &\ge \left(\frac{1}{3\ell}-A'\varepsilon\right)h-O_{D,\ell,\varepsilon}(1).
 \end{aligned}\tag{4}
```
这里 $`C(1-1/\ell)>1/(3\ell)`$ 对 $`\ell\ge5`$ 成立。第一行中小素数处的选中极点也保留 $`+q_u/(2\ell)`$，允许额外扣 $`q_u/(6\ell)`$，故没有用小素数的极点阶有界之类的假设。取 $`\varepsilon=1/(6\ell A')`$，斜率为 $`1/(6\ell)>0`$。故在这些条件下，固定次数上界和 $`\ell`$ 时，违反比较的 $`J`$ 至多有限多个。

## 5　有内部共轭时可令辅助素数改变

另允许 (I) 在同一包内采用任意位置。沿用 CONJUGATES.md 的 $`F_2,x,r_p,R_*,d`$ 和第 4 节体积条件，惟将缩放完整壳的要求换成 (I)。结论仍是给定次数上界时，若 $`F_2`$ 有一个自同构不保持 $`J`$，违反比较的 $`(J,\ell)`$ 至多有限多。

为证此事，先注意任何选中位对 $`\ell\ge11`$ 有 $`\gamma\ge1-4/\ell\ge1/2`$，因为选中位上 $`E\ge\ell`$。此处需排除 $`p<7`$，它们的总损失至多 $`\log30`$。每个元组可以用使 $`q`$ 最小的位置。其取整项至多是该元组所有位置均为选中位的示性函数，取期望后至多为单个位置选中的概率。因此 CONJUGATES.md 式 (5) 可改写为
```math
 B\ge (A-2)\Gamma_0-C R_*-O_d(h/\ell^2)-\log30.
```
另一方面，当 $`p>24d+7`$ 时，在未接触标记的地方仍有 $`\gamma\ge1-1/e_v`$，在接触标记的地方有 $`1\le\gamma+2t_\infty/(3\ell)`$。得
```math
 d(F_2)+N_{F_2}(x)\le\Gamma_0+2h/(3\ell)+O_d(1).
```
$`\ell`$ 处当 $`\ell\ge11`$，$`\gamma\ge1-4/(\ell-1)\ge1/2`$，故 $`\Gamma_0\ge\tfrac12\log\ell`$。若失败序列有 $`\ell\to\infty`$，则必有 $`h\to\infty`$ 且 $`\Gamma_0\le R_*/6+O_d(h/\ell+1)`$。结合 CONJUGATES.md 式 (1) 矛盾。$`\ell`$ 有界已由式 (4) 处理。


## 6　原文允许哪些操作

按下面的顺序可以检查 (I) 与原文的联系。令 $`T=\bigotimes K_i`$，$`R=\mathcal O_T`$ 为所有简单分量整数环的乘积。

- [IUT III 命题 3.1(ii)](https://www.kurims.kyoto-u.ac.jp/~motizuki/Inter-universal%20Teichmuller%20Theory%20III.pdf#page=93) 给出单个域的嵌入，在其余位置张量上 1，并指定各域分量的全纯整结构。[命题 3.4(i)–(ii)](https://www.kurims.kyoto-u.ac.jp/~motizuki/Inter-universal%20Teichmuller%20Theory%20III.pdf#page=101) 的单标号乘法作用因而按该位置的标量乘法实现。
- [例 3.6(ii)、命题 3.7(ii)、(v) 及定义 3.8(i)](https://www.kurims.kyoto-u.ac.jp/~motizuki/Inter-universal%20Teichmuller%20Theory%20III.pdf#page=107) 在第 107、110、112 页描述局部分式理想。先在 $`K_v`$ 上取理想，改用单个 packet 时写明局部理想是子模且有全 $`\mathbb Q`$ 张成，又使用了由幺半群元素生成的局部分式理想。若在包的简单域分量上按通常的标量延拓取生成的理想，所得为 $`\theta R`$，故包含 (I) 所需的起点。同样，若只延拓到普通张量整数环，也有该包含。仅凭全 $`\mathbb Q`$ 张成则推不出这个结论，例如 $`p\theta R`$ 也有全张成。[命题 3.5(ii)](https://www.kurims.kyoto-u.ac.jp/~motizuki/Inter-universal%20Teichmuller%20Theory%20III.pdf#page=104) 关于壳中的像的包含方向，单独看也不会保证出现整个缩放壳。
- [命题 3.9(i)–(iii)](https://www.kurims.kyoto-u.ac.jp/~motizuki/Inter-universal%20Teichmuller%20Theory%20III.pdf#page=115) 归一化 $`R`$ 的体积为零，标量作用引入按相应权重计算的次数。[注记 3.9.5(i)](https://www.kurims.kyoto-u.ac.jp/~motizuki/Inter-universal%20Teichmuller%20Theory%20III.pdf#page=126) 用各简单分量的整环倍数或圆盘取包。若原区域本身就是 $`R`$ 下生成的分式理想，起点与乘积体积相合。若只知道体积，不能从一个数值恢复它在每个简单分量上的具体像。
- [定理 3.11(i)–(ii)](https://www.kurims.kyoto-u.ac.jp/~motizuki/Inter-universal%20Teichmuller%20Theory%20III.pdf#page=154) 中 (Ind1) 是 procession 自同构引入的不确定性，(Ind2) 另按因子作用。前者可参照 [I 第 33–34 页](https://www.kurims.kyoto-u.ac.jp/~motizuki/Inter-universal%20Teichmuller%20Theory%20I.pdf#page=33)、[第 96 页](https://www.kurims.kyoto-u.ac.jp/~motizuki/Inter-universal%20Teichmuller%20Theory%20I.pdf#page=96)、[第 119–120 页](https://www.kurims.kyoto-u.ac.jp/~motizuki/Inter-universal%20Teichmuller%20Theory%20I.pdf#page=119) 的逐位范畴、胶囊与全体多同构。固定标号时，同一位重复用同一范畴自同构是自然的代表，这不涉及交换不同的素位。若所有这些代表都在**固定目标整结构**的同一个并中作用，且 Kummer 对应保留出发时的实际区域，则得 (I)。若自同构连同目标整结构一起运输，或只承认某种带额外条件的代表，则要另证。[作者《Essential Logical Structure》§3.10，第 148–150 页](https://www.kurims.kyoto-u.ac.jp/~motizuki/Essential%20Logical%20Structure%20of%20Inter-universal%20Teichmuller%20Theory.pdf#page=148) 将原 Θ 数据列为可能性之一，再扩大可能性范围。这支持保留起点。原文 III 第 175 页的 prime-strip 限制和第 162 页对传输的讨论仍需检查。无穷处只要单位圆盘，亦应按所取表示核对。
- 下界只需合适的代表进入投影，不要求拼出一个同时取到各投影极值的单一全局对象。第 5 节再用各个位置的像取并，额外依赖标号置换是否计入同一个输出。上面的有限例外结论均不把这些解释问题省去。

## 7　局部加强，去掉大素数截断

这里给出对第 2 至 4 节的加强，可用来随次数改变基域。先说明 (I) 所用范围还可缩小。固定一个位，取使 $`r=-E\gamma`$ 达到的自同构 $`\alpha`$。可令每处只有一个单位 $`z`$，在所有位置、所有标签上重复使用它与同一个 $`\alpha`$，仍足以得到式 (2)。未选中时直接用达到 $`r`$ 的单位。这样的单位存在，因为每个非单位是两单位之差。选中且 $`p\ge7`$ 时，令 $`t`$ 为使 $`\alpha(\mathfrak m^t)`$ 仍达到 $`r`$ 的最大整数，$`0\le t< E`$。对每个 $`j`$ 固定 $`\theta_j`$，写 $`b_j=v(\theta_j)\bmod E`$，由第 3 节这些整数非零且相异。按 $`h_j=t+E-b_j`$ 递增的顺序调整已达到 $`r`$ 的单位 $`z`$。若
```math
 v\big(\alpha(p^{-\lceil a_j\rceil}\theta_j z)\big)>r,
```
就在 $`z`$ 上加一个 $`\mathfrak m^{h_j}`$ 的元素，使这一项恰为 $`r`$。这可做到，因为 $`p^{-\lceil a_j\rceil}\theta_j\mathfrak m^{h_j}=\mathfrak m^t`$。更深层的修正映到 $`\mathfrak m^{t+1}`$ 再经 $`\alpha`$，赋值严格较大，故保留已达到的界。$`p<7`$ 时只用恒等与单位 1。此论证能处理要求每位重复用同一单位的情形，仍须允许按位选择这些单位。

由 LIFT.md 式 (6)，对 $`p\ge7`$，$`N=\sum_\alpha\alpha(O)`$ 在 $`L/pL`$ 中余维至多 1。当 $`p\nmid E`$ 时有 $`N=L`$，所以 $`\gamma=\rho`$。当 $`p\mid E`$ 时，若 $`E\ge2p`$，考虑 $`U^1/U^3`$，其中 $`(U^1)^p\subseteq U^3`$。令 $`H=\{u:v(\log u)>0\}\subset U^1`$。第 $`i=1,2`$ 层有 $`g(i)\le pi-E\le0`$，至多一层首项并列，在该层核维数至多一。故
```math
 [M:(M\cap\mathfrak m)+pM]=[U^1:H(U^1)^p]\ge[U^1:HU^3]\ge p^{2f-1}.
```
若 $`f=1`$ 且并列有核，按 LOCAL.md 第 2 节 $`\mu_p\subset K`$，于是 $`p(p-1)\mid E`$，可以照样用前四层，得 $`p^{4f-1}`$ 的下界。其他情况已有至少 $`p^2`$。所以 $`\gamma\ge1`$。当 $`E=p`$，第 1 层无并列，$`g(1)=0`$，故 $`f\ge2`$ 时仍然 $`\gamma\ge1`$。若 $`E=p,f=1`$，前两层用 $`g(i)\le2`$ 得 $`\gamma\ge 1-2/E`$。结合 LOCAL.md 第 1 节的驯情形，统一得到
```math
 \gamma\ge1-1/E
 \quad\text{除非 } f=1,\quad E=p\ \text{或}\ (E=p-1,\ \mu_p\subset K),
```
而两个例外中都有 $`\gamma\ge1-2/E`$。

选中位有 $`\ell\mid E,\ p\ne\ell`$，故只需考虑 $`f=1,E=p-1,\mu_p\subset K`$ 的例外。满 $`6\ell`$ 扭点与 Weil 配对保证 $`6\ell\mid p-1`$。此时 $`3\mid\gcd(E,M_0)`$，第 3 节中 $`m`$ 个不同且非零的余数都是 3 的倍数，均值至少 $`3A'`$，从而
```math
 A\gamma-\delta_u\ \ge\ A'+(A'-2)/E\ \ge\ A'-1/E.
```
故式 (3) 对全部 $`p\ge7`$ 成立。未选中处若遇上述例外，由 $`f=1`$ 得 $`\ell=p`$ 或 $`6\ell\mid p-1`$，所以 $`E\ge2A`$，即 $`A\gamma\ge A'`$。其他未选中处用 $`E\ge e_u`$ 及 HEIGHT.md 第 4 节的局部论证即可，无需 $`k_u`$ 驯分歧。综合得到对所有 $`p\ge7`$ 的局部估计
```math
 A\gamma_w-\delta_u\ge
 A'\left(b_u-\frac{t_0}{3}-\frac{t_1}{2}-\frac{t_\infty}{6\ell}\right)-\frac{q_u}{6\ell}.
 \tag{5}
```
式 (5) 为统一书写在选中位也扣去了 $`A't_\infty/(6\ell)`$，但推导式 (4)、(6) 均在选中位直接用更强的式 (3)，只在未选中位扣这一项。这里在野处也以 $`1-1/e_u+\mathbf1_{\rm 接触}/e_u`$ 定义 $`b_u`$，不把它等同于实际不同理想的贡献。

以 HEIGHT.md 第 6 节的相对截断不等式为前提，取 $`F_0\subseteq k`$、$`[k:F_0]\le b`$。因 $`b'_u\le b_u`$ 且 $`p<7`$ 可用 $`O(A\log30)`$ 处理，对任意 $`\varepsilon,\delta>0`$，
```math
 B-Q\ge C(1-1/\ell)(h-Q_*)+
 \frac{Q_*}{3\ell}-A'\varepsilon h-
 O_{b,\varepsilon,\delta}\!\left(A[F_0:\mathbb Q]^\delta(1+d(F_0))\right).
 \tag{6}
```
于是固定 $`\ell`$ 取第 4 节的容差，HEIGHT.md 末节关于次数可变时失败序列的必要条件仍成立。对于绝对判别式版本，排除 $`p\le\max(5,D)`$ 即可保证其余 $`k_u`$ 驯分歧。
