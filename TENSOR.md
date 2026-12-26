# 逐槽与单位乘法相容的张量读数

本篇接 [EQUIVARIANCE.md](EQUIVARIANCE.md)。这里研究同一个多线性读数在每一槽都与单位乘法相容的情形。张量阶数可以任意大。下面的推导尚未经过外部审稿或证明助理检验。

## 1　结论

设 $`K/\mathbb Q_p`$ 为有限扩张，$`A`$ 为其整数环，$`\pi`$ 为一致化元，$`e=v_\pi(p)`$，$`k=\mathbb F_q`$，$`q=p^d`$，$`O=W(k)`$。记 $`s\ge1,\ n=s-1`$，
```math
 M=wW_s(A),\quad [x]=\tau(x)=(x,x^p,\ldots,x^{p^n}),\quad
 B=\operatorname{span}_{\mathbb Z_p}\{[x]:x\in A\},\quad
 \bar Q=M/(B+pM),\quad R=A/pA.
```
把 Witt 向量和它的鬼像等同。按 [EQUIVARIANCE.md 第 1–2 节](EQUIVARIANCE.md)，$`\bar Q`$ 是 $`R`$ 模。令 $`r`$ 为使 $`\pi^r\bar Q=0`$ 的最小非负整数。写
```math
 D_i=e\sum_{j=0}^{n-i}p^{-j}\quad(0\le i\le n).
```
则 $`\pi^a\bar Q\ne0`$ 的充要条件是
```math
 1+(a+1)d\le n,\qquad D_{1+(a+1)d}>1+p\sum_{j=1}^a q^j .
```

**定理。** 固定张量阶数 $`h\ge1`$ 和整数 $`b\ge0`$。取全部 $`\mathbb Z_p`$ 多线性读数 $`L:M^h\to K`$，也即 $`M^{\otimes_{\mathbb Z_p}h}\to K`$ 的线性映射。要求
```math
 \begin{aligned}
 &L(B^h)\subseteq A,\\
 &L(y_1,\ldots,[u]y_j,\ldots,y_h)-uL(y_1,\ldots,y_h)\in\pi^b A
     \qquad(1\le j\le h,\ u\in A^\times,\ y_i\in M).
 \end{aligned}\tag{1}
```
第一项等价于在 $`B^{\otimes h}`$ 上整。取 $`v_p(p)=1`$。有
```math
 \boxed{\displaystyle \min_{L,\,y_i\in M}v_p L(y_1,\ldots,y_h)
       =-\frac{\max(0,r-b)}{e}.}\tag{2}
```
特别地，误差只要求整时，精确上界是 $`r`$ 层 $`\pi`$ 分母，与张量阶数无关。$`e\le(p-1)q`$ 时有 $`r\le1`$，此时把误差收紧至 $`\pi A`$ 即可保证整性。

## 2　低分歧的短证

令 $`M^+=\ker w_0=VW_{s-1}(A)`$，其中 $`V`$ 是 Witt 移位。总有 $`M=B+M^+`$。只要一个输入在 $`M^+`$ 中，就有
```math
 pL(y_1,\ldots,y_h)\in\pi^b A .
```
这是在该槽取 $`u=1+p`$，使用 $`([1+p]-(1+p))M^+=pM^+`$，见 [EQUIVARIANCE.md 第 2 节](EQUIVARIANCE.md)。

若 $`e\le p-1`$，令 $`u=1+\pi`$，则 $`v_p(u^p-1)\ge1+1/e\ge1+1/(p-1)`$。因而 $`[u^p]-1\in pW_{s-1}(A)`$。为看清整性，先在域中解 $`([u^p]-1)/p`$。第 $`j`$ 个鬼坐标的赋值至少为 $`j+1/(p-1)`$，因从 $`u^p`$ 起再取一次 $`p`$ 次幂，与 1 的差的赋值至少增加 1。逐槽归纳，每个 Witt 坐标的赋值至少 $`1/(p-1)`$，因为此前第 $`i`$ 槽对第 $`j`$ 个鬼坐标的贡献赋值至少 $`i+p^{j-i}/(p-1)\ge j+1/(p-1)`$。

由 $`[u]V(x)=V([u^p]x)`$，得 $`([u]-1)M^+\subseteq pM^+`$。在同一槽再用 (1)，得 $`\pi L(y_1,\ldots,y_h)\in\pi^b A`$。多线性展开后只余全在 $`B`$ 中的项，它们已整。若 $`r=0`$，则 $`B=M`$，因为 $`M/B`$ 是有限 $`p`$ 群。否则 $`r=1`$，这就证明了 (2) 的上界。等号的构造见第 3 节。

## 3　把张量问题化为一个分裂问题

写 $`W=M/pM`$，$`I=\ker(W\xrightarrow{w_0}R)`$，$`\bar B`$ 为 $`B`$ 在 $`W`$ 的像。令
```math
 C=\operatorname{span}_{\mathbb F_p}\{[u]:u\in A^\times\}\subseteq\bar B,\qquad
 J=C\cap I,\qquad N=W/C,\qquad D=\bar B/C .
```
这里 $`N,D`$ 是加性商。$`C`$ 是子环且满射到 $`R`$，因为局部环中任一非单位都是两个单位之差。$`I`$ 是 $`M^+`$ 的像，且 $`I^2=0`$，因为 $`V(x)V(y)=pV(xy)`$。由 $`W=C+I`$ 可知 $`J`$ 是 $`W`$ 的理想。于是 $`C/J=R`$ 给出截面，作为 $`R`$ 模有
```math
 W/J=R\oplus N,\qquad \bar B/J=R\oplus D,\qquad N/D=\bar Q .
```
这里 $`N`$ 与 $`I/J`$ 等同。$`R`$ 在 $`N`$ 上的作用可用 $`C`$ 中任意提升来算。

**分裂命题。** 定义 $`\beta`$ 为使下列条件失效的第一个非负整数 $`a`$，
```math
 (a+1)d\le n,\qquad D_{(a+1)d}>1+\sum_{j=1}^a q^j .\tag{3}
```
则有
```math
 D\simeq R/(\pi^\beta),\qquad N\simeq D\oplus\bar Q,\tag{4}
```
第二式可使原来的 $`D`$ 恰为第一个直和项。$`0\le r\le\beta\le e`$ 由两个阈值和 $`D_i<ep/(p-1)\le 1+\sum_{j=1}^e q^j`$ 得到。第 4–7 节证明 (4)。

先用它证明定理。设 $`\mathbf1=[1]`$，取
```math
 G(y_1,\ldots,y_h)=
 \pi^{-b}\left(L(y_1,\ldots,y_h)-L(\mathbf1,\ldots,\mathbf1)\prod_j w_0(y_j)\right).
```
其交换误差整，且 $`G(\mathbf1,\ldots,\mathbf1)=0`$。当每槽都是单位的 Teichmüller 代表时，逐槽用该误差条件即得 $`G`$ 整。若有一槽在 $`M^+`$ 中，仍由 $`1+p`$ 得 $`pG`$ 整。单位代表的张成与 $`M^+`$ 之和为 $`M`$，故总有 $`pG`$ 整。

模掉整值，$`G`$ 的值域在 $`p^{-1}A/A\simeq R`$ 中。它在每槽上均杀 $`J`$，因为 $`C`$ 对该槽的作用在值域上等于通过 $`w_0`$ 的标量作用。于是得到 $`W/J`$ 上的 $`R`$ 多线性映射。将每槽分解成 $`R\oplus D\oplus\bar Q`$。只要有一个 $`\bar Q`$ 项，值即被 $`\pi^r`$ 杀掉。只有 $`R,D`$ 项时，输入可全取在 $`B`$ 中，故值被 $`\pi^b`$ 杀掉。乘回 $`\pi^b`$ 即得 (2) 的上界。

若 $`r>b`$，取 [EQUIVARIANCE.md 第 2 节](EQUIVARIANCE.md) 中达到 $`r`$ 层分母的单槽读数 $`L_1`$，减去 $`L_1(\mathbf1)w_0`$ 可令 $`L_1(\mathbf1)=0`$。取
```math
 L(y_1,\ldots,y_h)=\prod_j w_0(y_j)+
       \pi^b L_1(y_1)\prod_{j=2}^h w_0(y_j).
```
固定后 $`h-1`$ 槽为 $`\mathbf1`$ 即达到界。$`r\le b`$ 时只取第一项。这些构造同时满足 $`L(\mathbf1,\ldots,\mathbf1)=1`$。

## 4　单位产生的关系

令 $`\xi=[1+\pi]-1\in C`$，$`\delta=[\pi]-\xi\in I`$，也用 $`\delta`$ 表示它在 $`N`$ 中的类。$`\delta^2=0`$ 在 $`W`$ 中成立。每个非零 $`x\in A`$ 可写成 $`u\pi^j`$，展开 $`[u](\xi+\delta)^j`$ 可知 $`D=R\delta`$。

取 $`A=O[T]/(E)`$，$`E=T^e-pU`$，$`U(0)`$ 为单位，$`t=T\bmod p`$。在 $`O[T]`$ 上沿用 [EQUIVARIANCE.md 第 3 节](EQUIVARIANCE.md) 的模 $`p`$ 加性坐标 $`b_0,y_1,\ldots,y_n`$。具体地，$`\phi`$ 在 $`O`$ 上为 Frobenius、$`\phi T=T^p`$，若 $`b_i`$ 为鬼坐标，则取
```math
 z_i=(\phi b_{i-1}-b_i)/p^i,\qquad y_i=z_i\bmod p .
```
仅当 $`p=2,\ i\ge2`$ 时改为 $`y_i=z_i-y_{i-1}^2\bmod p`$。这些坐标可独立任取。只含 $`b_0=F`$ 的向量为截面 $`\iota(F)=(\phi^i F)_i`$。常数截面 $`\iota(O)`$ 在约化后属于 $`C`$，因为它由 Teichmüller 单位张成。置 $`f=F\bmod p`$。因 $`\iota(T)=[T]`$，代入 $`T=\pi`$ 后 $`\iota(F)`$ 在 $`N`$ 中的类为
```math
 f'(\pi)\delta ,\tag{5}
```
其中 $`f'`$ 是形式导数。对只含 $`y_i`$ 的向量，$`\xi`$ 的作用与 $`[\pi]`$ 相同，因为 $`I^2=0`$，即在该行乘 $`t^{p^i}`$。系数 $`a\in k`$ 作用为乘 $`\sigma^i(a)`$，$`\sigma`$ 是 $`k`$ 上的 Frobenius。

**核与截断。** 多项式 Witt 环满射至 $`W_s(A)`$，核由 $`V^i[EF]`$ 加性生成，$`0\le i\le n`$，因为可从低槽逐次消去。模 $`p`$ 后核仍由这些像生成，因为目标中任意 $`p`$ 倍都能提升成 $`p`$ 倍。令 $`u=\bar U`$，它是形式级数单位。$`V^i[EF]`$ 在第 $`i`$ 行给出 $`-t^e f`$，仅 $`i=0`$ 时在 $`b_0`$ 给出 $`+t^e f`$。第 $`i+1`$ 行为 $`-u^p f^p`$ 模 $`t^{ep}`$，第 $`i+j`$ 行在 $`j\ge2`$ 时阶至少 $`p^j e-pe`$。这些式子可直接从
```math
 y_j([F])=f^{p^j-p}\cdot\frac{\phi F-F^p}{p}\bmod p \qquad(j\ge1)
```
得到。把 $`F`$ 换成 $`EF`$ 时，上式的差商模 $`p`$ 为 $`t^{ep}(\phi F-F^p)/p-u^p f^p`$。移位后从第 $`i+1`$ 行起的 $`z`$ 坐标就是未移位的正下标 $`z`$ 坐标。若 $`i\ge1`$ 且 $`p=2`$，换元额外产生的第 $`i+j`$ 行项为 $`(t^e f)^{2^j}`$，也在这里的误差阶内。

因此对 $`i\ge1`$，$`y_i`$ 中次数 $`\ge D_i`$ 的单项式全为零类。确实从 $`i=n`$ 逆推，取 $`F`$ 的约化为 $`\lambda t^{c-e}`$，$`c\ge D_i`$。若 $`i<n`$，第 $`i+1`$ 行阶至少 $`\min(ep,p(c-e))\ge D_{i+1}`$，更高行早已超过截断，因为 $`D_l<ep/(p-1)\le ep`$。这也说明核关系在截断后只保留相邻的两行。若 $`i=n`$，无须保留第二行。

对 $`\rho\in\mathbb Z/d\mathbb Z`$、$`c\ge0`$，记 $`P_{\rho,c}`$ 为在所有 $`1\le i\le n,\ i\equiv\rho\bmod d`$ 的行同时放 $`y_i=t^c`$、其余为零的向量在 $`N`$ 中的类。我们将用
```math
 P_{\rho,c}=
 \begin{cases}
 0,&p\mid c,\\[2mm]
 c\displaystyle\sum_{\substack{m\ge0\\m\equiv-\rho\bmod d}}
              \pi^{p^m c-1}\delta,&p\nmid c .
 \end{cases}\tag{6}
```

为证此式，取 $`f(0)\ne0`$，写 $`\Delta=f^{-p}(\phi F-F^p)/p\bmod p=\sum_c\Delta_c t^c`$，即先整除、约化，再乘 $`f^{-p}`$。$`[F]`$ 的第 $`i`$ 行为 $`f^{p^i}\Delta`$。由单位代表在 $`N`$ 中为零及 (5)，
```math
 0=f'(\pi)\delta+f(\pi)\sum_{\rho,c}\sigma^{-\rho}(\Delta_c)P_{\rho,c}.\tag{7}
```
将 $`F`$ 换成 $`F+pG`$ 可使 $`\Delta`$ 增加任意 $`p`$ 次幂，精度只需达到上述有限截断。利用映射 $`\lambda\mapsto\sigma^{-\rho}(\lambda)`$ 在 $`k`$ 上线性无关，即得第一种情形。

令 $`\ell_j=[t^j](tf'/f)`$。对 $`p\nmid c`$，有 $`-c\Delta_c=\ell_c`$，这是对 $`\Delta`$ 求导得到的。另有 $`\ell_{p^m c}=\ell_c^{p^m}`$，且 $`\ell_c`$ 对 $`p\nmid c`$ 可独立给定。确实，把 $`f`$ 写为 $`f(0)\prod_{j\ge1}(1-a_jt^j)`$，则 $`\ell_c=-\sum_{j\mid c}j a_j^{c/j}`$，按次数递推即可。只需有限精度，故可取多项式提升。将 (7) 除以 $`f(\pi)`$，代入这些式子，再用一次 Frobenius 幂的线性无关性，即得 (6)。以上各步可逆，故一个对各正行有上述扭转标量作用、在截面上满足 (5) 的加性读数，若满足 (6)，就杀全部单位代表。

## 5　证明 $`\pi^\beta D=0`$

取 $`\rho=0`$、$`c=1`$，置
```math
 P(Y,z)=\prod_{j=1}^{\beta}(Y-z^{q^j/p}).
```
把 $`P`$ 的单项式 $`z^lY^k`$ 代为 $`\pi^k P_{0,1+pl}`$，所得线性组合为零。在前 $`\beta`$ 个下标 $`i=jd`$ 上，代入的是 $`tP(t^{p^i},t^p)`$，恰好为零。在更晚下标上次数至少为 $`1+\sum_{j=1}^\beta q^j`$，已超出 (3) 给的截断。由 (6)，
```math
 0=\sum_{\substack{m\ge0\\ d\mid m}}
       \pi^{p^m-1}P(\pi,\pi^{p^{m+1}})\delta .
```
把系数先在 $`k[[X]]`$ 中以 $`X`$ 代 $`\pi`$ 来算。$`m=0`$ 项的阶恰为 $`\beta`$，其他项都更高。故 $`\pi^\beta\delta=0`$。$`\beta=0`$ 时已有 $`D=0`$，后文设 $`\beta>0`$。

## 6　构造分裂映射的非 $`p`$ 倍次部分

记 $`S=k[X]/(X^\beta)`$，让 $`\pi`$ 作用为 $`X`$。我们构造 $`R`$ 线性映射 $`g:N\to S`$，使 $`g(\delta)=1`$。先在多项式的加性坐标上定义 $`g_0(f)=f'(X)`$。正下标各行 $`g_i`$ 要求
```math
 g_i(\lambda y)=\sigma^{-i}(\lambda)g_i(y),\qquad
 g_i(t^{p^i}y)=Xg_i(y),\qquad g_i(t^c)=0\quad(c\ge D_i).\tag{8}
```

固定 $`\rho`$ 及 $`1\le\alpha<p`$，先处理次数 $`c=\alpha+pl`$。该组前 $`\beta`$ 行写为 $`i_j=i_0+jd`$，$`1\le i_0\le d`$，$`0\le j<\beta`$。由 (3)，$`\beta d\le n`$，故这些行全在。记
```math
 b_j=p^{i_j-1},\qquad Y_j=z^{b_j},\qquad
 H_j=\left\lceil(D_{i_j}-\alpha)/p\right\rceil,\qquad
 J_j=\min(H_j,\beta b_j).
```
$`H_j\ge0`$。把第 $`i_j`$ 行的 $`\lambda t^{\alpha+pl}`$ 写成 $`\sigma^{-i_j}(\lambda)z^l`$。取 $`S`$ 模
```math
 U_\rho^\alpha=\bigoplus_{j<\beta}k[[z]]/(z^{J_j}),\qquad
 X\text{ 在第 }j\text{ 行乘 }Y_j.
```
在形如 $`(F(Y_j,z))_j`$ 的子模上，$`F\in k[[z]][Y]`$，规定
```math
 (F(Y_j,z))_j\ \longmapsto\
 \alpha\sum_{\substack{m\ge0\\m\equiv-\rho\bmod d}}
        X^{p^m\alpha-1} F(X,X^{p^{m+1}})\pmod{X^\beta}.\tag{9}
```
它给出了 (6) 中 $`\delta`$ 换成 1 后要求的值。

**良定义性。** 若每个 $`F(Y_j,z)`$ 的 $`z`$ 阶至少 $`J_j`$，以首一多项式 $`\prod_j(Y-Y_j)`$ 除 $`F`$。在 (9) 中，该乘积的阶为 $`\beta`$。余式用前 $`\beta`$ 节点作 Lagrange 插值。第 $`j`$ 个基函数的分母 $`z`$ 阶为
```math
 L_j=\sum_{l\ne j}\min(b_l,b_j)
 \ \le\ \min\left((\beta-1)b_j,\sum_{l=0}^{\beta-2}b_l\right).
```
由 $`D_{i_j}\ge D_{\beta d}>1+\sum_{l=1}^{\beta-1}q^l\ge1+pL_j`$，得 $`\alpha+pJ_j>1+pL_j`$，这里也用了 $`\beta b_j\ge L_j+1`$。在 (9) 中，基函数分子阶为 $`\beta-1`$，所以含第 $`j`$ 个值的项的总阶至少
```math
 \beta-1+p^m(\alpha+pJ_j-pL_j)-1\ \ge\ \beta.
```
这说明 (9) 良定义。它显然为 $`S`$ 线性，因为乘 $`Y`$ 对应乘 $`X`$。

这个映射可延拓到 $`U_\rho^\alpha`$ 的全体。事实上对任一有限 $`S`$ 模，可向已定义的子模逐个加入生成元 $`v`$。若 $`v`$ 在商中的零化理想是 $`(X^a)`$，则已规定的 $`X^av`$ 的像被 $`X^{\beta-a}`$ 杀掉，因而属于 $`X^aS`$。任取它除以 $`X^a`$ 的一个原像作为 $`v`$ 的值即可。把延拓的映射限制到各行，组内前 $`\beta`$ 行以后的读数取零。这给出满足 (8) 的全部非 $`p`$ 倍次读数。

## 7　补上 $`p`$ 倍次并验算

用第 4 节的 $`u`$，对 $`w\in k[[t]]`$ 依次定义
```math
 g_1(w^p)=g_0(t^e w/u),\qquad
 g_i(w^p)=-g_{i-1}(t^e w/u)\quad(i\ge2).\tag{10}
```
每个 $`p`$ 倍次级数都有唯一的 $`p`$ 次根。由 $`D_i=p(D_{i-1}-e)`$ 可知 (8) 的截断成立，第 1 行还用到 $`D_0>e\ge\beta`$。标量扭转和乘 $`t^{p^i}`$ 的规则也由递推成立，第 1 行用 $`(tF)'=F+tF'`$ 以及 $`X^e=0`$。按第 4 节的相邻行关系，(10) 恰好使 $`g_0+\sum_i g_i`$ 杀掉全部 $`V^i[EF]`$。末行 $`D_n=e`$，无需再转移。故得到了 $`W`$ 上的加性映射。

还需检查 (6) 的第一行。由 (10)，
```math
 \sum_{\substack{1\le i\le n\\i\equiv\rho}}g_i(w^p)
 =\mathbf1_{\rho\equiv1}\,g_0(t^e w/u)-
   \sum_{\substack{1\le j\le n\\j\equiv\rho-1}}g_j(t^e w/u).
```
右边补入 $`j=n`$ 没有影响。取 $`w=t^l`$，按 $`pl`$ 从大到小归纳。若 $`pl\ge ep/(p-1)`$ 则左边已为零。否则 $`e+l>pl`$，故右边的 $`p`$ 倍次部分已由归纳假设归零。对其余次数 $`c\ge e`$，(9) 中一切 $`m\ge1`$ 的项都因 $`p^m c-1\ge e\ge\beta`$ 消失。剩下的 $`m=0`$ 项仅在 $`\rho\equiv1`$ 时出现，正是 $`g_0(t^e w/u)`$。两项相消，证得 (6)。

由 (7)，总读数杀 $`C`$。它在 $`I`$ 上按 (8) 与 $`R`$ 作用相容，因为 $`I`$ 由多项式正下标行满射得到。于是它给出 $`R`$ 线性 $`g:N\to S`$。由 $`g_0(t)=1`$ 和 $`\xi\in C`$，有 $`g(\delta)=1`$。结合第 5 节，$`S\to N,\ 1\mapsto\delta`$ 是 $`g`$ 的截面且像为 $`D`$。这就证明了 (4)，从而完成 (2) 的证明。

## 8　归一化与适用范围

若以非零分式理想 $`\mathfrak a=\operatorname{Hull}(L(B^h))`$ 为比较起点，并要求每一槽的交换误差在 $`\pi^b\mathfrak a`$ 内，则除以 $`\mathfrak a`$ 的任一生成元，(2) 立即给出相对对数体积增量的精确上界 $`\max(0,r-b)\log(p)/e`$。第 3 节等号构造已使 $`\mathfrak a=A`$。若只控制绝对误差，不能省去这个归一化条件。例如取整值 Smith 投影 $`T`$，使 $`T(M)=O,\ T(B)=p^aO`$，再取 $`L=\prod_j T(y_j)`$。它的交换误差整，两个像的全纯包之比仍有 $`ha`$ 层 $`p`$ 分母。相关投影见 [LINEAR.md 第 2 节](LINEAR.md)。

若 $`P(y)=L(y,\ldots,y)`$ 且 $`L`$ 对称、$`h<p`$，则由 $`P(B)\subseteq A`$ 可推出 $`L(B^h)\subseteq A`$，只需用极化公式并除以单位 $`h!`$。此时仍需另证多线性形式满足逐槽误差条件。只给对角上的单位作用，或把多个单槽读数的值独立相乘，都没有自动给出 (1)。

在 [EQUIVARIANCE.md 第 7 节](EQUIVARIANCE.md) 的坏位模型中，若使用一个按 (1) 逐槽相容的混合读数作为单一乘子，则 $`b=0`$ 时只损失至多 $`1/e`$ 的赋值，$`b\ge1`$ 时没有损失。这一结论不判定原 IUT 允许哪些读数，也不取代该节对每槽独立乘入读数时的估计。

## 9　只要求对角相容时的最优界与反例

这一节独立检验逐槽条件能否减弱。设 $`P:M\to K`$ 是 $`\mathbb Q_p`$ 上的 $`h`$ 次齐次多项式在格 $`M`$ 上的限制，仅要求
```math
 P(B)\subseteq A,\qquad
 P([u]y)-u^h P(y)\in A\quad(u\in A^\times,\ y\in M).\tag{11}
```
若 $`h<p`$，则总有 $`p^hP(M)\subseteq A`$。这个统一界即使在未分歧域上也能取到。以下证明完全在混合特征的鬼坐标格上进行。

### 9.1　对角作用的上界

设 $`h<p`$。可逆的 $`h!`$ 允许极化为对称多线性形式 $`L`$。于是 $`L(B^h)\subseteq A`$，且同时给每一槽乘 $`[u]`$ 后的值与 $`u^h L`$ 相差整值。取 $`u=1+p`$，写 $`U`$ 为乘 $`[u]`$ 的算子，$`T=U^{\otimes h}-u^h`$，从而 $`L(T M^{\otimes h})\subseteq A`$。

在 $`M^{\otimes h}`$ 中，令 $`\mathcal F_j`$ 由至少 $`j`$ 槽在 $`M^+`$ 中的纯张量张成。$`\mathcal F_{h+1}=0`$。因 $`M\to A`$ 在 $`\mathbb Z_p`$ 模上可分裂，$`\mathcal F_j/\mathcal F_{j+1}`$ 是选取 $`j`$ 个 $`M^+`$ 因子，其余取 $`A`$ 的各张量积之直和。$`U`$ 在 $`A`$ 上为乘 $`u`$，在 $`M^+`$ 上则经 $`V`$ 识别为乘 $`[u^p]=1+p\eta`$，且 $`\eta\bmod p`$ 平方为零。确实 $`[u]-1`$ 在模 $`p`$ 的第零槽为零，故其平方为零，取 $`p`$ 次幂可知 $`[u]^p\equiv1\bmod p`$。再看 $`w_0(\eta)=(u^p-1)/p\in pA`$ 即可。当 $`M^+=0`$ 时结论直接成立。

对 $`1\le j\le h`$，$`T`$ 在上述第 $`j`$ 个商上是 $`p`$ 乘一个可逆算子。除以 $`p`$ 后模 $`p`$ 所得为 $`-j`$ 加上 $`j`$ 个互相交换的平方零算子之和，故可逆。于是
```math
 p\mathcal F_j\subseteq T\mathcal F_j+\mathcal F_{j+1}.
```
逐层得到 $`p^h L(\mathcal F_1)\subseteq A`$。又 $`M^{\otimes h}=B^{\otimes h}+\mathcal F_1`$，所以 $`p^hP(M)\subseteq A`$。

### 9.2　达到 $`h`$ 层分母的显式多项式

取任意 $`p\ge5`$、$`d\ge1`$、$`h\ge2`$，这里的例子本身不要求 $`h<p`$。令 $`A=O=W(\mathbb F_{p^d})`$，$`K=\operatorname{Frac}(O)`$，$`\pi=p`$，$`s=h+d+1`$，$`\sigma`$ 是 $`O`$ 上的 Frobenius 自同构。此时第 1 节的 $`r=1`$。

对 $`y\in M`$，记 $`w_j(y)`$ 为第 $`j`$ 个鬼坐标。若原 Witt 坐标是 $`x_i`$，则 $`w_j=\sum_{i=0}^j p^i x_i^{p^{j-i}}`$。本节专用下列解扭坐标，差分的符号也一并固定，
```math
 C_j(y)=\sigma^{-j}(w_j(y)),\qquad
 z_j(y)=\frac{C_{j-1}(y)-C_j(y)}{p^j}\quad(1\le j\le h+d).
```
这些都是 $`\mathbb Z_p`$ 线性整值函数。整性来自 $`\sigma(w_{j-1})\equiv w_j\bmod p^j`$，逐项用 $`\sigma(x_i)\equiv x_i^p\bmod p`$ 及连续取 $`p`$ 次幂即可。令
```math
 \begin{aligned}
 F(y)&=z_h(y)-z_{h+d}(y),\qquad a=C_0(y),\qquad c=C_{h-1}(y),\\
 H(y)&=\sum_{j=0}^{h-1}a^{h-1-j}(a-c)^j,\qquad
 P(y)=p^{-h}F(y)H(y).
 \end{aligned}\tag{12}
```
特别地，$`d=1,h=2`$ 时这是 $`(z_2-z_3)(2w_0-w_1)/p^2`$。下面直接验证 (11)。

**第一项。** 对单位 $`u`$，写 $`\chi=C_{h-1}([u])`$，$`\psi=C_h([u])`$。有 $`\chi-\psi=p^h z_h([u])`$，且 $`\chi^{q-1}\equiv1\bmod p^h`$，因为 $`u^{q-1}\in1+pO`$。由 $`\sigma^d=1`$，
```math
 z_{h+d}([u])=\frac{\chi^q-\psi^q}{q p^h}
 \equiv \chi^{q-1}z_h([u])\equiv z_h([u])\pmod{p^h}.
```
在 $`\psi=\chi-p^h z_h([u])`$ 的展开中，$`j\ge2`$ 的项除后赋值至少为 $`h(j-1)-v_p(j)\ge h`$。对 $`x\in pO`$，$`z_j([x])`$ 的赋值至少为 $`p^{j-1}-j`$，在 $`j=h,h+d`$ 时都至少为 $`h`$。从而 $`F(B)\subseteq p^hO`$。

**第二项。** 对任意 $`y`$ 有
```math
 z_j([u]y)=C_j([u])z_j(y)+z_j([u])C_{j-1}(y).
```
下标从 $`h-1`$ 起，任意两个 $`C_j(y)`$ 都模 $`p^h`$ 相同，$`[u]`$ 也一样。因而 $`F([u]y)\equiv\chi F(y)\bmod p^h`$。同时 $`a,c`$ 在该作用下分别变为 $`ua,\chi c`$。利用 $`cH=a^h-(a-c)^h`$ 得
```math
 \chi H([u]y)-u^hH(y)
 =-\sum_{j=1}^{h}\binom hj \big(u(a-c)\big)^{h-j}
      (u-\chi)^j c^{j-1}\in p^h O .
```
这里 $`a-c`$ 和 $`u-\chi`$ 都在 $`pO`$ 内。等式是多项式恒等式，也适用于 $`c=0`$。两式相乘证明 (11)。

**精确取值和归一化。** 在 $`y=\mathbf1+V^h[1]`$ 上，$`C_j=1`$ 对 $`j<h`$，此后均为 $`1+p^h`$。所以 $`F=-1,\ H=1,\ P(y)=-p^{-h}`$。另一方面，取 $`Z=[1+p]-\mathbf1`$，则 $`v_p(C_j(Z))=j+1`$，由二项式逐次展开可知。因此 $`v_p(z_j(Z^2))=j`$。在 $`y_0=\mathbf1+Z^2\in B`$ 上，$`F`$ 的赋值恰为 $`h`$，$`H`$ 为单位，故 $`\operatorname{Hull}(P(B))=O`$。

还可直接看到逐槽条件在哪一步失效。设 $`2\le h<p`$，取 (12) 的对称极化 $`L`$，令 $`v=V^h[1]`$。在 $`(v,\mathbf1,\ldots,\mathbf1)`$ 上，只有 $`F`$ 取第一槽的项有贡献，因为 $`F(\mathbf1)=0`$。给第一槽单独乘 $`[u]`$，交换误差为
```math
 \frac{F([u]v)-uF(v)}{h p^h}
 \equiv\frac{u-\chi}{h p^h}\pmod O .
```
取 $`u=1+p`$，$`\chi\equiv1\bmod p^h`$，误差赋值恰为 $`1-h`$。于是逐槽条件确实强于极化后所有槽一起作用的条件。

若希望在对角上按一次权 $`u`$ 变换，可令 $`m=1+(q-1)p^{h-1}`$，取 $`w_0^{m-h}P`$。因为 $`u^{m-1}\equiv1\bmod p^h`$，该多项式在单位作用下模整按 $`u`$ 变换。上述两个取值点的 $`w_0`$ 均为单位，故同样达到 $`h`$ 层分母并保持归一化。此处多项式次数已经改为 $`m`$。

**小素数。** 若允许向后多取两行，任意素数和任意 $`h\ge1`$ 也能达到 $`h`$ 层。取 $`l=h+2,\ s=l+d+1`$，将 (12) 的 $`F,c`$ 换成 $`z_l-z_{l+d},C_{l-1}`$，保留 $`H`$ 的次数 $`h-1`$，改取 $`P=w_0^h+p^{-h}FH`$。上面两处用到的估计分别成为 $`l(j-1)-v_p(j)\ge h`$ 对 $`j\ge2`$ 成立，以及 $`p^{l-1}-l\ge h`$。因此同样满足 (11)。此时 $`P(\mathbf1)=1`$ 且 $`P(\mathbf1+V^l[1])=1-p^{-h}`$。这也补全了第 9.1 节在所有 $`h<p`$ 情形的尖锐性。

### 9.3　独立的小规模核对

本轮还从原 Witt 坐标按鬼公式直接计算了 (12)，未使用第 3–7 节的模分解。测试 $`p=5,7,11`$，$`d=1,2`$，$`2\le h\le6`$，共 30 组参数。$`d=2`$ 时取最小正二次非剩余 $`a_0`$，在 $`\mathbb Z_p[T]/(T^2-a_0)`$ 中以 $`T\mapsto-T`$ 实现 $`\sigma`$。所有鬼坐标算至模 $`p^{s+h+1}`$，差分除以 $`p^j`$ 后仍够检验模 $`p^{h+1}`$。每组取 12 组输入，检查 $`FH`$ 在四个 Teichmüller 代表之和上模 $`p^h`$ 为零，以及 $`FH([u]y)\equiv u^h FH(y)\bmod p^h`$。360 组输入和每种参数的两个取值点均通过。

另按小素数段的改式检查 $`(p,d)=(2,1),(3,1),(3,2),(5,1),(5,2)`$，$`1\le h\le6`$，同样是 360 组输入及相应取值点，均通过。两轮测试各以 Python 的 $`\mathtt{Random}(457)`$ 产生原 Witt 坐标和单位，只在内存中核对，未另存测试脚本。

## 10　低分歧时对角相容的加强

若 $`e\le p-1`$，在 (11) 及 $`1\le h<p`$ 下，总有
```math
 v_p P(y)\ge-\min\left\{h,\frac{h(h+1)}{2e}\right\} .\tag{13}
```
此前的 $`h`$ 是按 $`p`$ 计数。现在还可以用 $`h(h+1)/2`$ 个**一致化元**计数。以下不声称在每个 $`e`$ 上都取到 (13)。

沿用第 9.1 节的极化 $`L`$ 和过滤 $`\mathcal F_j`$。从 $`\mathcal F_{h+1}=0`$ 起，假定 $`\pi^r L(\mathcal F_{j+1})\subset A`$，令 $`L'=\pi^r L`$。则 $`L'`$ 模 $`A`$ 在 $`\mathcal F_j/\mathcal F_{j+1}`$ 上良定义。取 $`u=1+p`$，由第 9.1 节的 $`T`$ 在该层等于 $`p`$ 乘可逆算子，知 $`pL'(\mathcal F_j)\subseteq A`$。故当前读数可以在该层模 $`p`$ 上计算，值域为 $`p^{-1}A/A`$。

再取 $`u=1+t\pi`$，其中 $`t=0,\ldots,h`$。在 $`M^+`$ 因子上，$`[u]`$ 的作用模 $`p`$ 等于恒等，理由与第 2 节相同，因 $`v_p((1+t\pi)^p-1)\ge1+1/e`$。在每个剩下的 $`A`$ 因子上，该作用为 $`\mathrm{id}+t\,m_\pi`$，其中 $`m_\pi`$ 是乘 $`\pi`$ 的算子。于是对任一 $`y\in\mathcal F_j`$，
```math
 L'([1+t\pi]^{\otimes h}y)\equiv(1+t\pi)^h L'(y)\pmod A .
```
左端是关于 $`t`$ 的至多 $`h-j`$ 次向量值多项式。右端次数至多 $`h`$。在 $`\mathbb F_p`$ 上这 $`h+1`$ 个点互异，因此可用 Vandermonde 逆矩阵提取 $`t^{h-j+1}`$ 的系数。左端为零，右端系数为 $`\binom h{h-j+1}\pi^{h-j+1}L'(y)`$。二项式系数是单位，故 $`\pi^{r+h-j+1}L(\mathcal F_j)\subset A`$。该论证只用 $`\mathbb Z_p`$ 多线性，不要求输入为 $`A`$ 线性。

下行到 $`j=1`$，累加的幂数为 $`1+\cdots+h`$。加上全在 $`B`$ 的项即得新界。与第 9.1 节合并证明 (13)。第 9.2 节的未分歧例子与之相容。如何将它用于数值检验见 [DIRECT.zh-CN.md 第 6 节](DIRECT.zh-CN.md)。


## 11　二次情形的等号

设 $`3\le e\le p-1`$，$`r=1`$。此时 $`p\ge5`$、$`n\ge d+1`$。式 (13) 对 $`h=2`$ 给出 $`\pi^3`$ 的分母界，且可以取到。这里给出构造以说明为什么对角相容确实弱于逐槽相容。

取非零 $`k`$ 线性函数 $`\bar Q\to k`$，因 $`r=1`$ 这种函数存在。将 $`k`$ 视为 $`A/pA`$ 中的常数子域。把合成的 $`M\to A/pA`$ 按 $`\mathbb Z_p`$ 基提升为 $`\mathbb Z_p`$ 线性 $`F:M\to A`$。有 $`F(B)\subseteq pA`$，且对单位 $`u`$ 的剩余类 $`a\in k^\times`$，有 $`F([u]y)\equiv aF(y)\bmod p`$。此处 $`[u]`$ 的作用用第 1 节的模结构。选 $`v\in M^+`$ 使 $`F(v)`$ 为单位，可由 $`M=B+M^+`$ 得到。

按第 4 节的多项式环坐标，定义一个到 $`A/\pi^3A=k[\pi]/(\pi^3)`$ 的加性映射
```math
 H(y)=f(2\pi)+2\pi^2[t^2]y_d,\qquad f=b_0\bmod p .
```
它杀第 4 节的所有核生成元。对于 $`b_0`$ 部分利用 $`e\ge3`$。对于第 $`d`$ 行，首行的 $`t^e`$ 倍次数太高，下一行的 $`p`$ 次幂没有二次项，以后各行又都超出截断。因此可下降到 $`M`$，再按基线性提升至 $`A`$。

若 $`u=a+b\pi+c\pi^2\bmod\pi^3`$，由第 4 节的差商公式，
```math
 [t^2]y_d([u])=-c+b^2/(2a),\qquad
 H([u])=u^2/a\bmod\pi^3 .
```
具体而言，$`(\phi U-U^p)/p`$ 的二次系数为 $`-a^{p-1}c+a^{p-2}b^2/2`$，还要乘 $`a^{p^d-p}`$。在模 $`p`$ 的乘法下，第 $`d`$ 行为两行交叉乘对方第零行的 $`p^d`$ 次幂之和。故
```math
 H([u]y)=(u^2/a)\,H(y)\bmod\pi^3 .
```
这里也可逐项核对。令 $`f`$ 模 $`t^3`$ 为 $`f_0+f_1t+f_2t^2`$，$`H(y)`$ 的系数就是 $`(f_0,2f_1,4f_2+2[t^2]y_d)`$。乘法后 $`[t^2]y_d`$ 变为 $`a[t^2]y_d+f_0(-c+b^2/(2a))`$。

于是 $`P(y)=w_0(y)^2+\pi^{-3} F(y)H(y)`$ 满足 (11)，在 $`\mathbf1`$ 上取单位，在 $`\mathbf1+v`$ 上的赋值恰为 $`-3/e`$。这里用到 $`pA\subseteq\pi^3 A`$。作为辅助检验，在 $`p=5,7,11`$、$`d=1`$ 时，枚举所有 $`(a,b,c)`$、$`a\ne0`$ 并对 $`(f_0,f_1,f_2,[t^2]y_d)`$ 的四个基向量核对最后的乘法公式，400、1176、4840 项均通过。
