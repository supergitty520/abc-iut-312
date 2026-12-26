# 直接在 IUT 所选坏位上计算幂图的缺额

本稿接 [POWERS.zh-CN.md](POWERS.zh-CN.md) 和 [LINEAR.md](LINEAR.md)。动机是先前的无分歧局部模型与 [RAW.zh-CN.md](RAW.zh-CN.md) 的坏位不一致。这里把第三个发现直接带到坏位的实际完备化，计算全部初等因子。文末说明这一结果能否改变体积比较。未作外部审稿或机器证明。

## 1　结论

令 $`A`$ 为某个有限扩张 $`K/\mathbb Q_p`$ 的整数环，$`\mathfrak m`$ 为极大理想，$`k=\mathbb F_{p^d}`$ 为剩余域，绝对分歧指数 $`e`$。取 $`O=W(k)\subseteq A`$，$`\sigma`$ 为其 Frobenius。写
```math
 \tau_s(x)=(x,x^p,\ldots,x^{p^{s-1}}),\quad
 B_s=\mathbb Z_{(p)}[\tau_s(x):x\in A],\quad
 M_s=w(W_s(A)),\quad Q_s=M_s/B_s.
```
$`w`$ 为 $`p`$ 典型 Witt 鬼映射。令 $`a\in O`$ 在第 $`j`$ 个鬼分量上按 $`\sigma^j(a)`$ 相乘。这个对角作用保 $`B_s`$，因为所有 Teichmüller 代表提供这样的向量，其 $`\mathbb Z_p`$ 张成是 $`O`$。这里确实能用 $`\mathbb Z_p`$ 系数。按 [POLYNOMIAL.md 第 2 节](POLYNOMIAL.md) 的整数差分，$`B_s`$ 包含某个 $`p^N A^s`$，因而闭且为满格。

令 $`n=s-1`$。下列为本次研究得到的公式。

1. **任意长度，$`1\le e\le p-1`$。** 有 $`\dim_k Q_s/pQ_s=\max(0,e(n-d)-1)`$。
2. **首次失效，所有 $`e\ge2`$。** 取 $`s=d+2`$，有
```math
 Q_s\simeq
 \begin{cases}
  O/p^2O\oplus k^{e-2},&2\le e\le p-2,\\
  k^{\min(e,p)-1},&e\ge p-1 .
 \end{cases}
 \tag{1}
```
3. **整初等因子。** 设 $`2\le e\le p-2`$，$`n\ge1`$，$`R_0=\lceil n/d\rceil`$，并且
```math
R_0\le p-2,\qquad p^2\ge e(2R_0+1)+R_0. \tag{2}
```
对 $`1\le i\le e`$，$`1\le j\le n`$，记 $`t=\lceil j/d\rceil`$，定义
```math
 \gamma_i(h)=\lceil(h-i)/e\rceil,\qquad
 C_i(0)=0,\qquad C_i(t)=\max(0,t-1+\gamma_i(t)-\gamma_i(p)).
```
则 $`Q_s`$ 为下列 $`O/p^{D_{j,i}}O`$ 的直和，**删去 $`(j,i)=(n,e)`$**。指数为零的项不贡献。
```math
 \boxed{D_{j,i}=\sum_{a\ge1}(j-ad)_+ +\gamma_i(t)
 -\mathbf 1_{d\mid j-1}\big(C_i(t)-C_i(t-1)\big)} .
 \tag{3}
```
这里 $`x_+=\max(0,x)`$。在 RAW.zh-CN.md 的每个极点，都有 $`\ell\le e\le p-2`$ 且 $`p>10\ell`$，所以 $`s\le\ell`$ 时自动满足 (2)。

## 2　对角格与模 $`p`$ 计算

先假定 $`e\le p-1`$。对角像记作 $`\iota(O)`$。有
```math
 M_s=\iota(O)+\bigoplus_{j=0}^n p^j\mathfrak m .
 \tag{4}
```
任意 $`z\in\mathfrak m`$ 满足 $`z^{p^r}\in p^r\mathfrak m`$，因为 $`p^r\ge er+1`$。逐槽解 Witt 鬼式可知右边包含于左边。直和格与对角格的交为 $`\iota(p^{n+1}O)`$。在 $`A^s`$ 中，直和格的 $`O`$ 余长度为 $`e\sum_{j=0}^n j+s`$，加上对角格减去 $`s`$。而 $`M_s`$ 的余长度恰为 $`e\sum j`$，可从逐槽前导系数 $`p^j`$ 算出。因此两格相等。

以下把第 $`j`$ 个分量除以 $`p^j`$，对应自由行 $`y_j\in\mathfrak m`$。模掉对角后只有一个额外的 $`O`$ 关系
```math
 v=(p^{n+1-j})_{0\le j\le n}.
 \tag{5}
```
在这些坐标上，$`B_s`$ 除对角部分外由下列两类列生成，$`z\in\mathfrak m`$，
```math
 \left(\frac{z^{p^j}}{p^j}\right)_j,\qquad
 \left(\frac{(1+z)^{p^j}-1}{p^j}\right)_j .
 \tag{6}
```
这是因为任一单位均为 Teichmüller 单位乘 $`1+z`$，幂图对乘法封闭。

取一致化元 $`\pi`$，用 $`O`$ 基 $`\pi,\ldots,\pi^{e-1},p`$ 表示 $`\mathfrak m`$。令 $`V=\mathfrak m/p\mathfrak m`$。第一列在第零行取遍 $`V`$，在第一行为 $`C(z)=z^p/p\bmod p\mathfrak m`$，其余行全零。这里 $`C`$ 是只取 $`\pi`$ 首系数的 $`\sigma`$ 半线性映射，$`e=1`$ 时用基 $`p`$。事实上交叉项含额外因子 $`p`$，且 $`\mathfrak m^{2p}\subset p^2\mathfrak m`$。第一列的全体模 $`p`$ 像是第零行的一个图。

由第二列减去第一列，第一行是
```math
 h(z)=\sum_{a=1}^{p-1}\frac{(-1)^{a-1}}a z^a\bmod p\mathfrak m ,
```
其余 $`j\ge2`$ 行都是 $`h(z)+C(h(z))`$。这只需先展开 $`(1+z)^p`$，再用 $`((1+p^j b)^p-1)/p^{j+1}\equiv b\bmod p\mathfrak m`$ 对 $`j\ge1,b\in\mathfrak m`$ 的同余。$`h`$ 的一次系数为 1，故在幂零环 $`V`$ 上可逆。特别地 $`C(h(z))=C(z)`$，也覆盖 $`p=2,e=1`$。

在 $`V`$ 的各坐标上施 $`\sigma^{-j}`$，使第 $`j`$ 行的 $`k`$ 作用变成通常作用。记 $`u_j=\sigma^{-j}h(z)`$，则 $`u_{j+d}=u_j`$。$`(u_1,\ldots,u_d)`$ 的 $`k`$ 张成是 $`V^d`$，因为逐坐标用一组 $`\mathbb F_p`$ 基即可得到可逆 Moore 矩阵。第一行变成 $`u_1`$，第 $`j\ge2`$ 行变成 $`u_j`$ 加上一个仅依赖 $`u_{j-1}`$ 的 $`k`$ 线性项。故前 $`d`$ 行对 $`u_1,\ldots,u_d`$ 的矩阵是块下三角，且对角全为恒等。更后各行只依赖这些参数。若 $`n>d`$，(5) 在模 $`p`$ 下只删末行一个方向，前 $`d`$ 行仍不变。若 $`n\le d`$，已经张满。由此得到第 1 项。

## 3　首次失效的精确商，任意分歧指数

取 $`n=d+1`$。令 $`A=O[\pi]`$，$`\pi`$ 的 Eisenstein 多项式为 $`E=T^e+pU(T)`$，$`U(0)`$ 是单位。注意不能把 $`E(\pi)=0`$ 直接当成 $`E(T)`$ 杀掉幂图商。多项式环中 $`T`$ 对第 $`n`$ 鬼坐标的作用是乘 $`T^{p^n}`$。

按 [POLYNOMIAL.md 第 5 节](POLYNOMIAL.md) 式 (4)，$`O[T]`$ 的商可以通过
```math
 \Delta(b)=b_n'/p^n-b_1'/p
```
来读出。在每个 $`\alpha=[a]`$ 处取 $`t=T-\alpha`$，读取 $`[t^{r-1}]\Delta/r`$，$`r=1`$ 取模 $`p^{\varepsilon_p}`$，$`2\le r<p`$ 取模 $`p`$，其中 $`\varepsilon_p=2`$ 对奇素数，二进取 1。这些坐标给出同构。确实，短一层的幂图满，故每个类都可以仅由末槽 $`p^n h`$ 代表，此时 $`\Delta=h'`$。

从多项式环到 $`A`$ 的 Witt 映射满射，核的每一个 Witt 坐标都是 $`E`$ 的倍数。用移位算子 $`V_W`$ 和 Witt 的 Teichmüller 代表 $`[\,\cdot\,]_W`$，核由所有 $`V_W^i[Eg]_W`$ 加性生成。代入鬼式，令 $`F=Eg`$，则 $`i=0`$ 对应零类，$`i=n`$ 给 $`F'`$，$`i=1`$ 给 $`(F^{p^d-1}-1)F'`$，$`1<i<n`$ 给 $`F^{p^{n-i}-1}F'`$。

所有非零 $`a`$ 处 $`E(\alpha)`$ 为单位，单用 $`i=n`$ 就能消去任意方向且不影响零点。在各点对 $`g`$ 指定模 $`(p^2,t^p)`$ 的数据，用中国剩余定理即可。零点处，高次项 $`F^{p^h-1}F'`$ 对 $`h\ge1`$ 全部消失。一次坐标使用 $`F(0)\in pO`$，其他坐标使用 $`F\bmod p=T^e\bar g`$。故在零点只需除去 $`F'`$ 的像。对奇素数，以 $`U_j,g_j`$ 记系数，关系为
```math
 \left(p(U_0g_1+U_1g_0)\bmod p^2,\quad
 ([T^r]T^e g\bmod p)_{2\le r<p}\right).
```
若 $`2\le e\le p-2`$，$`g_0`$ 和 $`g_1`$ 都出现在后面的坐标中，可以消去所有 $`r\ge e`$ 的方向，一次坐标仍完整保留模 $`p^2`$。若 $`e\ge p-1`$，$`g_1`$ 不再出现在后面的坐标中，能单独消去一次坐标的 $`p`$ 倍。二进时只有一次坐标，已是模 2，$`F'`$ 不再施加关系。对扭转的标量作用统一施逆 Frobenius 即得 (1)。

例如 $`p=5,d=1,\pi^2=5`$ 时，$`Q_3`$ 的整商为 $`\mathbb Z/25`$。具体的读数是 $`[T^0]\Delta+(5/3)[T^2]\Delta\bmod25`$，它杀掉上述全部关系，而末槽 $`p^2T`$ 给出 1。


## 4　足以处理主例全部坏位的整格描述

以下证明 (3)。$`R_0=1`$ 时由第 2 节与 Nakayama 引理已知满性，设 $`R_0\ge2`$。由 Hensel 引理可选 $`\pi`$ 满足 $`\pi^e=p u`$，$`u\in O^\times`$。做法是把任一一致化元的 $`e`$ 次幂除以 $`p`$，取剩余的 Teichmüller 提升 $`u`$，消去主单位的 $`e`$ 次根。取基 $`\pi,\ldots,\pi^{e-1},p`$。记 $`c(z)`$ 为其中第一项系数。

先在 (4) 的归一化行上做一次剪切。取 $`b=d`$ 若 $`d\ge2`$，$`b=2`$ 若 $`d=1`$，均有 $`2\le b\le n`$。只替换第一行
```math
 y_1\longmapsto y_1-\frac{\pi^p}{p}\,\sigma(c(y_0)-c(y_b)).
 \tag{7}
```
这是整的可逆 $`O`$ 线性操作，因为 $`b`$ 是 $`d`$ 的倍数而第一行作用为 $`\sigma`$。关系 (5) 不变。

在 $`j=1,\ldots,n`$ 行中，令 $`L`$ 为以下向量的 $`O`$ 张成
```math
 (p^{j(h-1)}a)_{1\le j\le n},\qquad 1\le h\le R_0,\quad a\in\mathfrak m^h .
```
写 $`\delta_j`$ 为只放入第 $`j`$ 行的嵌入，$`L^+=L+\delta_1\mathfrak m^p`$。我们的断言是，**经过 (7) 后，(6) 张成的格恰为 $`\mathfrak m\oplus L^+`$**。此处尚未除去 (5)。

### 4.1　分块和单行估计

在每个基坐标 $`i`$ 的第 $`j`$ 行施 $`\sigma^{-j}`$。$`\mathfrak m^h`$ 的第 $`i`$ 坐标是 $`p^{\gamma_i(h)}O`$。用 $`O`$ 的一组 $`\mathbb Z_p`$ 整基和其模 $`p`$ 可逆的 Moore 矩阵，可将同余类 $`j\bmod d`$ 分开。因而 $`L`$ 是独立块的直和，在每个 $`i`$ 和每个同余块中由下列列生成
```math
 p^{\gamma_i(h)}\big((p^j)^{h-1}\big)_j,\qquad 1\le h\le R_0.
 \tag{8}
```
取同余块内的拉格朗日插值多项式，在节点 $`p^j`$ 取 1，其他节点取 0。其分母的 $`p`$ 阶为 $`\sum_{a\ne j,\ a\equiv j\bmod d}\min(j,a)\le j(R_0-1)`$，这里 $`1\le a\le n`$。又 $`\gamma_i(h)\le\gamma_i(R_0)`$，所以
```math
 \delta_j p^{j(R_0-1)}\mathfrak m^{R_0}\subset L.
 \tag{9}
```

### 4.2　任意生成元均在目标格内

非单位 $`z`$ 的 $`j\ge2`$ 行已在 (9) 右端的 $`p`$ 倍中，因
```math
 p^j-ej\ge e\big(j(R_0-1)+1\big)+R_0.
```
$`j=2`$ 正是 (2)，以后逐步成立。在第一行，$`z^p-\pi^p\sigma(c(z))\in p\mathfrak m^p`$，这是因为写 $`z=\pi c(z)+z'`$，$`z'\in\mathfrak m^2`$ 后，混合项均含 $`p`$，而 $`2p\ge p+e`$。又 $`c(y_b)\in pO`$，故经 (7) 后第一行在 $`\mathfrak m^p`$ 内。

对主单位写 $`1+z=\exp(\lambda)`$，$`\lambda\in\mathfrak m`$。因 $`1/e>1/(p-1)`$，这是双射。未剪切的第 $`j\ge1`$ 行为
```math
 \sum_{h\ge1}p^{j(h-1)}\lambda^h/h! .
```
前 $`R_0`$ 项在 $`L`$ 中，余项逐行在 $`pL`$。事实上 $`h>R_0`$ 时 $`v_p(h!)\le h-R_0-1`$，由 $`R_0\le p-2`$ 和 $`v_p(h!)\le(h-1)/(p-1)`$ 得到，代入 (9) 即可。另有 $`y_0\equiv y_b\equiv\lambda\bmod\mathfrak m^2`$，所以 (7) 的校正仍在 $`\mathfrak m^p`$。

### 4.3　目标格没有多算

记 $`G=\mathfrak m\oplus L^+`$。先考虑非单位列的差 $`\tau_s(x+y)-\tau_s(x)-\tau_s(y)`$。第零行相消。所有 $`j\ge2`$ 行在 $`pL`$ 中，且 $`c(y_b)\in p^2O`$，由 (9) 及 $`b\ge2,R_0\ge2`$ 可知。因此第一行的剪切误差在 $`p\mathfrak m^p`$ 中。第一行其余部分为
```math
 ((x+y)^p-x^p-y^p)/p.
```
取 $`x=\pi`$，$`y=a\pi`$，由次数 $`p-1`$ 的非零多项式 $`\big((1+a)^p-1-a^p\big)/p`$ 模 $`p`$ 的性质可选 $`a\in O`$，使第一行的 $`\mathfrak m`$ 阶为 $`p`$。再依次取 $`y=\pi^{1+r}`$，$`1\le r<e`$，首项 $`x^{p-1}y`$ 给出阶 $`p+r`$。故模 $`pG`$ 已获得 $`\delta_1\mathfrak m^p`$ 的全部像。

扣去这些项，非单位列的第零行遍历 $`\mathfrak m`$，其余行模 $`pG`$ 可消去。主单位列也可去掉第零行和剪切校正。将 $`\lambda`$ 换成 $`a\lambda`$，取整数 $`1\le a\le R_0`$。模 $`p`$ 的 Vandermonde 矩阵可逆，能分离出每个次数 $`h`$。因为 $`h!`$ 是单位，极化恒等式将 $`\lambda^h`$ 的加性张成扩大到 $`\mathfrak m^h`$。由此在 $`G/pG`$ 张满所有行，Nakayama 引理即证所断言的格等式。

## 5　计算初等因子

每一块的行号记为 $`j_1<\cdots<j_r`$，是公差 $`d`$ 的等差列。在 (8) 中用 $`\prod_{a<h}(X-p^{j_a})`$ 替代第 $`h`$ 列的 $`X^{h-1}`$，$`h\le r`$。因权 $`\gamma_i(h)`$ 单调不减，列变换是整可逆的。次数更高的列可除以所有节点的首一消去多项式，故不再改变格。所得下三角矩阵每列均可被对角元整除，前 $`t`$ 个 Smith 指数之和为
```math
 S_t=\sum_{a=1}^t\gamma_i(a)+\sum_{a=1}^{t-1}(t-a)j_a .
```

当 $`j_1=1`$，还要加入仅在第一行非零的 $`p^{\gamma_i(p)}`$ 列。含此列的 $`t`$ 阶子式最低阶为 $`\gamma_i(p)`$ 加上去掉第一行后普通列的 $`t-1`$ 阶最低阶，恰等于 $`S_t+\gamma_i(p)-\gamma_i(t)-(t-1)`$。故前 $`t`$ 个指数和变成 $`S_t-C_i(t)`$。作差便是 (3)。

第零行已满。关系 (5) 只在 $`i=e`$ 上非零，其中第 $`j`$ 行为 $`p^{n-j}`$。在该 $`i`$ 的各块中按 $`j`$ 从小到大归并指数。这列指数非降。到修正位置 $`j=1+(t-1)d`$ 时，原增量为 $`t-1+\gamma_e(t)-\gamma_e(t-1)`$，扣掉的量至多 $`1+\gamma_e(t)-\gamma_e(t-1)`$，首次 $`t=1`$ 不修正。其余位置无碍。因此任意 $`r<n`$ 的最小 $`r`$ 阶子式可以选在不含第 $`n`$ 行的前 $`r`$ 行上。给它添第 $`n`$ 行和关系列，沿关系列展开，末行系数为单位，其他系数被 $`p`$ 整除，故最低项不消。反向的下界也由展开给出。因此加上关系列只将最大指数换成零，亦即删去 $`(n,e)`$。证毕。


## 6　在主例两个指定位置的确切值

取 [RAW.zh-CN.md](RAW.zh-CN.md) 的 $`K,\ell,P,R`$。本节选取 $`s=(\ell+1)/2`$，仅将长度与最大的张量因子数对齐，以便定量比较。这是本项实验的选择。OpenAI 的定理没有把 Witt 形式增量等同于这些张量因子。

### 6.1　实际完备化

取 $`p=P`$ 或 $`R`$，令 $`d`$ 为 $`p`$ 模 $`\ell`$ 的乘法阶，$`q_p`$ 为 $`J`$ 的极点阶，$`r=15/\gcd(15,q_p)`$。用 [raw_witt.py](raw_witt.py) 的整数模幂可核验
```math
 d_P=2000000000,\qquad d_R=6000000000,\qquad
 p^d\equiv1\bmod (p-1)60\ell .
```
阶的最小性按 $`d`$ 的全部不同素因数 $`a`$ 验证 $`p^{d/a}\not\equiv1\bmod\ell`$。设 $`U/\mathbb Q_p`$ 是 $`d`$ 次非分歧扩张。于是 $`U`$ 含 $`\mu_{60\ell}`$，且每个 **$`\mathbb Z_p^\times`$ 中的单位**都能在 $`U`$ 开 $`60\ell`$ 次根。后者来自剩余乘法群的循环性和 Hensel 引理。

有等式
```math
 K_v=H:=U(p^{1/(4r\ell)}).
```
首先，$`T`$ 的局部域在 $`H`$ 内，$`v_p(B)=1`$，$`H`$ 还有 $`\sqrt[4]B`$。由 $`\lambda=w(1+\sqrt B/w)/(2\sqrt B)`$，括号为主单位，$`w/2`$ 是基域元素，故 $`\sqrt\lambda\in H`$。变换 $`x\mapsto x/\lambda`$ 后，$`E_\lambda`$ 是 $`E_{1/\lambda}`$ 的 $`\lambda`$ 扭曲。$`1/\lambda`$ 的阶为正，节点切线由 $`\pm i`$ 给出，乘法约化分裂。Tate 参数 $`q`$ 由 $`J^{-1}`$ 的逆级数给出，属于 $`\mathbb Q_p`$，阶为 $`q_p`$。由 $`15\ell/\gcd(15\ell,q_p)=r\ell`$ 得 $`q^{1/(15\ell)}\in H`$，故全部所需扭点都已在 $`H`$。

反过来，Weil 配对使 $`K_v`$ 含有 $`U`$。在 $`U T`$ 上，$`E_\lambda`$ 的奇阶 $`15\ell`$ 扭点的 Tate 循环商按 $`\lambda`$ 的二次特征作用，故 $`K_v`$ 含 $`\sqrt\lambda`$。$`\lambda`$ 在 $`T`$ 的整数阶为负奇数，故 $`4\mid e(K_v/\mathbb Q_p)`$。解扭曲后再由 Tate 均匀化有 $`r\ell\mid e(K_v/\mathbb Q_p)`$。两数互素，而 $`H/U`$ 由 Eisenstein 多项式给出且次数恰为 $`4r\ell`$。这就证明等式。

### 6.2　两个位置给出迥异的整商

取 $`n=s-1=3000000000`$。得到

| 位置 | 组别 | 剩余次数 $`d`$ | 分歧指数 $`e`$ | 最大 Smith 指数 |
|---|---|---:|---:|---:|
| $`P`$ | A | 2000000000 | 360000000060 | 1000000001 |
| $`P`$ | B | 2000000000 | 72000000012 | 1000000001 |
| $`R`$ | A、B | 6000000000 | 360000000060 | 0 |

在 $`R`$ 有 $`n\le d`$，所以 $`Q_s=0`$。在 $`P`$，记 $`k_0=n-d=10^9`$，则 (3) 中只有第二次出现的行贡献非零指数。对 $`a=1,\ldots,k_0`$，第 $`d+a`$ 行给一个 $`a+1`$ 和 $`e-1`$ 个 $`a`$。最后删去一个 $`k_0`$。因此
```math
 \operatorname{length}_O(Q_s)=e\,k_0(k_0+1)/2,\qquad
 \operatorname{length}_{\mathbb Z_p}(Q_s)=d\,e\,k_0(k_0+1)/2.
```
这不需要在计算机中生成数十亿行的矩阵。

### 6.3　为什么没有补上推论

两个位置都满足
```math
 \operatorname{Hull}(B_s)=\operatorname{Hull}(M_s)=A^s ,
```
因为每个投影都有 1 且都整。经过某个特意构造的 $`O`$ 线性读数，这种巨大指数确实可以测得，见 [LINEAR.md 第 2 节](LINEAR.md)。但只要把幂图元素或整鬼坐标作为附加乘子作用到坏位对数壳张量，它们都保持 $`\mathfrak D^{-1}`$。即使先换成全部整数，再允许保格同构，仍然满足 [SCOPE.md 第 2 节](SCOPE.md) 的包含。这也是实际坏位上的检验。一般说来，在体积计算之前选取线性读数、分母或其他作用的过程本身必须先证明属于原文规定的可能像。这里没有以两种体积偶然接近为由将它们认同。

## 7　计算的独立核对

[ramified_check.py](ramified_check.py) 采用直接的 Witt 基底法。测试环为 $`O[\pi]`$，$`\pi^e=p(c_0+c_1\pi)`$，$`p\nmid c_0`$。在 $`\mathbb Z_p`$ 整基 $`w`$ 上取 $`V_W^i[w]_W`$ 为 $`M_s`$ 的基，三角性由第 $`i`$ 行首次出现 $`p^i w`$ 给出。乘 $`[u]_W`$ 把它送到 $`V_W^i[u^{p^i}w]_W`$。先在模 $`p^{N+s}`$ 中算鬼向量，逐行减掉已知整基贡献再除以 $`p^i`$，故最终系数在模 $`p^N`$ 意义下正确。

主单位可用 $`1+\omega_b\pi^i`$ 拓扑生成，$`1\le i\le\lfloor ep/(p-1)\rfloor`$，$`\bar\omega_b`$ 为剩余域的 $`\mathbb F_p`$ 基。逐层商由这些元张满，更深处的主单位有相差 $`e`$ 层的 $`p`$ 次根，可用收敛的对数与指数证明。另取 $`\pi`$ 与 Teichmüller 单位基。后者的对角向量张成整个 $`O`$。从 1 出发，反复乘这些向量并对加法子模消元，即得到 $`B_s`$ 的有限像。程序保留主元改善时被替换的整列，并加入消去主元的最小 $`p`$ 幂倍数，故各首坐标核也被生成。由商模 $`p^a`$ 的长度减去模 $`p^{a-1}`$ 的长度，得到指数至少 $`a`$ 的因子个数。

~~~sh
python3 -B ramified_check.py --check
python3 -B ramified_check.py 5 1 2 3 3
python3 -B ramified_smith.py
python3 -B raw_witt.py
~~~

第一组用 204 个例子核对模 $`p`$ 维数和首次失效处的结论。第二行应显示 $`[1,1,0]`$，即有一个指数为 2 的因子。第三组另核对整初等因子，2026 年 12 月 26 日巴黎 07:40 确认 366 组全部通过，最后一行只核对实际大素数的阶和上文闭公式。
