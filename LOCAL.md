# 有限处对数格的最小赋值与乘法稳定子

本篇补充 HEIGHT.md 和 GAP.md。所有公式以选定的局部整格为对象。对于改变整体表示、重标号或 Kummer 选择的操作，仍需另行判断其是否以此格方式实现。局部域单位与对数的标准背景可见 [Neukirch《Algebraic Number Theory》第 II 章](https://www.math.toronto.edu/~ila/Neukirch_Algebraic_number_theory.pdf#page=148)。下述推导按本项目的记号独立给出，未核定其文献优先权。

## 1　最小赋值

设 $`K/\mathbb Q_p`$ 有限，$`v(\pi)=1,\ v(p)=e`$，$`O`$ 为整数环，$`\mathfrak m`$ 为极大理想，剩余域 $`\kappa`$ 的次数 $`f`$。令
```math
 U^i=1+\mathfrak m^i,\quad M=\log U^1,\quad L=(2p)^{-1}M,\quad
 H=\min v(M\setminus\{0\}),\quad D=\min\{i\in\mathbb Z:\mathfrak m^i\subseteq M\}.
```
$`M`$ 是闭的满 $`\mathbb Z_p`$ 格，因为它为紧群的连续像且包含 $`\mathfrak m^{\lfloor e/(p-1)\rfloor+1}`$。对数杀掉所有有限阶单位。其在主单位群中的核恰为该群的扭子群，因为每个元素的高 $`p`$ 次幂都会进入对数单射范围。记
```math
 s=e/(p-1),\qquad g(i)=\min_{r\ge0}(p^r i-er),\qquad h=g(1).
```
当 $`p=2`$ 时，除非另有说明，假设 $`\mu_4,\mu_3\subset K`$，所以 $`e`$ 为偶数且 $`f\ge2`$。这在 [IUT I 定义 3.1(a)–(c)](https://www.kurims.kyoto-u.ac.jp/~motizuki/Inter-universal%20Teichmuller%20Theory%20I.pdf#page=61) 的有限处成立，使用 Weil 配对。

有以下精确公式
```math
 \rho=-\min_{x\in L\setminus\{0\}}\nu_p(x)=1+\nu_p(2)-H/e,\qquad \nu_p=v/e .
```
除 $`p`$ 为奇素数、$`f=1`$、$`s=p^a`$（$`a\ge0`$）同时成立的情况外，$`H=h`$。在例外情形令 $`u=p^a`$，则
```math
 H=h+\min\{u,\ v(1+\pi^e/p)\}.
```
允许 $`v(0)=+\infty`$。

**证明。** 若 $`v(t)=i\ge1`$，对数级数中 $`n`$ 次项的赋值为 $`ni-e\nu_p(n)`$，对每个固定的 $`\nu_p(n)`$ 以 $`n=p^r`$ 最小。相邻最小候选的差为 $`(p-1)p^r i-e`$，故只在 $`p^ri=s`$ 时会有两项并列。无并列时赋值即 $`g(i)`$，首项在相应的分次商上给出非零标量乘 Frobenius 的幂。并列时，两项合并后在剩余域上相当于 $`y+\lambda y^p`$，其中 $`\lambda\ne0`$。若 $`f>1`$，该式不恒为零，故 $`i=1`$ 时可达 $`h`$。若 $`p`$ 奇且 $`s=u=p^a`$、$`f=1`$，则 $`U^1/U^2`$ 由 $`1+\pi`$ 生成，$`\log U^2`$ 的最低赋值为 $`g(2)=h+u`$，因为 2 处无并列。对 $`\log(1+\pi)`$，低于 $`h+u`$ 的项只可能来自 $`u,pu`$，和为 $`\pi^u(1+\pi^e/p)/u`$。两者取小即得公式。

## 2　何处开始包含整个理想

记 $`T=\mu_{p^\infty}(K)=\mu_{p^w}`$。有
```math
 D=\lceil s\rceil+
 \begin{cases}
 1& w\ge1\ \text{且}\ K(\mu_{p^{w+1}})/K\ \text{分歧},\\
 0&\text{其余情形}.
 \end{cases}\tag{1}
```

**证明。** 若 $`\mu_p\not\subset K`$，并列项给出的剩余映射也没有非零核。否则 $`s`$ 是整数，某个单位 $`\bar a`$ 满足 $`1+(\pi^e/p)\bar a^{p-1}=0`$（按剩余解释）。由 Hensel 引理把它提升为 $`((1+\pi^s a)^p-1)/(p\pi^s a)=0`$ 的根，即得到一个非平凡 $`p`$ 次单位根。故所有赋值为 $`g(i)`$，第 $`i=\lceil s\rceil`$ 层起全部可达，首层的剩余映射满而更深处可直接取指数。第 $`\lceil s\rceil-1`$ 层不可达，因为在 $`i<s`$ 时 $`g(i)<i`$，而 $`g(i)`$ 严格递增。

若 $`\mu_p\subset K`$，则 $`s`$ 为整数。$`U^s`$ 对数在第 $`s`$ 层的像是余维 1 的超平面，因为剩余映射的核恰有 $`p`$ 个元素。更深处由指数全部可得。令
```math
 W=\{u\in U^1:\log u\in\mathfrak m^s\}.
```
对 $`u\in W`$，$`u^p/\exp(p\log u)\in T`$。映至 $`T/T^p`$ 后核恰为 $`TU^s`$。事实上，若 $`a^p\in U^{ps}`$，则 $`a\in U^s`$，因为 $`v(a-1)<s`$ 时 $`v(a^p-1)=p v(a-1)`$。这给出核的一边，另一边由 $`u\in U^s`$ 时 $`u^p\in U^{ps}`$ 以及这个深度下的指数对数互逆得到。因此 $`M`$ 填满第 $`s`$ 层当且仅当存在 $`u\in U^1`$ 与原始 $`\zeta\in T`$ 使 $`u^p/\zeta\in U^{ps}`$。反向使用 $`\log(u^p/\zeta)=p\log u`$ 即可。

这又等价于下一层圆分扩张不分歧。若有这样的近似根，令 $`\gamma=\zeta_p-1`$，则 $`\gamma`$ 的赋值为 $`s`$。把 $`(1+\gamma Z)^p=u^p/\zeta`$ 减去 1 并除以 $`\gamma^p`$，模极大理想成为 $`Z^p-Z=b`$，导数为 $`-1`$。所以在非分歧扩张中可取根。反之，设 $`\alpha^p=\zeta`$ 在非分歧扩张中，Galois 共轭之比属于 $`\mu_p`$，故 $`\alpha\bmod\mathfrak m^s`$ 不变。按 $`\pi`$ 作 Teichmüller 数位展开，前 $`s`$ 位逐位下降至 $`K`$。取其截断 $`u`$ 即满足要求。

若第 $`s`$ 层填满，还需排除 $`D<s`$。此时任一 $`\zeta\in T`$ 都有上述近似根。若 $`v(\log u)=s-1`$，则 $`p\log u`$ 的赋值为 $`ps-1>s`$（本篇二进假设保证 $`e>1`$）。将 $`u^p`$ 写为扭子乘 $`\exp(p\log u)`$，再除以该扭子的近似根的 $`p`$ 次幂，即得某 $`a`$ 满足 $`v(a^p-1)=ps-1`$。低于 $`ps`$ 的这种深度必被 $`p`$ 整除，矛盾。由此证得 (1)。

## 3　稳定子、最优损失和有限计算

令 $`R=(M:M)=\{x\in K:xM\subseteq M\}`$，$`c=D-H`$。$`R\subseteq O`$，因为负赋值乘子会破坏最低赋值。它在 $`O`$ 中的导子恰为 $`\mathfrak m^c`$，由 $`\mathfrak m^i M=\mathfrak m^{i+H}`$ 立即得到。于是
```math
 k(x)=\max\{n\in\mathbb Z:p^{-n}x\in R\},\qquad
 \left\lfloor\frac{v(x)-c}{e}\right\rfloor\le k(x)\le\left\lfloor\frac{v(x)}e\right\rfloor .
 \tag{2}
```
下界在每一个固定的整数赋值层上均能达到。记左式为 $`k_0`$，试探值 $`p^{-k_0-1}x`$ 的赋值 $`b`$ 满足 $`c-e\le b<c`$。若 $`b<0`$，自然不属于 $`R`$。若 $`0\le b<c`$，则并非该层所有元素都属于 $`R`$。否则任一更深元素均为两个该层元素的差，使 $`\mathfrak m^b\subseteq R`$，矛盾。选取该层的非成员并反向缩放即得。遍历全部层，$`(\nu_p(x)-k(x))\log p`$ 的最大值恰为 $`(c+e-1)\log p/e`$。

对于特定 $`x`$，若 $`c>0`$，只需算 $`O/\mathfrak m^c`$ 里 $`\pi^{-H}M\bmod\mathfrak m^c`$ 的乘法稳定子。取剩余域一组 $`\mathbb F_p`$ 基 $`\bar a_i`$，$`M`$ 模 $`\mathfrak m^D`$ 由 $`\log(1+[a_i]\pi^r)`$（$`1\le r<D`$）生成，因为逐层可消去 $`U^1/U^D`$，且 $`\log U^D\subseteq\mathfrak m^D`$。若 $`D=s`$ 而 $`U^s`$ 的像只有余维 1，这个包含关系仍然足够。级数可用 $`rn-e\lfloor\log_p n\rfloor`$ 的最终下界明确截断。若不预知 $`D`$，可先以 $`\lfloor s\rfloor+1`$ 替换 $`D`$ 算出格，再检测各理想是否包含。最后从 (2) 的上界向下逐个检验即可。

这说明 GL 放宽模型中 GAP.md 式 (B) 的局部项有一个精确有限算法。它不假设所有自同构都出现在 IUT 的 (Ind2) 中。

## 4　稳定子的剩余域

若 $`c>0`$，则 $`R`$ 在 $`\kappa`$ 中的像恰为 $`\mathbb F_p`$。只需证明 $`f>1`$ 的情况。记
```math
 \operatorname{gr}_i M=(M\cap\mathfrak m^i)/(M\cap\mathfrak m^{i+1})\ \subseteq\ \kappa ,
```
以 $`\pi^i`$ 识别。$`R`$ 的像是一个子域，它保持每个分次子空间。若 $`D=s+1`$，则第 $`s`$ 层余维为 1，故子域次数同时整除 $`f,f-1`$，只能为 1。

若 $`D=\lceil s\rceil`$，由 $`c>0,f>1`$ 有 $`s>1`$。令 $`i=D-1\ge s/2`$。第 $`i`$ 层不满，否则可用 $`\mathfrak m^D`$ 补齐整个 $`\mathfrak m^i`$。假设 $`R`$ 的剩余域含 $`b\notin\mathbb F_p`$。反复取 $`p^f`$ 次幂取极限，得到 $`B=[b]\in R`$，这里 $`R`$ 由闭条件定义。取 $`C`$ 为 Teichmüller 单位使 $`C^p=B`$。对任意 $`t\in\mathfrak m^i`$，
```math
 B\log(1+t)-\log(1+Ct)\in M.
```
第 $`p`$ 项恰消失。除下述例外，第 $`n>1,n\ne p`$ 项的赋值严格大于 $`i`$。事实上只要验证 $`(n-1)i>e\nu_p(n)`$，按 $`r=\nu_p(n)`$ 只需考虑 $`r=1`$ 时的 $`2p`$ 与 $`r\ge2`$ 时的 $`p^r`$。用 $`s\le2i`$，$`r=1`$ 时 $`2p-1>2(p-1)`$。$`p\ge5,r\ge2`$ 时 $`p^r-1>2r(p-1)`$。$`p=3`$ 只须另查 $`r=2`$ 且 $`s=2i`$，即 $`s=2`$。$`p=2`$ 时 $`s=e`$ 为偶数，$`e=2`$ 时 $`\mu_4\subset K`$ 而 $`\mu_8`$ 的绝对分歧指数为 4，故下一层分歧，已由前段处理。$`e\ge4`$ 时 $`i=e-1`$ 给 $`3i>2e`$，更大的 $`r`$ 也成立。这样第 $`i`$ 层得到 $`(B-C)t`$ 的全部剩余，矛盾。

最后 $`p=3,s=2,e=4`$ 时 $`D=2`$ 强迫 $`\mu_3\not\subset K`$，否则下一层 $`\mu_9`$ 要求绝对分歧指数为 6 的倍数。此时 $`\operatorname{gr}_1 M=0`$。取 $`t=\pi [a]`$，第 1 层另有 $`n=9`$ 的贡献，故对所有 $`a\in\kappa`$ 都需有
```math
 (b-\bar C)a+(b-\bar C^9)(\overline{\pi^4/3})^2a^9=0.
```
若 $`f>2`$，两个 Frobenius 幂不同，首系数非零，矛盾。若 $`f=2`$，则 $`u=\overline{\pi^4/3}`$ 满足 $`u^2=-1`$。这使 $`-1/u`$ 在 $`\mathbb F_9`$ 中为平方，因为其中乘法群为 8 阶循环群，4 阶元素为平方。由第二节的 Hensel 判据得到 $`\mu_3\subset K`$，仍矛盾。

## 5　对一个已知乘子的快速检验

若 $`f\ge2`$ 且第 $`H`$ 层满，令 $`v=v(x)`$，$`k_0=\lfloor(v-c)/e\rfloor`$，
```math
 z=H+v-e k_0,\qquad D\le z\le D+e-1\le ps .
```
则 $`z=ps`$ 时 $`k=k_0`$，其他情形有
```math
 k_0\le k\le k_0+\nu_p(z).
 \tag{3}
```
特别是 $`p\nmid z`$ 时已知精确答案。

**证明。** 令 $`a=k-k_0>0`$。由第 $`H`$ 层满和 $`p^{-k}xM\subset M`$，第 $`z-ae`$ 层也满。若 $`z=ps`$，则 $`D=s+1`$，即第 $`s`$ 层不满，而将 $`z-ae`$ 层乘 $`p^{a-1}`$ 即可填满第 $`s`$ 层，矛盾。

若 $`s<z<ps`$，在 $`\log u\in\mathfrak m^{z-ae}`$ 的 $`u\in U^1`$ 上考虑同态
```math
 u\ \longmapsto\ u^{p^a}/\exp(p^a\log u)\quad\bmod T^{p^a}\quad\in T/T^{p^a}.
```
目标为循环群，所以核中必有元素使 $`\log u`$ 的赋值恰为 $`z-ae`$。否则满的第 $`z-ae`$ 层是循环群的商，与 $`f\ge2`$ 矛盾。除以适当扭子后，有 $`v(y^{p^a}-1)=z`$。每次取 $`p`$ 次幂后的深度只要低于 $`ps`$，便是之前的深度的 $`p`$ 倍，故 $`p^a\mid z`$。若 $`z=s`$，改用 $`a+1`$ 次，末次所得深度是 $`ps`$，末次输入深度必为 $`s`$，此前 $`a`$ 步同理。证毕。

用于选中坏处时，$`\ell\ne p`$，$`\ell\mid e`$，且 $`K`$ 含 $`\mu_\ell`$，故 $`e=(p-1)p^r`$ 时只有 $`\ell\mid p-1`$ 才有可能。若 $`\operatorname{ord}_\ell(p)>1`$，有 $`f\ge2`$，且第 $`H`$ 层满。取 $`x=\theta_j`$，$`v(x)\bmod\ell`$ 为某个非零常数乘 $`j^2`$。于是 $`1\le j\le m=(\ell-1)/2`$ 的 $`z_j`$ 两两不同模 $`\ell`$。在 $`e=\ell`$ 时，(3) 给出整组误差上界
```math
 0\le\frac1m\sum_j(k(\theta_j)-k_0(\theta_j))
 \le \frac{\ell}{m(p-1)}+\frac{\lfloor\log_p(D+\ell-1)\rfloor}{m}.
```
这是在长度为 $`\ell`$ 的整数区间中，分别数各 $`p^h`$ 的倍数所得，不需要计算实际单位部分。

## 6　绝对分歧指数为 $`\ell`$ 时的精确答案

下面是一类可以不用逐元素计算的情形。保持 $`p`$ 为奇素数，$`\ell\ne p`$ 是至少 5 的素数，$`K_0/\mathbb Q_p`$ 非分歧且含 $`\mu_\ell`$。设
```math
 K=K_0(\pi),\qquad \pi^\ell=p\epsilon,\quad\epsilon\in O_{K_0}^\times .
```
对 $`x=\pi^a u`$，$`u\in O_{K_0}^\times`$、$`\ell\nmid a`$，有
```math
 \boxed{k(x)=\left\lfloor\frac{a-c}{\ell}\right\rfloor.}
 \tag{4}
```
若 $`F/\mathbb Q_p`$ 非分歧且 $`q\in F`$ 为 Tate 参数，$`\ell\nmid\operatorname{ord}_F q`$，可在非分歧部加入必要的单位根，取 $`\pi=(q^{1/\ell})^\alpha p^\beta`$，其中 $`\alpha\operatorname{ord}_F q+\ell\beta=1`$。那么 $`q^{j^2/(2\ell)}`$ 在包含该元素的上述情形中满足假设。事实上 $`a=v(x)`$ 非 $`\ell`$ 倍数，去掉 $`\pi^a`$ 的单位的平方在 $`K_0`$ 中，而 $`[K:K_0]`$ 为奇数。此处没有包括另乘任意分歧单位后的其他代表元。

**证明的第一步。** 当 $`\ell<p-1`$，$`M=\mathfrak m`$ 已知。余下有 $`\ell>p`$。$`s=\ell/(p-1)`$ 不是整数，记 $`p^{r-1}<s<p^r`$。有 $`H=p^r-r\ell`$，$`D=\lceil s\rceil`$，每个 $`u\in U^1,\ u\ne1`$ 满足 $`v\log u=g(v(u-1))`$。

考察 $`W=\mathfrak m^{D-\ell}/\mathfrak m^D`$。这是剩余域 $`\kappa`$ 上以 $`\pi^t`$（$`D-\ell\le t<D`$）为基的空间，系数用非分歧部提升。令 $`k_0`$ 是 (4) 右侧，若 $`k>k_0`$，则 $`\lambda=p^{-k_0-1}x`$ 属于 $`R`$。写 $`b=v(\lambda)`$，有 $`\ell\nmid b`$ 和 $`H+b\in[D-\ell,D-1]`$。因 $`M`$ 在 $`\operatorname{Gal}(K/K_0)`$ 下不变，所有 $`\zeta\lambda`$（$`\zeta\in\mu_\ell`$）都在 $`R`$。于是 $`\lambda M`$ 在 $`W`$ 中的 $`\mathbb F_p(\mu_\ell)`$ 线性张成仍在 $`(M\cap\mathfrak m^{D-\ell})/\mathfrak m^D`$ 中。

使用 Artin–Hasse 指数的对数
```math
 \Phi(t)=\sum_{n\ge0}t^{p^n}/p^n\in M\qquad (t\in\mathfrak m).
```
这个包含可直接由整系数乘积验证。令 $`\mu_{\rm ar}(n)`$ 为 Möbius 函数，对 $`\prod_{p\nmid n}(1-t^n)^{-\mu_{\rm ar}(n)/n}`$ 作形式对数，$`t^j`$ 的系数恰为 $`j^{-1}\sum_{n\mid j,\ p\nmid n}\mu_{\rm ar}(n)`$。各指数在 $`\mathbb Z_p`$ 中，故乘积为整系数级数，代入 $`t\in\mathfrak m`$ 后对数收敛，即得所需公式。

取 $`a'\in E=\mathbb F_p(\mu_\ell)`$，在 $`W`$ 中展开 $`\lambda\Phi([a']\pi)`$，第 $`n`$ 项为
```math
 C_n(a')^{p^n}\pi^{b+p^n-n\ell},\qquad C_n\in\kappa^\times ,
```
落在上界以外的项略去。唯一最低项为 $`n=r`$。当 $`n\ge r+2`$ 时与最低项之差至少为 $`(p^2-1)p^r-2\ell>\ell`$，已不出现。又 $`d=[E:\mathbb F_p]>r`$，否则 $`\ell`$ 整除 $`(p^d-1)/(p-1)`$，而此数小于 $`(p-1)p^{r-1}<\ell`$。因此 $`n=r`$ 的 Frobenius 幂同其余各项的幂在 $`E`$ 上都不同。由不同域自同构的线性独立性，可取这些向量的 $`E`$ 线性组合单独留下最低一项。故 $`M`$ 在 $`W`$ 中的像含一个非零纯单项式。

**第二步。** 证明这种纯单项式并不存在。$`M`$ 在 $`W`$ 内的非零首项深度必须为 $`pj-\ell`$，其中 $`s/p<j<s`$ 为整数。理由是 $`g`$ 严格递增，$`g(s/p)=s-\ell`$，$`g(s)=s`$，两者之间由 $`n=1`$ 项取到。若纯单项式存在，选取非零 $`a'\in\kappa`$，用 $`\Phi([a']\pi^j)`$ 消去其首项。剩下非零项只可能在
```math
 A=j,\qquad B'=p^2j-2\ell .
```
第一项必在范围内，第二项可能超过上界，$`n\ge3`$ 已超界。若两项不碰撞，$`B'`$ 不可能作首项，因为 $`B'+\ell\not\equiv0\bmod p`$。若 $`A`$ 能作首项，须有整数 $`j_1=(j+\ell)/p`$。消去 $`A`$ 后新产生的尾项仅有 $`j_1`$，因为 $`j_1>(1-1/p)s`$。迭代得到 $`j_{n+1}=(j_n+\ell)/p`$，$`j_0=j`$。这是一列严格增加且小于 $`s`$ 的数，不能无限保持整数。除非 $`B'=j_n`$ 对某一项发生碰撞，便得到矛盾。

设碰撞，置 $`m=\ell-(p-1)j_n`$。由递推得 $`\ell-(p-1)j=p^n m`$，而 $`B'=j_n`$ 化为
```math
 (1+p+\cdots+p^{n+1})m=(p-1)\ell .
```
因 $`0<m<\ell`$ 且 $`\ell`$ 为素数，左侧几何和为 $`\ell h'`$，$`h'm=p-1`$。模 $`p-1`$ 利用 $`m\equiv\ell`$，得 $`n+2\equiv0\bmod(p-1)`$。若 $`n+2`$ 为合数，则几何和分成两个均大于 $`p-1`$ 的几何和的积，有一个必须整除 $`h'`$，不可能。若 $`n+2`$ 为素数，由 $`p`$ 奇只能有 $`p=3,n=0`$，而几何和 $`4<\ell`$。两种情形均无碰撞，证毕。
