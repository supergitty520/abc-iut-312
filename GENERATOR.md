# 仅用原生成元的轨道作下界

本篇不要求第一个区域是最大整环、完整壳或普通整数张量的全部倍数。固定原始生成元即可。先说明所取的最低条件，继而在此条件下给出局部代数证明和整体不等式。最终仍有有限例外，且不涉及从固定胶合直接换算次数的推理。

## 1　所用的像

采用 HEIGHT.md 和 INTEGERS.md 的算术条件。$`k=\mathbb Q(J)`$，$`[k:\mathbb Q]\le D`$。在 $`u\mid p`$ 处简记 $`k_0=k_u`$，$`K=K_w`$，$`E=e(K/\mathbb Q_p)`$。由 [IUT I 注记 3.1.5](https://www.kurims.kyoto-u.ac.jp/~motizuki/Inter-universal%20Teichmuller%20Theory%20I.pdf#page=65)，$`K/k_0`$ 为 Galois 扩张。令 $`\theta_j`$ 为该位的一个本原标号值。未选中时 $`\theta_j=1`$，选中时取 Tate 参数的 $`2\ell`$ 次根的 $`j^2`$ 次幂，允许乘 $`\mu_{2\ell}`$，$`a=\nu_p(\theta_j)=j^2q_u/(2\ell)`$。由 [IUT I 例 3.2(iv)](https://www.kurims.kyoto-u.ac.jp/~motizuki/Inter-universal%20Teichmuller%20Theory%20I.pdf#page=71) 以及 $`J`$ 在无穷尖点的反幂级数，$`\theta_j^{2\ell}\in k_0`$，所以 $`[k_0(\theta_j):\mathbb Q_p]\le2D\ell`$。这里反幂级数可由 $`1/j(q)=q+\cdots\in\mathbb Z[[q]]`$ 逐项反演，在正赋值处收敛。

对每个 $`p,j`$ 的位元组 $`(u_0,\ldots,u_j)`$，只要求同一全纯包按各个简单域分量包含以下像的投影
```math
 (\alpha_{u_0}\otimes\cdots\otimes\alpha_{u_j})
 (1\otimes\cdots\otimes1\otimes\theta_{j,u_j}).
 \tag{G}
```
$`\alpha_u`$ 来自 $`G_{K_w}`$ 的连续自同构，只用相应的加性作用。重复的位一律可用同一 $`\alpha_u`$。只在 $`p>\max(7,D+1)`$ 需要非恒等的选择。在每个无穷分量要求有绝对值为 1 的投影。体积按全纯包各域分量及各元组归一加权，如 HEIGHT.md 第 2 节。若需位置取并会另行写明。这里的 $`1`$ 是域的加性空间中的环元，对应于 $`\exp(2p)`$ 的主单位类经 $`(2p)^{-1}\log`$ 的像。

**对象和原文的对照。** 以下列出把原文具体读成 (G) 的依据，以便区分解释与数论证明。

1. 在第 1 柱固定一个 $`m`$。[III 命题 3.1(ii)、3.4(i)–(ii)](https://www.kurims.kyoto-u.ac.jp/~motizuki/Inter-universal%20Teichmuller%20Theory%20III.pdf#page=93) 先在单标号嵌入，其余位置张量上 1，再取在 packet 上的作用。[命题 3.5(ii)(a)(1)、(b)(1)、(c)](https://www.kurims.kyoto-u.ac.jp/~motizuki/Inter-universal%20Teichmuller%20Theory%20III.pdf#page=104) 包括未作额外 log 迭代的单位、无穷位和带分裂的坏位作用。[命题 3.7(ii)、(v) 和定义 3.8(i)](https://www.kurims.kyoto-u.ac.jp/~motizuki/Inter-universal%20Teichmuller%20Theory%20III.pdf#page=110) 允许直接用非实化对象，局部分式理想由已嵌入的元素生成。即使不确定按哪个整环延拓，生成元至少在自己生成的理想内。未选中位置采用零除子系数对应的单位理想。
2. [III 定理 3.11(i)(b)、(ii)](https://www.kurims.kyoto-u.ac.jp/~motizuki/Inter-universal%20Teichmuller%20Theory%20III.pdf#page=153) 将分裂幺半群作为实际子集且配以乘法作用，先给出未施加 (Ind1)、(Ind2) 的 Kummer 同构。取这个原生分支，与[作者对 Stp1–4 的解释](https://www.kurims.kyoto-u.ac.jp/~motizuki/Essential%20Logical%20Structure%20of%20Inter-universal%20Teichmuller%20Theory.pdf#page=148) 一致。[III 第 12 页](https://www.kurims.kyoto-u.ac.jp/~motizuki/Inter-universal%20Teichmuller%20Theory%20III.pdf#page=12) 具体说明 (Ind1) 包括标号置换及每个 prime-strip 自身的自同构。[II 例 1.8(i)](https://www.kurims.kyoto-u.ac.jp/~motizuki/Inter-universal%20Teichmuller%20Theory%20II.pdf#page=35)、[注记 1.9.2(iii)](https://www.kurims.kyoto-u.ac.jp/~motizuki/Inter-universal%20Teichmuller%20Theory%20II.pdf#page=46) 与 [III 注记 3.11.2(i)](https://www.kurims.kyoto-u.ac.jp/~motizuki/Inter-universal%20Teichmuller%20Theory%20III.pdf#page=167) 说明如何使用多同构中的代表。[Alien Copies §3.7(i)](https://www.kurims.kyoto-u.ac.jp/~motizuki/Alien%20Copies%2C%20Gaussians%2C%20and%20Inter-universal%20Teichmuller%20Theory.pdf#page=104) 也具体提到各局部群的自同构。在这种读法下固定标号取各局部代表，(Ind2) 取恒等，便有 (G)。乘法算子变成 $`\alpha m_\theta\alpha^{-1}`$，它对 $`\alpha1`$ 的作用是 $`\alpha(m_\theta 1)`$，不要求 $`\alpha`$ 保持域乘法。
3. [III 第 174–175 页](https://www.kurims.kyoto-u.ac.jp/~motizuki/Inter-universal%20Teichmuller%20Theory%20III.pdf#page=174) 先在该柱固定的目标空间内取并和包。对有限体积的候选整区域，若 $`B<Q<0`$，包含于该包就使其体积非正。这里的逐位自同构各保存对数格，在每个张量元组上线性作用的行列式是单位，故原区域的加权 Haar 体积仍为原来的值。没有把跨柱的 Θ-link 当成搬运底层集合的函数。原作者 [2018 年报告 (LVEx)](https://www.kurims.kyoto-u.ac.jp/~motizuki/Rpt2018.pdf#page=24) 中在代表空间上取轨道并的比喻支持这种解释。

这些原文依据较 INTEGERS.md 中全体整数张量的要求更直接。若对实际允许的分支另有相容性限制，须逐项对照 (G)。仅有实化对象的抽象同构类不能自动给出 (G)。以下单独列出对 (G) 的数学推论，使其不依赖对作者措辞的判断。

## 2　域内有 p 次单位根时的例外线

假设 $`p\ge7,\ \mu_p\subset K`$。记 $`d=[K:\mathbb Q_p]=Ef`$，此时 $`d\ge6`$ 且为偶数。用 LIFT.md 的记号 $`L=(2p)^{-1}\log O^\times`$，$`t`$ 为本原迹，$`z_i`$ 为 JW 生成元像。模 $`pL`$ 后，有唯一一条同时在 GALOIS.md 第 2 节的全部尾部剪切、交换、跨对剪切下不变的直线 $`Z`$，它由 $`z_0,z_1`$ 共同张成。确实，任一向量若有非零尾部，取一对相反的剪切，即不能张成不变线。若尾部为零但 $`z_2`$ 系数非零，跨对剪切便会产生尾部。余下的线被这些代换逐点固定。

设 $`k_1`$ 为 $`K/k_0`$ 中间域且 $`\mu_p\not\subset k_1`$。则 $`Z`$ 上的 $`\mathrm{Gal}(K/k_1)`$ 作用是非平凡的模 $`p`$ 圆分特征 $`\chi`$。以下论证不需要把 JW 基与某一 Hilbert 符号基直接认同。

令 $`V=K^\times/K^{\times p}`$，$`W`$ 为主单位像，$`T`$ 为主单位扭子的像。局部互反把 $`V`$ 识别为绝对群的模 $`p`$ 交换化，$`W`$ 为一个超平面，$`T`$ 为一条直线，$`W/T=L/pL`$。由[局部 Tate 对偶](https://webusers.imj-prg.fr/~pierre.colmez/tsinghua.pdf#page=99)，$`H^1(G_K,\mathbb F_p)=V^*`$ 上的杯积为值在一维 $`H^2(G_K,\mathbb F_p)`$ 中的非退化交替形式。对偶得到 $`V`$ 上的辛形式，所用群自同构均把它保持到标量，且保持 $`W,T`$。对域的 Galois 作用，$`H^2(G_K,\mu_p)`$ 由不变量映射可见作用平凡，故 $`V^*`$ 的形式乘 $`\chi^{-1}`$，$`V`$ 的形式乘 $`\chi`$，也可由 Hilbert 符号的域同构自然性直接得到。

令 $`R=W^\perp\subset W`$。$`V/W`$ 为平凡的赋值直线，所以 $`R`$ 担载 $`\chi`$。若 $`R\ne T`$，其在 $`W/T`$ 的像是上述剪切群的不变线，因而等于 $`Z`$。若 $`R=T`$，则 $`W/T`$ 有非退化的诱导辛形式，取 $`\bar t`$ 的辛对偶线。因所有自同构都保持 $`\bar t`$，这条线也在剪切群下不变，故等于 $`Z`$。由辛形式乘 $`\chi`$ 且迹不变，仍是 $`\chi`$ 作用。证毕。

## 3　原始数 1 在对数格中的深度

设 $`p>e(k_0/\mathbb Q_p)+1`$，先取 $`x=1`$。也可取任一非零 $`x\in k_1`$ 满足
```math
 e(k_1/\mathbb Q_p)<p-1,\qquad -1<\nu_p(x)\le0,\qquad
 k_0\subseteq k_1\subseteq K .
```
记 $`\delta=1+\nu_p(x)>1/(p-1)`$，则 $`x\in L`$，因为可以取 $`\exp(px)`$。令 $`h_x`$ 为 $`x\in p^{h_x}L`$ 的最大整数，$`w_x=p^{-h_x}x`$。若 $`h_x\ge1`$，存在主单位 $`u`$ 使 $`\log u=p^{1-h_x}x`$。此时一定有 $`\mu_p\subset K`$。否则对数在主单位上单射，Galois 不变性给出 $`u\in k_1`$。该域分歧指数小于 $`p-1`$，主单位对数有正赋值，与右边赋值不正矛盾。

现在 $`u^{p^{h_x}}=\exp(px)\zeta`$，其中 $`\zeta`$ 是 $`p`$ 幂单位根。若 $`\zeta=1`$，则
$`\nu_p(u-1)=\delta/p^{h_x}`$。这是因为当 $`(1+z)^p-1`$ 的赋值小于 $`p/(p-1)`$ 时，$`\nu_p(z)<1/(p-1)`$，其 $`p`$ 次项唯一最低。$`\delta`$ 的既约分子分母都小于 $`p`$，故 $`p^{h_x}\mid E`$。再用 $`\mu_p\subset K`$。若 $`\zeta`$ 的阶为 $`p^w>1`$，则 $`\nu_p(u-1)=1/(p^{w-1+h_x}(p-1))`$。两种情形都有
```math
 E\ge(p-1)p^{h_x}.
 \tag{1}
```
当 $`h_x=0`$ 且 $`E\ge p-1`$ 时式 (1) 也显然成立。若 $`\mu_p\subset K`$，本原向量 $`w_x`$ 模 $`pL`$ 非零，且由 $`\mathrm{Gal}(K/k_1)`$ 固定。因 $`\mu_p\not\subset k_1`$，第 2 节说明此向量不在 $`Z`$ 上。


## 4　同一个自同构对两个输入同时有效

设 $`p>\max(7,D+1)`$。记
```math
 g=\begin{cases}1-1/E&E\le p-2,\\ 1-4/(p-1)&E\ge p-1.\end{cases}
```
对 $`\theta=\theta_j`$，可以选择同一个 $`\alpha`$，使 $`\nu_p(\alpha 1)\le-g`$，且
```math
 \nu_p(\alpha\theta)\le
 \begin{cases}
 \lceil a\rceil-g & E\le p-2\ \text{或}\ p>2D\ell+1,\\
 a &\text{一般情形}.
 \end{cases}
 \tag{2}
```
若 $`\theta=1`$，当然始终有第一种界。以下分情况证明。这里 $`\alpha`$ 由局部群自同构给出，记号 $`\alpha 1`$ 不把它误认作域自同构。

### 4.1　$`E\le p-2`$

$`L=\pi^{1-E}O,\ pL=\pi O`$。若 $`E=1`$ 取恒等即可。否则 $`1,y=p^{-\lceil a\rceil}\theta`$ 均在 $`L`$ 且模 $`pL`$ 非零。设 $`H=\pi L/pL`$，余维为 $`f`$。$`\bar t`$ 在 $`H`$ 上满，因为 $`O\subseteq\pi L`$ 且 $`\operatorname{Tr}(O)=\mathbb Z_p`$。由 LIFT.md，迹稳定子在每个非零迹纤维上传递，亦在穿孔迹核上传递。对两个向量各自，均匀取稳定子元素，落入 $`H`$ 的概率至多 $`p^{-f}`$。故同一个变换可令两个像的赋值都达到 $`-g`$。这恰给出式 (2)。

### 4.2　$`E\ge p-1`$ 时的低赋值方向

在 $`L/pL`$ 中考察如下子空间，$`v=E\nu_p`$，
```math
 H_h=\operatorname{im}\{z\in L:v(2p z)>4p^h-hE\},\qquad h\ge0.
```
余维至少 $`4f-1`$。证明同 INTEGERS.md 第 2 节，因主单位深度 $`i=1,\ldots,4`$ 时 $`\min_b(p^b i-bE)\le ip^h-hE`$，超出阈值必须至少两项并列且首项抵消。并列只可能在一层，首项核至多一维，且主单位的 $`p`$ 次幂落在 $`U^5`$ 内。具体地对阈值 $`c`$，设 $`U_c=\{u:v(\log u)>c\}`$，余维是 $`\log_p[U^1:U_c(U^1)^p]\ge\log_p[U^1:U_c U^5]`$。

若 $`x`$ 如第 3 节，将 $`w_x`$ 送到 $`H_{h_x}`$ 之外即得
```math
 \nu_p(\alpha x)\le-1+4p^{h_x}/E\le-g .
```
在 $`p>2D\ell+1`$ 时 $`x=1,y=p^{-\lceil a\rceil}\theta`$ 均满足第 3 节的条件。一般情形 $`x=1`$ 仍满足。

### 4.3　$`\mu_p\not\subset K`$

由 LIFT.md，非零向量的轨道大小至少为 $`p^{d-1}-1`$。上述各坏子空间至多含 $`p^{d-3}`$ 个元素，故能同时避开两个。对不满足第 3 节条件的 $`\theta`$，另取 $`h`$ 最大使 $`\theta\in p^h L`$，写 $`w=p^{-h}\theta`$。设 $`c_0=\min v(\log U^1\setminus\{0\})`$，这里记号表示取对数像中的非零元素。依 LOCAL.md 第 1–2 节，因无 $`\mu_p`$，$`c_0=\min_b(p^b-bE)`$，且 $`i=1,\ldots,4`$ 时
```math
 \min_b(p^b i-bE)\le\min_b(p^{b+1}-bE)=c_0+E.
```
末等式用 $`E\ge p-1`$。故把上一段的阈值改为 $`c_0+E`$ 后，余维仍至少 3。若 $`v(2p w)\ge c_0+E`$，则把 $`w`$ 送到这一子空间外即足以保证 $`\nu_p(\alpha w)\le\nu_p(w)`$。若 $`v(2p w)< c_0+E`$，改用 $`v(2p w)`$ 本身作阈值。因 $`v(2p\cdot p L)\ge c_0+E`$，该子空间不含 $`\bar w`$。它与非零迹仿射超平面的交或者为空，或者占比至多 $`1/p`$。若 $`\bar w`$ 在穿孔迹核中，则交集比例至多 $`(p^{d-2}-1)/(p^{d-1}-1)<1/p`$。这与 $`1`$ 的坏事件同时可避，故总能保证 $`\nu_p(\alpha\theta)\le a`$。

### 4.4　$`\mu_p\subset K`$

只用 GALOIS.md 第 2 节给出的实际剪切，以下均按其在整格上的作用。先使 $`w_1`$ 的尾部模 $`p`$ 非零。如第 3 节所证它不在例外线上，故若尾部为零则 $`z_2`$ 系数非零。用一次跨对剪切即可令尾部非零。尾部上的这些变换对非零向量传递。确实，每个对内用两个剪切生成 $`\mathrm{SL}_2`$，可把非零对坐标化成 $`(0,1)`$。若两个对都非零，把第一个化成 $`(0,1)`$，第二个化成 $`(c,0)`$，用跨对剪切的适当次幂把第二个消去。最后一对可移到任意指定处，已知的交换也可用类似的剪切产生其对非零向量的效果。于是可选尾部变换让 $`w_1`$ 避开 $`H_{h_1}`$，因为非零尾部轨道至少有 $`p^{d-2}-1`$ 个元素。完全同理，若 $`p>2D\ell+1`$，可另选一串剪切使 $`w_y`$ 避开 $`H_{h_y}`$。

还需同一个变换满足两项。取上述两串剪切相连，将每次剪切替换为带独立参数 $`s_i`$ 的整数次幂。在格上每步是 $`1+s_i N_i`$，$`N_i^2=0`$，故对每个输入，结果是 $`K`$ 系数且各变量次数至多一的多项式。只保留第一串可使 $`1`$ 达标，只保留第二串可使 $`y`$ 达标。若 $`p\le2D\ell+1`$，第二项直接用 $`\theta`$，且把参数全置零已经达到 $`a`$。将两个结果分别除以各自系数的最低赋值精度，即除以 $`\pi`$ 的相应整数幂，约化后为非零多项式。其积的每个变量次数至多二，小于 $`p`$，故在 $`\mathbb F_p`$ 的网格上某处非零。取这些参数的整数提升，两个结果同时达到各自的系数最低赋值。第二项即使在一般情形也可做到 $`\nu_p(\alpha\theta)\le a`$。证毕。

## 5　高度结论

令 $`g_u`$ 由第 4 节定义，小素数 $`p\le\max(7,D+1)`$ 令 $`g_u=0`$。写 $`\Gamma_1=\sum n_u g_u\log p`$，沿用 INTEGERS.md 的 $`A,A',C,Q_*,Q`$。各简单域分量上，纯张量的赋值都是各因子赋值之和，故可以直接代入式 (2)。

**固定 $`D,\ell`$。** 在 $`p>24AD\ell+1`$，若 $`E\le p-2`$，用第 4.1 节代替 INTEGERS.md 第 3 节的普通整数轨道即可。若 $`E\ge p-1`$，则 $`4A/(p-1)\le q_u/(6\ell)`$ 在选中位成立。因 $`p>2D\ell+1`$，仍可控制取整。其他位用 $`4/(p-1)\le1/(6D\ell)`$。小素数仅用恒等作用，保留 $`\theta`$ 的真实极点幂，所漏的截断计数与判别式项总共只依赖 $`D,\ell`$。因此在 (G) 及 [OpenAI 截断高度定理 A](https://github.com/openai/math/blob/main/preprints/Vojtas-conjecture-and-strong-Bombieri-Lang-December-11-2026/build/main.tex#L214-L274) 下，INTEGERS.md 式 (4) 原样成立。取其中的 $`\varepsilon=1/(6\ell A')`$，有
```math
 \boxed{B-Q\ge h(J)/(6\ell)-O_{D,\ell}(1).}
 \tag{3}
```
所以给定模域的次数上界及 $`\ell`$，至多有限多个不同的 $`J`$ 违反所求比较。此处不需位置取并。

**允许 $`\ell`$ 变化，另假设 (G) 的每个位置都可进入同一个包。** 在 $`p>\max(7,D+1)`$ 的每个选中位，有 $`g_u\ge1/2`$，因为 $`E\ge\ell`$。选元组中 $`q_u`$ 最小的位置作用 $`\theta`$。用式 (2) 的一般估计，所损失的 $`g_u\le1`$ 只会在整元组都选中时发生。此事件概率至多为一个位置选中的概率。因此按 CONJUGATES.md 第 4 节的 $`R_*`$ 及同节估计有
```math
 B\ge (A-2)\Gamma_1-C R_*-O_D(h/\ell^2).
 \tag{4}
```
小素数上的 $`g_u=0`$，直接用恒等，故无额外损失。若 $`\ell\to\infty`$，由 $`\mu_\ell\subset K_w`$ 得 $`\Gamma_1\ge\frac12\log\ell`$。

令 $`F_2=\mathbb Q(x),\ j(x)=J`$，$`[F_2:\mathbb Q]\le6D`$。对任意固定 $`0<\epsilon<1`$，
```math
 (1-\epsilon)\big(d(F_2)+N_{F_2}(x)\big)
 \le\Gamma_1+\frac h{6\ell}+O_{D,\epsilon}(1).
 \tag{5}
```
确实，可去掉 $`p\le\max(6D+1,1+4/\epsilon,7)`$。在 $`E\ge p-1`$ 处直接有 $`g_u\ge1-\epsilon`$。在 $`E\le p-2`$ 处，若 $`v\mid u`$ 不接触三标记，则 $`g_u\ge1-1/e_v`$。若接触，则 $`E(-\nu_p J)\ge6\ell`$，故 $`1\le g_u+(-\nu_p J)/(6\ell)`$。所有小素数的实际不同理想指数及截断计数贡献有统一界。

于是，若 $`F_2`$ 有自同构将 $`J`$ 送到不同共轭，给定 $`D`$ 后违反比较的 $`(J,\ell)`$ 至多有限多。证明为若存在无穷多，依式 (3) 可取 $`\ell\to\infty`$。式 (4) 强迫 $`h\to\infty,\ \Gamma_1\le R_*/6+O_D(h/\ell)`$。对式 (5) 先对每个固定 $`\epsilon`$ 取极限上界，再令 $`\epsilon\downarrow0`$，得 $`d(F_2)+N_{F_2}(x)\le R_*/6+o(h)`$，与 CONJUGATES.md 式 (1) 矛盾。这里额外的位置条件不可随意删去。对有理 $`J`$ 不存在上述共轭。

两种结论都以规定的输出解释和相关高度定理为前提。没有给出例外集的有效上界，未由此证明原推论对所有初始数据成立。


## 6　加强选中位估计，去掉对 $`\ell`$ 的大小限制

本节在 $`p>\max(7,e_u+1)`$ 的选中位证明，其中 $`e_u=e(k_0/\mathbb Q_p)`$。若 $`p\le D+1`$，本节也要求 (G) 可使用这些自同构。具体的断言是
```math
 B_{p,u}\quad\text{的局部下界系数可取}\quad
 A'-q_u/(6\ell)-Cq_u .
 \tag{6}
```
这里先固定末位置的规则。$`B_{p,u}`$ 表示按元组求和后把每个普通因子的贡献按其所在位归账，末因子也按其所在位归账。所有局部系数最后还要乘 $`n_u\log p`$。以下选择保证同一位作为末因子和普通因子重复出现时仍可同时达到这些系数。只允许 (G) 即可。减去 $`Q`$ 时另加 $`q_u/(2\ell)`$。

**辅助观察。** 当 $`\mu_p\subset K`$ 且 $`p\nmid E`$，有 $`q=p`$（这里 $`q`$ 仅在本段按 JW 记号使用）。在 [JW 定理 2、§1.4(a)](https://epub.uni-regensburg.de/26689/1/jannsen17.pdf#page=5) 的提升中可取 $`\beta(\sigma)=(1+p)^{-1}`$、$`\beta(\tau^i)=1`$。于是主单位交换化关系为 $`p z_0+p z_1=0`$，本原化后 $`z_1`$ 模 $`p`$ 生成 $`Z`$。对每个模 $`p`$ 非例外向量，第 4.4 节直接使用的整剪切的轨道张成含全部尾部，从 $`z_4`$ 与跨对剪切取差又得到 $`z_1`$。更精确地，上述向量都来自轨道差的张成，故张满 $`\ker\bar t`$。可直接从两对内剪切和尾部交换取差验证。$`d\ge6`$ 保证所需各对存在。对 $`\mu_p\not\subset K`$ 的任一非零向量则由 LIFT.md 已知类似张成。

**情形一，$`E\le p-2`$。** 已由第 4.1 节与 INTEGERS.md 式 (3) 证明。这里选中位的 $`q_u`$ 是归一化的原 Tate 参数阶，$`E q_u/(2\ell)=M_0`$ 与 $`\ell`$ 互素，故余数不为零。

**情形二，$`E=p-1`$。** 若 $`\mu_p\not\subset K`$，则 $`L=\pi^{1-E}O`$，第 4.1 节证明仍适用。若 $`\mu_p\subset K`$，记 $`b_j=j^2 M_0\bmod E`$，$`1\le b_j<E`$。$`K`$ 是 $`\mathbb Q_p(\mu_p)`$ 的无分歧扩张，故 $`K/\mathbb Q_p`$ 正规，绝对惯性在 $`\pi=\zeta_p-1`$ 的第 1 层上按满射的圆分特征作用。此时 $`pL\subseteq\mathfrak m`$，$`L`$ 包含 $`\mathfrak m^{2-E}`$。若 $`b_j>1`$，向量 $`y=p^{-\lceil a\rceil}\theta`$ 在 $`L`$ 中本原且赋值 $`v(y)=b_j-E<0`$。若其像在 $`Z`$，由第 2 节对 $`\mathbb Q_p`$ 的适用性，其首项特征必须是 $`\chi`$，即 $`b_j-E\equiv1\bmod E`$，矛盾。$`1`$ 也非例外。

取 $`c=1`$ 当 $`f>1`$，取 $`c=2`$ 当 $`f=1`$，则 $`L`$ 的最低赋值为 $`c-E`$。在 $`L/pL`$ 中，要求 $`v(2p z)>c`$ 的坏子空间是含 $`O`$ 的真子空间。因 $`\operatorname{Tr}(O)=\mathbb Z_p`$，它不含整个 $`\ker\bar t`$。由辅助观察及第 4.4 节的参数取值法，$`1`$ 与 $`y`$ 可同时送到最低赋值。若 $`b_j=1`$，第一个向量仍可送到最低赋值，第二个只要求 $`\nu_p(\alpha\theta)\le a`$，将所有参数取零即可单独达到，故也能同时达到。这时 $`f>1`$，因为 $`f=1`$ 会有 $`3\mid E,\ 3\mid M_0`$。且 $`a=\lceil a\rceil-(1-1/E)`$，正是所需界。于是 $`f>1`$ 用 INTEGERS.md 第 3 节原估计。$`f=1`$ 用其第 7 节的三倍余数估计。

**情形三，$`E>p-1,\ p\nmid E`$。** 第 3 节推出 $`h_1=0`$。$`\log U^1`$ 有非正赋值的元素，因为 $`g(1)\le p-E\le0`$，且无并列。故 $`v(2p z)>0`$ 的子空间在 $`L/pL`$ 中为真，含 $`O`$。 $`g(1)`$ 是 $`M=\log U^1`$ 的最低赋值，故 $`pM`$ 的最低赋值为 $`g(1)+E`$，严格较大，最低赋值元素不能投影到这个子空间。由 $`\operatorname{Tr}(O)=\mathbb Z_p`$ 及辅助观察，可以选 $`\alpha`$ 使 $`\nu_p(\alpha 1)\le-1`$。同时保持 $`\nu_p(\alpha\theta)\le a`$，有单位根时用第 4.4 节的多项式法，无单位根时用第 4.3 节最后的概率论证（第一个坏子空间不含 $`1`$ 的整个轨道，占比至多 $`1/p`$）。前 $`j`$ 个普通因子在平均后给 $`A'`$，足够得到式 (6)。

**情形四，$`p\mid E`$。** 写 $`h=h_1`$。若 $`h=0`$，则 $`E\ge p\ell`$。若 $`h>0`$，则
```math
 E\ge\ell(p-1)p^h .
 \tag{7}
```
当 $`\ell\nmid p-1`$ 时，由第 3 节实际证明的 $`(p-1)p^h\mid E`$ 与 $`\ell\mid E`$ 立即推出。若 $`\ell\mid p-1`$，令 $`F_0`$ 是原数域 $`F`$ 的相应完备域。由有理 3 阶扭点，乘法约化在 $`F_0`$ 上分裂（否则在无分歧二次扭曲前的 Tate 表示含一个由非平凡二次特征给出的商，与模 3 平凡矛盾）。$`\mu_\ell\subset\mathbb Q_p`$，原 Tate 阶素于 $`\ell`$，故 $`K/F_0`$ 为全分歧循环 $`\ell`$ 次扩张，由添加一个 $`\ell`$ 次 Tate 参量根得到。对第 3 节的主单位 $`u`$，取 $`v=(N_{K/F_0}u)^{1/\ell}\in U^1(F_0)`$，因 $`\ell`$ 素于 $`p`$，取根成立且唯一。$`\log u=p^{1-h}`$ 由 $`H=\mathrm{Gal}(K/F_0)`$ 固定，所以 $`\log v=\log u`$。又 $`F_0/k_0`$ 正规，将第 3 节的分歧论证用于 $`F_0`$，再乘 $`\ell`$ 即得式 (7)。

在第 4.2 节用 $`H_{h+1}`$，其余维至少 3。若 $`h=0`$，$`4p<E`$。若 $`h>0`$，因 $`\ell\ge5,\ p\ge11`$ 有 $`4p^{h+1}<E`$。所以可以使 $`\nu_p(\alpha1)\le-1`$，仍可同时保持 $`\nu_p(\alpha\theta)\le a`$。这完成全部情况。

**结果。** 对未选中位，若 $`E\le p-2`$，照旧可用 $`1-1/E`$。若 $`E\ge p`$ 且 $`p\nmid E`$，也可用情形三的 1。若 $`E=p-1`$，原生向量 1 同样达到对数壳最低赋值。未选中且 $`p\mid E`$ 的情况见下一节。这使式 (3) 的有限例外结论进一步接近不截断的逐位不等式，但仍不是有效排除例外。


## 7　未选中位及统一误差

仍设 $`p>\max(7,e_u+1)`$，允许 (G)。未选中处写 $`g_1=-\min_\alpha\nu_p(\alpha 1)`$。对所有这些素数，
```math
 A g_1\ \ge\ A'\left(b_u-t_0/3-t_1/2-t_\infty/(6\ell)\right).
 \tag{8}
```
下面的论证也处理任意大的上层野分歧。

记 $`H(c)`$ 为第 4.2 节阈值换成 $`c`$ 后的子空间。对 $`\mu_p\not\subset K`$，$`h_1=0`$。若 $`E\le p-2`$ 已知 $`g_1=1-1/E`$。若 $`p\nmid E,\ E\ge p-1`$，第 6 节亦给出 $`g_1\ge1-1/E`$。当 $`p\mid E`$，若 $`E\ge2p`$，前两层 $`i=1,2`$ 都有 $`g(i)\le0`$，且主项无核，所以 $`H(0)`$ 的余维至少 2。$`E=p`$ 且 $`f\ge2`$ 时第 1 层也够。这些情形可取 $`g_1\ge1`$。$`E=p,f=1`$ 时改用 $`H(2)`$，得 $`g_1\ge1-2/p`$。这里 $`f=1`$ 及 $`\mu_{6\ell}\subset K`$ 蕴含 $`p=\ell`$ 或 $`6\ell\mid p-1`$，从而 $`p\ge2A`$，即 $`A g_1\ge A'`$。

若 $`\mu_p\subset K`$，由第 3 节，写 $`E=(p-1)p^h m_0,\ h=h_1`$，其中 $`m_0`$ 是正整数。可令 JW 提升使第 6 节的轨道差张成结论对野分歧仍适用。确实，仍有 $`\chi|_I=1`$，取 $`\beta(\tau^i)=1`$。若 $`\chi(\sigma)=1\bmod p^s`$，取 $`g=1+p^s`$，否则 $`v_p(g-1)<s`$。交换化后 $`(g-1)z_0+p^s z_1=0`$，故本原化后 $`z_1`$ 在剩下的直和因子上始终为本原向量。于是对 $`w_1=p^{-h}1`$，轨道的张成至少包含 $`\ker\bar t`$。若 $`p\nmid m_0 f`$，则 $`\operatorname{Tr}(w_1)=(p-1)m_0 f`$ 为单位，轨道模 $`p`$ 张满。以下用 $`p\nmid m_0 f`$ 时 $`H(c)`$ 为真即可，其余时候保证余维至少 2。

- 若 $`m_0\ge2`$，取 $`c=-hE`$。第 1 层有 $`g(1)\le p^{h+1}-(h+1)E<c`$。若 $`p\mid m_0`$，同一估计对前四层均成立，故余维至少 3。若 $`p\nmid m_0`$，第 1 层没有并列，余维至少 $`f`$。从而 $`g_1\ge1`$。
- 若 $`m_0=1,\ f\ge2`$，取 $`c=p^h-hE`$。第 1 层可能相消，余维仍至少 $`f-1`$。$`f=2`$ 时迹为单位。因此 $`g_1\ge1-1/(p-1)`$。若 $`m_0=f=1`$，再用第 2 层，取 $`c=2p^h-hE`$，余维至少 1，得 $`g_1\ge1-2/(p-1)`$。此时 $`p=\ell`$ 或 $`6\ell\mid p-1`$，故 $`p-1\ge2A`$。

$`g_1\ge1-1/E`$ 时直接用 HEIGHT.md 第 4 节。只剩 $`m_0=1,\ f\ge2`$ 及 $`g_1\ge1-1/(p-1)`$ 这一较弱的保证。若 $`p=\ell`$，已有 $`p-1\ge A`$。若 $`p\ne\ell`$，因 $`e_u<p-1`$ 且 $`p\nmid6\ell`$，有 $`e_u\mid p-1`$，且 $`Et_0/3,Et_1/2,Et_\infty/(6\ell)`$ 中的正项除去因子 $`p^h`$ 后仍为正整数。故不接触时 $`1/e_u`$，接触时相应的扣除项，均至少是 $`1/(p-1)`$。证毕。

结合第 6 节，固定次数上界 $`D`$ 时只须排除 $`p\le\max(7,D+1)`$，式 (3) 可统一写成
```math
 B-Q\ge C(1-1/\ell)(h(J)-Q_*)+\frac{Q_*}{3\ell}
      -A'\varepsilon h(J)-A\,C_{D,\varepsilon}.
 \tag{9}
```
右侧的常数不随 $`\ell`$ 变。原因是在选中位可用更强的 (6)，其 $`A'`$ 项不必再扣 $`A't_\infty/(6\ell)`$，因而全局只对未选中的极点扣除。小素数处使用恒等作用，保留真实的极点贡献，丢弃的计数和判别式有逐 $`D`$ 上界。式 (9) 不给随 $`\ell`$ 缩小的 $`\varepsilon`$ 以一致的常数。它给出一个额外的无位置假设的结论：对任意固定 $`D`$，若有 $`B<Q`$ 且 $`\ell\to\infty`$ 的序列，则 $`h(J)\to\infty`$ 且 $`Q_*/h(J)\to1`$。前者由 $`p=\ell`$ 处全未选中、式 (2) 与其余位置的恒等选择给出 $`B\ge(A/2)\log\ell-CQ_*`$ 得到，后者在式 (9) 先固定 $`\varepsilon`$ 除以 $`Ah(J)`$，然后令 $`\varepsilon\downarrow0`$。


## 8　各标号也可共享一次选择

第 6、7 节的局部下界可以在每一位只选一个 $`\alpha`$，让所有 $`1\le j\le m`$ 和全部重复位置同时达到。这比取并后逐项下界所需更强。以下仍设 $`p>\max(7,e_u+1)`$。未选中位只有一个输入 1，以下只看选中位。

**小标号数。** 若 $`E\le p-1`$ 或 $`\ell\mid p-1`$，则 $`m+1<p`$。在 $`E\le p-2`$ 或 $`E=p-1`$ 且无 $`\mu_p`$ 的情形，第 4.1 节的坏概率对每个输入至多为 $`1/p`$。$`E>p-1`$ 且无 $`\mu_p`$ 时，对 $`1`$ 用第 6 节的 $`H(0)`$，对 $`\theta_j`$ 用第 4.3 节各自的子空间。每个轨道都不包含于相应的坏子空间，仿射迹纤维和穿孔迹核上的坏比例均至多 $`1/p`$。有 $`\mu_p`$ 时，选择使 $`z_1`$ 本原的呈示。逐输入已有满足条件的剪切串，取第 4.4 节中的乘积多项式，逐变量次数至多 $`m+1<p`$，一次取值即可。

**一般情形。** 余下 $`E>p-1`$ 且 $`\ell\nmid p-1`$。由 $`\mu_\ell\subset K`$ 得 $`f\ge2`$ 及 $`m\le(p^f-1)/2`$。令 $`h^{(j)}`$ 为 $`\theta_j\in p^{h^{(j)}}L`$ 的最大整数，$`w^{(j)}=p^{-h^{(j)}}\theta_j`$。另外写 $`w^{(0)}=p^{-h^{(0)}}1`$，此处 $`h^{(0)}`$ 是第 6 节的 $`h_1`$，即数 1 的深度。

若 $`\mu_p\subset K`$，所有 $`\bar w^{(j)}`$ 都在 $`Z`$ 外。对 1 用第 3 节。对 $`\theta_j`$，取 $`K/F_0`$ 的 $`\ell`$ 阶惯性生成元 $`\tau`$。由 Tate 公式，$`\tau`$ 在 $`\theta_j`$ 上按非平凡 $`\ell`$ 次单位根作用，故 $`\sum_{i=0}^{\ell-1}\tau^i w^{(j)}=0`$。而 $`\tau`$ 在 $`Z`$ 上按 $`\chi`$ 作用，因 $`\ell\nmid p-1`$ 此特征在 $`\tau`$ 上为 1，故此和在 $`Z`$ 上将是非零的 $`\ell\bar w^{(j)}`$。这就排除了 $`Z`$。

在有 $`\mu_p`$ 的情形，模 $`p`$ 剪切群在非零迹的一个固定纤维上传递，也在 $`\ker\bar t\setminus Z`$ 上传递。确实，非零 $`z_2`$ 坐标下，可用跨对剪切和尾部换基加上任意尾部，再以 $`z_2\mapsto z_2+z_1`$ 改变 $`z_1`$ 坐标。若 $`z_2`$ 坐标为零，则非零尾部互相可达，将尾部先换到 $`z_4`$，用跨对剪切仅改变 $`z_1`$。无 $`\mu_p`$ 时直接用本原迹稳定子。于是对余维 $`r`$ 的子空间，每个输入的坏比例至多
```math
 p^{1-r}/(1-p^{2-d}).
```
若已知该轨道不包含于子空间，还可用 $`1/(p(1-p^{2-d}))`$。对 $`w^{(0)}`$ 可以用后者。

令 $`c_j=v(2p w^{(j)})`$，$`G_i=\min_{b\ge0}(p^b i-bE)`$。若 $`c_j\ge G_2`$，取 $`H(G_2)`$，余维至少 $`2f-1`$，由前两层的主单位计数即得。避免它可使 $`\nu_p(\alpha\theta_j)\le a_j`$。若 $`c_j<G_2`$，因 $`G_2\le G_1+E`$，模 $`pL`$ 不会掩盖这个首项，$`H(c_j)`$ 不含 $`\bar w^{(j)}`$。

最后，$`c_j<G_2`$ 的标号至多两个。所有 $`c_j`$ 模 $`E`$ 两两不同，由平方余数性质得出。对数来自 $`U^1`$，深度至少二的输入给出至少 $`G_2`$。首层未相消时只有 $`G_1`$ 这一个可能。若有相消，首层的核至多一维，两个相消的单位可取素于 $`p`$ 的幂后相除，使商在 $`U^2`$ 中。若原两个对数赋值不同且均小于 $`G_2`$，则商的对数赋值仍小于 $`G_2`$，矛盾。因而至多有一个相消的标号。全部输入的坏比例之和至多
```math
 \frac{3/p+m p^{2-2f}}{1-p^{2-d}}
 \ \le\ \frac{3/p+1/2}{1-p^{2-d}}<1 .
```
取一个避开全部坏事件的元素即证。同步选择这一结论不要求自同构保持所有域运算。

## 9　相对次数版本

取 $`F_0\subseteq k,\ [k:F_0]\le b`$，这里 $`F_0`$ 指一个数域。仍以 HEIGHT.md 第 6 节的相对截断估计为前提。第 6–8 节足以把 INTEGERS.md 式 (6) 推广到条件 (G)，并允许上述同步选择。只需对 $`p>\max(7,e_u+1)`$ 使用自同构，对其余位用恒等以保留 $`\theta_j`$ 的实际阶。所损失的计数项中，$`p\le\max(7,b+1)`$ 贡献 $`O_b(A)`$。其余被略去的位所对应的 $`F_0`$ 素位必分歧，每位损失至多 $`A'`$（未乘权重和 $`\log p`$），总损失至多 $`2A'd(F_0)`$。这两项可吸收到同一个相对误差中。

定次数、定 $`\ell`$ 的式 (3) 中，若使用原 [定理 A 的可计算版本](https://github.com/openai/math/blob/main/preprints/Vojtas-conjecture-and-strong-Bombieri-Lang-December-11-2026/build/main.tex#L239-L274)，可以原则上计算出例外高度上界。射影直线的例外闭集有限，用消去多项式的系数和界定根高即可。本文没有实际求出可供枚举的数值上界，也没有消去例外。
