# 幂图缺额在局部单位作用下能被检出多少

本篇接 [POWERS.zh-CN.md](POWERS.zh-CN.md)、[POLYNOMIAL.md](POLYNOMIAL.md) 与 [RAMIFIED.md](RAMIFIED.md)。这里计算新的量，即要求读数与全部局部单位乘法相容时，幂图缺失会使它最多增加多少分母。结论适用于所有分歧指数和所有长度。数学推导为本次研究工作，未经外部审稿或证明助理校验。

## 1　精确公式

令 $`K/\mathbb Q_p`$ 有限，$`A`$ 为整数环，$`\pi`$ 为一致化元，$`e=v_\pi(p)`$，剩余域 $`k=\mathbb F_q`$、$`q=p^d`$，$`O=W(k)`$。$`s\ge1`$，$`n=s-1`$，取
```math
 M=wW_s(A),\quad \tau(x)=(x,x^p,\ldots,x^{p^n}),\quad
 B=\operatorname{span}_{\mathbb Z_p}\{\tau(x):x\in A\},\quad Q=M/B.
```
$`M,B`$ 均为满格，见 POLYNOMIAL.md 第 2 节的整差分论证。$`B`$ 是环。这里的 $`Q`$ 为加性商，与主算例的 q 次数无关。记 $`\bar Q=Q/pQ`$。$`B`$ 通过第零坐标约化使 $`\bar Q`$ 成为 $`A/pA`$ 模，见下节。定义 $`r`$ 为使 $`\pi^r\bar Q=0`$ 的最小非负整数。

**定理。** 对 $`a\ge0`$，令
```math
 m=s-(a+1)d-2,\qquad T_a=1+p\sum_{j=1}^{a}q^j .
```
则
```math
 \boxed{\pi^a\bar Q\ne0\quad\Longleftrightarrow\quad
 m\ge0\quad\text{且}\quad e\sum_{h=0}^{m}p^{-h}>T_a.}\tag{1}
```
右端为严格不等式。故 $`r`$ 是使右端失效的首个 $`a`$。取 $`a=0`$，同时得到分歧、未分歧时的幂图生成阈值 $`s\le d+1`$、$`s\le d+2`$。因 $`Q`$ 是有限 $`p`$ 群，$`\bar Q=0`$ 等价于 $`Q=0`$。

考虑全部 $`\mathbb Z_p`$ 线性 $`L:M\to K`$，满足
```math
 L(B)\subseteq A,\qquad
 L(\tau(u)y)-uL(y)\in A\quad(u\in A^\times,\ y\in M).\tag{2}
```
则
```math
 \boxed{L(M)\subseteq\pi^{-r}A,\qquad
       \min_{L,\,y}v_p(L(y))=-r/e.}\tag{3}
```
这里 $`v_p(p)=1`$。不要求 $`L`$ 本身为某种 IUT 评价。式 (2) 是为检测可能的桥梁而引入的限制。若 $`e\le p^d(p-1)`$，则在生成失败时一律 $`r=1`$，因为 $`e\sum_{h=0}^m p^{-h}<pq<T_1`$。特别地，在 RAW.zh-CN.md 各个坏位，不论长度多大，最多只多一层 $`\pi`$ 分母。

## 2　读数和商模的对应

以下将 Witt 向量和鬼像等同，$`[x]`$ 表示 Teichmüller 代表，$`V`$ 为移位。令 $`M^+=\ker w_0`$，则 $`M^+=VW_{s-1}(A)`$，$`M=B+M^+`$，$`(M^+)^2\subset pM^+`$，最后一式从 $`V(x)V(y)=pV(xy)`$ 可知。若 $`b\in B`$ 且 $`w_0(b)=px`$，则 $`b-p[x]\in M^+`$，故 $`b\bar Q=0`$。由 $`w_0:B\to A`$ 满射得上述 $`A/pA`$ 作用。

取 $`u=1+p`$。在 $`M^+`$ 上有
```math
([\!u\!]-u\,\mathrm{id})M^+=pM^+.\tag{4}
```
确实，在 $`V`$ 去掉第一槽后，除以 $`p`$ 的乘子有鬼坐标
```math
b_i=((1+p)^{p^{i+1}}-(1+p))/p,\qquad 0\le i<s-1.
```
$`b_i\equiv-1\bmod p`$ 且 $`b_i-b_{i-1}\in p^i\mathbb Z_p`$。只需用 $`(1+p)^{p^i}\equiv1\bmod p^{i+1}`$，也含 $`p=2`$。故 $`b_i`$ 及其倒数满足 $`\mathbb Z_p`$ 的鬼同余条件。于是乘子是 Witt 单位，得到 (4)。

由 (2)、(4) 有 $`pL(M)\subset A`$。模去整值后，$`L`$ 给出
```math
\bar Q\longrightarrow p^{-1}A/A\simeq A/pA.
```
这映射为 $`A/pA`$ 线性。对单位由 (2) 即得，非单位可写成两个单位之差。反过来每条这样的模同态都能给出 (2) 中的 $`L`$，因为 $`M`$ 是自由 $`\mathbb Z_p`$ 模，可以逐基提升。故全部可能的读数模整值恰为
```math
 \operatorname{Hom}_{A/pA}(\bar Q,A/pA).
```
在离散赋值环上把 $`\bar Q`$ 写成 $`A/(\pi^b)`$ 的直和，最大 $`b`$ 为 $`r\le e`$。将最长一项嵌入 $`p^{-1}A/A`$ 的 $`\pi^{-r}A/A`$ 给出等号。若 $`r=0`$ 用 $`w_0`$。式 (3) 得证。

还有更严格的版本。若把 (2) 的第二个 $`A`$ 换成 $`\pi A`$，只由 (4) 先得到 $`pL(M^+)\subset\pi A`$，不应直接把 $`p`$ 当作 $`\pi`$。若完全交换，即交换误差为零，则 (4) 立即给出 $`L(M^+)=0`$。此时 $`L`$ 经 $`w_0`$ 分解，由单位线性知 $`L(y)=c\,w_0(y)`$，$`c\in A`$。因此严格相容时无任何增量。

## 3　模 $`p`$ 坐标及局部化

写 $`A=O[T]/(E)`$，$`\pi`$ 为 $`T`$ 的像，$`E=T^e-pU,\ U(0)`$ 为单位。$`e=1`$ 时也可作此表示。先在 $`O[T]`$ 计算。$`W_s(O[T])\to W_s(A)`$ 逐坐标满，由此多项式的 $`\bar Q_{\rm poly}`$ 满射到 $`\bar Q`$。$`\tau(T)`$ 在目标上是 $`\pi`$ 的作用，幂零，故只需源在 $`T=0`$ 处的分量。

令 $`\phi(T)=T^p`$，$`\phi`$ 在 $`O`$ 上为 Frobenius，$`b_i`$ 为鬼坐标。按 [POLYNOMIAL.md 第 2–4 节](POLYNOMIAL.md)，取自由坐标
```math
 b_0,\qquad z_i=(\phi b_{i-1}-b_i)/p^i\quad(1\le i\le n).
```
模 $`p`$ 取 $`y_i=z_i`$，仅 $`p=2`$ 时改作 $`y_1=z_1,\ y_i=z_i-y_{i-1}^2`$。它们是三角的加性坐标。$`b_0`$ 可通过截面 $`(\phi^j b_0)_j`$ 消去。令 $`t=T\bmod p`$。$`\tau(T)`$ 在 $`y_i`$ 上为乘 $`t^{p^i}`$。对 $`\tau(F)`$，写 $`f=F\bmod p`$、$`\delta=(\phi F-F^p)/p\bmod p`$，则
```math
 y_i=f^{p^i-p}\delta .\tag{5}
```

回顾零点分量的两种插值商。令 $`\alpha=0,1,\ldots,p-1`$。第 $`i`$ 行 $`y_i`$ 的单项式 $`t^{\alpha+ph}`$ 对应一元级数环 $`k[[z]]`$ 中的 $`z^h`$，非零 $`\alpha`$ 时另有可逆的系数变换。按 $`i\bmod d`$ 分组。
- 当 $`\alpha>0`$，每组在 $`k[[z]]`$ 上除去所有对角系数的 $`Y`$ 多项式，$`Y_i=z^{p^{i-1}}`$，$`\tau(T)`$ 按 $`Y`$ 作用。这正是 POLYNOMIAL.md 的 $`\mathcal K`$，那里把 $`i`$ 倒序记为 $`n-i`$。
- 当 $`\alpha=0`$，除去 $`X`$ 的多项式，$`X_i=z^{p^{i-1}-1}`$，$`\tau(T)`$ 按 $`zX`$ 作用。这是该文的 $`\mathcal H`$。行 $`i=1`$ 的 $`X_1=1`$ 可直接拆掉，因它同其他节点之差均为单位。在其余行上可任取多项式，给拆掉的行指定任意值。

只需有限截断。比如在目标上每行次数至少 $`e p^i`$ 的项都由 $`\tau(T)^e`$ 消去。三角坐标化、两个商的分离及其全部关系参见上述文件。第 5 节的反向构造只用 (5)，不依赖分解的穷尽性。

## 4　消失方向

固定 $`a\ge0`$，在一组中令 $`i_0<i_1<\cdots`$ 为剩余行，$`i_j=i_0+jd`$，$`b_j=p^{i_j-1}`$。乘 $`\tau(T)^a`$ 后，第 $`j`$ 行可写为 $`z^{a b_j}g_j(z)`$。在前 $`a+1`$ 个节点插值并减去所得多项式。若不足 $`a+1`$ 个则全部插值。插值系数为整，因为第 $`j`$ 个分母的 $`z`$ 阶为各节点差的阶之和，至多 $`a b_j`$。对 $`X`$ 节点，差的阶比 $`Y`$ 少 1，同样整。

若有余行，在任一余行代入插值式时，第 $`j`$ 项的阶至少
```math
 a b_j+\sum_{l>j}^{a}(b_l-b_j)
   =j b_j+\sum_{l>j}^{a} b_l\ge \sum_{l=1}^{a} b_l .
```
对 $`X`$ 节点分子分母的 $`-1`$ 正好相消。原余行的阶也满足此界。故余行均有 $`i\ge r_0=1+(a+1)d`$。对于 $`\alpha>0`$，对应 $`y_i`$ 的 $`t`$ 阶至少 $`1+p\sum_{j=1}^a q^j=T_a`$。对于 $`\alpha=0`$，$`i_0\ge2`$，阶至少 $`p^2\sum_{j=1}^a q^j`$，当 $`a\ge1`$ 亦足够。若 $`a=0`$ 的 $`\alpha=0`$ 组，另有 $`i\ge d+2`$，此时只有 $`m\ge1`$ 才有余行，(1) 右侧已成立。所以消失方向无需在此情形给出阶界。

若 $`m<0`$，根本没有余行。否则换回 $`z_i`$，二进时新增的下一行项次数翻倍。单行单项式 $`z_i`$ 在符号和 Teichmüller 系数之外由 $`V^i[T^b]`$ 给出。因而只需考虑 $`i\ge r_0,b\ge T_a`$ 的 $`V^i[\pi^b]`$。长度 $`j+1`$ 上有
```math
 [x]\in pW_{j+1}(A)\quad\Longleftrightarrow\quad
 v_p(x)\ge 1+p^{-1}+\cdots+p^{-j}.
```
确实在域中解 $`[x]/p`$，第 $`h`$ 个 Witt 槽的赋值是 $`p^h(v_p(x)-1)-(p^h-1)/(p-1)`$，逐槽解鬼式时前一个槽的贡献唯一最低。最后一个槽给出最强的整性条件。若 (1) 的不等式不成立，$`b/e\ge T_a/e\ge\sum_{h=0}^m p^{-h}`$，而 $`n-i\le m`$，这些项全在 $`pM`$ 中。这就证明必要性。

## 5　构造达到阈值的读数

令 (1) 右侧成立，取 $`r_0=1+(a+1)d`$。在上述 $`y`$ 坐标中，考虑系数在 $`k`$ 中、有限支撑的线性泛函
```math
 \Lambda_c(y)=\operatorname{Tr}_{k/\mathbb F_p}\!\left(\sum_{i=1}^n\sum_{b\ge0} c_{i,b}[t^b]y_i\right).
```
这里线性是相对 $`\mathbb F_p`$。以下对于每个 $`i\bmod d`$ 的组分别求和。一个足以使 $`\Lambda_c`$ 在 $`B_{\rm poly}`$ 上为零的约束为
```math
 \sum_{i\ {\rm in\ group}} c_{i,b+k_0p^i}=0
 \quad(k_0\ge0,\quad b\ge0\ \text{或}\ p\mid b,\ -pk_0\le b<0).\tag{6}
```
这是因为 (5) 是 $`f^{p^i}\cdot f^{-p}\delta`$。若 $`f=t^j f_0`$ 且 $`f_0`$ 为单位，把 $`F`$ 写为 $`T^jF_0+pG`$，则 $`\delta=t^{jp}\delta(F_0)+\bar G^p`$。故 Laurent 级数 $`f^{-p}\delta`$ 中负次项的次数都是 $`p`$ 的倍数，最低为 $`-jp`$。$`f^{p^i}`$ 的每个非零系数来自 $`k_0\ge j`$，在该组内都相同。若 $`f=0`$，只需第 1 行的 $`p`$ 倍次系数全为零。此项也由 (6) 推出，对任意 $`h\ge0`$ 取 $`b=ph-k_0p`$ 并使 $`k_0`$ 足够大。

**初始系数。** 只在 $`i_j=1+jd,\ 0\le j\le a+1`$ 这组设非零系数。令 $`Y_j=z^{q^j}`$，取
```math
 c^0_{i_j,1+ph}=[z^{-1-h}]\left(\prod_{l\ne j}(Y_j-Y_l)\right)^{-1}\quad(h\ge0).
```
其余为零。Lagrange 插值给出 $`\sum_j Y_j^{k_0}/\prod_{l\ne j}(Y_j-Y_l)\in k[[z]]`$。这可由用首一多项式 $`\prod_j(X-Y_j)`$ 除 $`X^{k_0}`$ 后取余式的最高允许次系数得到。故 (6) 成立。分母最大阶为 $`\sum_{l=0}^{a}q^l`$，于是全部支撑均有 $`b\le T_a`$。且 $`c^0_{1,1+ap}=\pm1`$。

**使泛函穿过 $`E`$。** 令 $`u=\bar U`$，在 $`p=2`$ 时改取 $`u=\bar U+t^e`$。写 $`v=\sum_l v_l t^l=1/u`$，$`\sigma`$ 为 $`k`$ 上的 Frobenius。定义
```math
 (Rc)_{i+1,pb}=-\sum_{l\ge0}\sigma(v_l c_{i,e+b+l})\quad(b\ge0),\tag{7}
```
其余为零。遇到末行时不往下越界。记 $`D_i=e\sum_{h=0}^{n-i}p^{-h}`$。若每行支撑 $`b<D_i`$，则 $`D_{i+1}=p(D_i-e)`$ 说明 (7) 保持此性质，且末行 $`b<e`$ 不产生越界项。由 $`T_a<D_{r_0}`$，$`c^0`$ 满足这一要求。

断言 (7) 保持 (6)。只须看 $`b`$ 是 $`p`$ 的倍数的约束。回到前一行组求和，下标变成
```math
e+b/p+l+k_0p^i.
```
若 $`k_0\le e`$，平移量 $`e+b/p+l\ge0`$，直接用 (6)。若 $`k_0>e`$，则下标至少 $`e+k_0(p-1)>pe`$，超过所有 $`D_i`$。故仍为零。取有限和 $`c=\sum_{h=0}^{m}R^h c^0`$。因为 $`T_a<e\sum_{h=0}^{m}p^{-h}`$，第 $`m`$ 次转移后最大下标小于 $`e`$，再转移即零。

现在检查 $`\Lambda_c`$ 在 $`W_s(O[T])\to W_s(A)`$ 的核上为零。核中每个 Witt 坐标是 $`E`$ 的倍数。模 $`p`$ 的像由
```math
 V^i[E\omega T^l]\qquad(0\le i\le n,\quad l\ge0)
```
加性生成，$`\omega`$ 取剩余域基的 Teichmüller 提升。可从第一槽起逐槽用这样的项匹配模 $`pE`$，余下 $`pE`$ 倍数用 $`pV^i[EF']`$ 消去，再处理下一槽。$`i=0`$ 已属于幂图。设 $`i\ge1,b=e+l`$。第 $`i`$ 行为 $`-\bar\omega t^b`$。第 $`i+1`$ 行为 $`-\bar\omega^p t^{pl}u^p`$。更后各行 $`i+h`$ 的阶至少 $`p^h b-pe`$，当 $`h\ge2`$ 已超过所有支撑。确实在 $`z`$ 坐标上，第 $`i`$ 行为 $`-F`$，以后依次是 $`[F]`$ 在正下标的 $`z`$ 坐标，$`F=E\omega T^l`$。套用 (5)，二进时多出的第一个平方项即已计入 $`u`$。由于 $`\operatorname{Tr}(\omega^p c)=\operatorname{Tr}(\omega\sigma^{-1}c)`$，于是杀核只需
```math
 c_{i,e+l}+\sum_{h\ge0}u_h\,\sigma^{-1}(c_{i+1,p(l+h)})=0,\qquad
 u=\sum_h u_h t^h .
```
由 $`c^0`$ 无 $`p`$ 倍次支撑，这条恰由 (7) 与 $`uv=1`$ 得到。故 $`\Lambda_c`$ 是 $`\bar Q`$ 上良定义的函数。

最后取 $`y_1=\omega_0 t`$，其中 $`\omega_0\in k`$ 的绝对迹为 1，其他行为零。存在这种输入，因为 $`z`$ 坐标自由且变换可逆。乘 $`\tau(\pi)^a`$ 后仅剩 $`y_1=\omega_0t^{1+ap}`$。$`\Lambda_c`$ 给出 $`\pm1`$，证得 $`\pi^a\bar Q\ne0`$。这也完成 (1) 的证明。

## 6　所有初等因子

还可由上述方法算出 $`\bar Q`$ 作为 $`A/pA`$ 模的完整初等因子。令
```math
 L_{i,\alpha}=\max(0,\lceil(D_i-\alpha)/p\rceil),\qquad
 S_{i,a}=\sum_{h=1}^{\min(a,\lfloor(i-1)/d\rfloor)}p^{i-1-hd}.
```
则
```math
 \boxed{\dim_k \bar Q/\pi^a\bar Q=\sum_{i=1}^n\sum_{\alpha=1}^{p-1}
 \min(L_{i,\alpha},S_{i,a}) .}\tag{8}
```
相邻差即长度至少为 $`a`$ 的因子个数。

**先消去 $`p`$ 倍次部分。** 第 4 节末端的整性检验对任何单项式独立成立。$`b\ge D_i`$ 的 $`y_i`$ 单项式投到目标就为零，二进换元产生的下一项次数翻倍也为零。由第 5 节的核关系，对 $`i\ge2`$ 可逆地用第 $`i-1`$ 行项消去第 $`i`$ 行全部 $`p`$ 倍次项，原因是 $`u^p`$ 是 $`k[[t^p]]`$ 的单位，截断长度正由 $`D_i=p(D_{i-1}-e)`$ 对齐。更晚行无贡献。第 1 行的 $`p`$ 倍次项由 $`\mathcal H`$ 的幂等分离消去。

故取第 3 节的 $`\mathcal K`$ 商，逐行在 $`h\ge L_{i,\alpha}`$ 处截断即可满射到目标。这里消去 $`\mathcal H`$ 前先使用 $`\mathcal K`$ 与 $`\mathcal H`$ 的直和分离。反过来，截断 $`\mathcal K`$ 的任一 $`\mathbb F_p`$ 对偶泛函可写作 $`\Lambda_{c^0}`$，只在非 $`p`$ 倍次上支撑。它杀掉该组所有插值列，恰为 (6) 的非 $`p`$ 倍次约束。因为每组的系数变换仅含由 $`\alpha`$ 决定的非零系数和组内相同的 Frobenius 幂，扭转不改变这些约束。用 (7) 反复至零即给出目标对偶上的延拓，在原非 $`p`$ 倍次的值不变。没有遗漏的新关系。该满射对 $`\pi`$ 作用相容，因各行乘 $`t^{p^i}`$ 保持余数类 $`\alpha`$。

**计算截断插值商。** 每组固定 $`\alpha`$，以下用 $`j=0,\ldots,h-1`$ 依次编号，令 $`b_j=p^{i_j-1},\ H_j=L_{i_j,\alpha},\ u_j=\min(H_j,a b_j)`$。其中 $`b_j`$ 严增，$`H_j`$ 非增。商掉 $`\pi^a`$ 后要算的是
```math
 \left(\bigoplus_j k[[z]]/(z^{u_j})\right)\Big/\langle(Y_j^k)_j:k\ge0\rangle_{k[[z]]},
 \qquad Y_j=z^{b_j}.
```
生成矩阵由对角列和 Vandermonde 列组成。满阶子式的最低阶即长度。对用插值列的行集 $`J`$，选连续的幂 $`0,\ldots,|J|-1`$ 达到最低阶，因任意交错式均被 Vandermonde 因子整除。故需要最小化
```math
\sum_{j\notin J}u_j+\sum_{i<j,\ i,j\in J} b_i.\tag{9}
```

以下给出该最小值的直接证法。$`a=0`$ 显然。若 $`|J|>a+1`$，去掉最左项不会增加代价。令 $`t`$ 为首个满足 $`H_t\le a b_t`$ 的行，无此行取 $`t=h`$。选中一行相对不选中的节省是 $`u_j-kb_j`$，其中 $`k`$ 为其右边已选行数。固定大小和两侧选中数，在左段 $`j<t`$ 该量随 $`j`$ 非减，在右段 $`j\ge t`$ 非增。故可在左段选最右的若干行，在右段选最左的若干行，使 $`J`$ 为以 $`t`$ 为分界的连续段。若左端仍有更早行，则可从左补齐到 $`a+1`$ 项或抵达首行，因为补入者的 $`k\le a`$。因此可取
```math
J=[\max(0,v-a-1),v),\qquad v\ge t.
```
此时代价为 $`\sum_{j<v}S_{i_j,a}+\sum_{j\ge v}H_j`$，把 $`j<v-a-1`$ 的 $`a b_j`$ 看作给其后 $`a`$ 行各贡献 $`b_j`$ 即可。因 $`S_{i_j,a}`$ 非减且不超过 $`a b_j`$，与 $`H_j`$ 的交叉不早于 $`t`$。最小值正是逐项取小。得证 (8)。

### 6.1　两个简化

也可逐行证明 (9) 的结果。添加第 $`j`$ 行时，令 $`I`$ 为紧邻此前的 $`\min(j,a)`$ 行，$`P(X)=\prod_{l\in I}(X-Y_l)`$。它在更早行的阶为 $`a b_l`$，故在所有前行均为零。第 $`j`$ 行阶为 $`D=\sum_{l\in I}b_l=S_{i_j,a}`$。反向，任取在所有前行消失的多项式，用 $`P`$ 作带余除法。余式按在 $`I`$ 上的值作 Lagrange 插值。第 $`l`$ 基函数在 $`Y_j`$ 的阶为 $`\sum_{h\in I,h>l}(b_h-b_l)`$，非负且加 $`a b_l`$ 后至少为 $`D`$。由于 $`H_l\ge H_j`$，余式在 $`Y_j`$ 处阶至少 $`\min(D,H_j)`$。故每新行给商增加的长度正是 $`\min(D,H_j)`$。

式 (8) 还可以写成
```math
 \sum_{i=d+1}^n\min\{\lceil D_i\rceil-\lceil D_i/p\rceil,\ (p-1)S_{i,a}\}.
```
因为对 $`\alpha`$ 求和就是数 $`1\le b<\min(D_i,pS_{i,a})`$ 中不被 $`p`$ 整除的 $`b`$。随 $`s`$ 增长，(1) 所给的最小指数的上确界是
```math
 r_\infty=1+\left\lfloor\log_q\left(1+\frac{(e-1)(q-1)}{q(p-1)}\right)\right\rfloor .
```
这是因为存在某个长度使 $`\pi^a\bar Q\ne0`$ 当且仅当 $`1+(p-1)\sum_{j=1}^a q^j\le e`$。对 $`e\ge2`$，$`r_\infty/e\le2/3`$，唯一可取等的 $`(p,d,e)`$ 为 $`(2,1,3)`$。事实上 $`e\ge1+2+\cdots+2^{r_\infty-1}=2^{r_\infty}-1`$，$`r_\infty=1`$ 时另用 $`e\ge2`$。

## 7　主算例上能增加多少

**相对体积的归一化。** 若用 $`J=\operatorname{Hull}(L(B))`$ 代替 (2) 中两个 $`A`$，且 $`J\ne0`$，则除以任一理想生成元后即可用 (3)。上界 $`r\log p/e`$ 可达。构造时选含 $`1`$ 的 $`\mathbb Z_p`$ 基并令 $`L(1)=1`$，不改变模 $`A`$ 的读数。若只要求 (2)，却拿一个严格小于 $`A`$ 的 $`J`$ 当作比较起点，不能由 (3) 推出同样的相对体积上界。参看 [LINEAR.md 第 2 节](LINEAR.md) 的无交换性情形。

在 [RAMIFIED.md 第 6 节](RAMIFIED.md) 的 B 组，若为数值比较取 $`s=(\ell+1)/2`$，$`P`$ 处不附带交换性时，最大 Smith 指数是 $`1000000001`$。要求 (2) 后 $`r=1`$，每个标准读数的最大增量仅为 $`\log(P)/72000000012`$。$`R`$ 处两者均为零。此处对齐长度只为实验，没有以此认定两套理论的标号相同。

**两种容许插入读数的方式。** 沿用 [RAW.zh-CN.md](RAW.zh-CN.md) 的全部坏位和标号。为避免与 Witt 模混淆，称对数壳的 $`n_j=j+1`$ 重张量为 $`M_{\rm sh}`$，其全纯包为 $`p^{-n_j(1-1/e)}R^\nu`$。坏位每一项的起始分式理想界为
```math
p^{\lfloor\lambda\rfloor-n_j(1-1/e)}R^\nu,\qquad \lambda=q_p j^2/(2\ell).
```
考虑在全部坏位各加以下操作，其他位置保持 RAW.zh-CN.md 的估计。

1. **在乘 $`\theta_j`$ 的同一槽，乘入一个满足 (2) 的读数，然后才作保格作用。** 因 $`e\le p-2`$，任意长度的读数赋值均至少 $`-1/e`$。$`\ell\nmid q_p`$ 且 $`1\le j<\ell`$，故 $`\lambda`$ 非整数，$`e\lambda`$ 为整数，因而 $`\lfloor\lambda-1/e\rfloor=\lfloor\lambda\rfloor`$。$`I=\mathfrak m^{1-e}`$ 为分式理想。以完整 $`M_{\rm sh}`$ 为起点时，乘积仍在 $`p^{\lfloor\lambda\rfloor} M_{\rm sh}`$ 中。随后全部保格作用及最后取包不改变分式理想上界。
2. **在全部保格作用之后、最后取包之前，每一槽再独立乘入一个满足 (2) 的读数。** 总损失至多 $`n_j/e`$，放宽后为 $`p^{\lfloor\lambda\rfloor-n_j}R^\nu`$。其体积至多 $`(n_j-\lfloor\lambda\rfloor)\log p`$。这一项已经是 RAW.zh-CN.md 式 (7) 采用的放宽，那里用 $`1-1/e\le1`$。故**即使两处都加上这些读数**，以 $`M_{\rm sh}`$ 为起点的 B 组仍给出 $`(B_\Theta-Q)/A'+(\log2)/2<-5.126864`$ 的上界。该处的 $`Q`$ 恢复为 q 次数。

第二项对已满足原始分式理想界的其他输出也直接成立。若把每槽读数重复相乘、读数作用改为非线性算子、将已放大的全纯包重新送入保格作用，或连好位的允许像也改变，上述估计没有作出判定。这里不主张 (2) 是原 IUT 的公理，也没有把 [OpenAI 定理 2.1(iii)](https://github.com/openai/math/blob/main/preprints/The-abc-conjecture-December-11-2026/build/main.tex#L769-L814) 的特征 $`p`$ 形式矩阵直接当成局部混合特征线性读数。

## 8　复核

在本目录运行

~~~sh
python3 -B equivariance.py
python3 -B equivariance.py 2 1 4 5
~~~

[程序](equivariance.py) 复用 [ramified_check.py](ramified_check.py) 的整数环乘法和 Witt 基底，在模 $`p`$ 有限向量空间中求出 $`B`$ 的基，逐次对商作用 $`\tau(\pi)`$ 并算秩。单次参数依次为 $`p,d,e,s`$，另可给出 $`\pi^e=p(c_0+c_1\pi)`$ 的两个系数。批量 650 组的幂零指数和各幂余维均核对通过。计算核对范围包括二进、野分歧和临界值两侧，未以有限计算取代一般证明。
