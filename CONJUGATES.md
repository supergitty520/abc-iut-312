# 共同极点与两个共轭参数的截断高度

这篇笔记给出一条用 OpenAI 的高维截断高度定理得到的严格改进。第一节的命题独立于 IUT 的语义。最后一节说明在允许所有位置先取并、含完整原始对数壳的体积定义中，它如何把“固定 $\ell$”放宽为“任意 $\ell$”。这次推导仅经内部审读，未作机器形式化。

## 1　共同极点强迫截断高度留有余量

令
$$
 j(t)=256\,\frac{(t^2-t+1)^3}{t^2(t-1)^2},
 \qquad D_0=[0]+[1]+[\infty].
$$
对 $x,y\in\overline{\mathbb Q}\setminus\{0,1\}$，设 $y$ 为 $x$ 的共轭，$J=j(x)\ne J'=j(y)$。记 $L=\mathbb Q(x,y)$，$h=h(J)=h(J')$。以绝对对数高度定义
$$
 R(x,y)=2h-h([1:J:J']).
$$
它等于在同一个数域中逐处取 $\log^+|J|_v$ 和 $\log^+|J'|_v$ 较小值的加权和，故 $0\le R\le h$。以 $N_L(x)$ 记 $x$ 接触 $D_0$ 的截断计数，归一为每个素点只计一次 $\log\#\kappa(v)/[L:\mathbb Q]$。写 $d(L)=\log|\operatorname{Disc}(L)|/[L:\mathbb Q]$。

**命题。** 以 [OpenAI《Vojta's conjecture and strong Bombieri–Lang》Theorem A](https://github.com/openai/math/blob/main/preprints/Vojtas-conjecture-and-strong-Bombieri-Lang-December-11-2026/build/main.tex#L214-L274) 为前提，给定正整数 $D$，存在 $\eta_D>0$ 和 $C_D$ 使得对所有这样的二元组，只要 $[L:\mathbb Q]\le D$，就有
$$
 \boxed{d(L)+N_L(x)\ \ge\ \tfrac16 R(x,y)+\eta_D h-C_D .}\tag{1}
$$
相比只对单个 $x$ 用三标记不等式，这在 $J,J'$ 的极点高度几乎全重合时给出严格的正比例增益。$J\ne J'$ 不能去掉。所用 $D$ 只管两个参数，不含 $\ell$ 扭点扩张的次数。

## 2　从曲面降到曲线

若 (1) 不成立，对每个整数 $n$ 可取反例于 $\eta_D=1/n,C_D=n$。因左边非负，得到一列 $h\to\infty$ 且
$$
 d(L)+N_L(x)\le R/6+o(h).
$$
按 [OpenAI 三标记推论](https://github.com/openai/math/blob/main/preprints/Vojtas-conjecture-and-strong-Bombieri-Lang-December-11-2026/build/main.tex#L281-L318)，同一列有 $d(L)+N_L(x)\ge h(x)-o(h)=h/6-o(h)$。这里及下文的 $o(h)$ 是先对每个固定正容差应用定理，再取极限得到的，不要求统一控制容差趋零时的常数。因此
$$
 R=h-o(h),\qquad d(L)+N_L(x)=h/6+o(h).
 \tag{2}
$$

考虑 $\mathbb P^1\times\mathbb P^1$ 上两组坐标边界的并 $D_2=\operatorname{pr}_1^*D_0+\operatorname{pr}_2^*D_0$。它为简单正规交叉，$K+D_2$ 对应 $\mathcal O(1,1)$。记 $N_L(x,y)$ 为这个并的截断计数。原文第 227 行的关键约定是，**在交点也只计一次**。在 $p\ne2$ 处，$y$ 接触标记当且仅当 $J'$ 有极点。若仅 $y$ 接触而 $x$ 不接触，则 $J'$ 正的极点阶至少为 2，因为 $(j)_\infty=2D_0$ 且 $p\ne2$。该处计数可用 $\log^+|J'|_v-\min(\log^+|J|_v,\log^+|J'|_v)$ 的一半覆盖。所以
$$
 N_L(x,y)\le N_L(x)+(h-R)/2+\log2.
 \tag{3}
$$
若点在曲面的例外集外，以 $\mathcal O(1,1)$ 作大线丛并取容差 $1/4$，定理 A 给出
$$
 \tfrac34(h(x)+h(y))\le d(L)+N_L(x,y)+O_D(1).
$$
左边为 $h/4+O(1)$，右边至多 $h/6+o(h)$，矛盾。因而可以取子列，落在一条固定的几何不可约曲线上，且两个坐标都非常数。曲线在某个固定数域 $E$ 上定义。剔除有限多个点，取正规化 $C$，写两坐标为 $f,g:C\to\mathbb P^1$，令
$$
 \Delta=(f^{-1}D_0\cup g^{-1}D_0)_{\rm red}.
$$
正规化上的点 $P$ 可在 $EL$ 上取到，因为在光滑开集上正规化是同构。扩大到这个数域不影响上述上界的首项。事实上 $d(EL)\le d(L)+O_E(1)$，可用固定生成元的整系数多项式的非零判别式界定相对不同理想。接触计数经扩域不会增大，因为每个原素点处 $\sum f_{w/v}\le[EL:L]$。在有限个固定素数外，约化后 $\Delta$ 的支撑等于两组边界的逆像并，这可把给定有限态射和相应除子延拓到整数环的一个开集后验证。固定素数贡献至多常数。故
$$
 d(EL)+N_{EL}(\Delta,P)\le h/6+o(h).
 \tag{4}
$$

在 $C$ 上，固定除子的高度之比，当分母为正次数除子的高度且趋于无穷时，趋于次数之比。可用 [Weil 高度的基本性质](https://www.math.brown.edu/dabramov/MA/s1516/254/MA254-Heights-varieties.pdf#page=4)，或用次数为正的有理除子为 ample 对两个方向作有理数逼近。因 $h(f(P)),h(g(P))$ 均为 $h/6+O(1)$，得 $\deg f=\deg g=\delta$。在曲线上再应用定理 A，取 $f^*\mathcal O(1)$ 为大线丛，例外集仅含有限多个点。由 (4) 令容差趋零得
$$
 2g(C)-2+\#\Delta\le\delta .
$$
对任一映射 $f$，对数 Riemann–Hurwitz 公式给
$$
 2g(C)-2+\#\Delta=\delta+
 \sum_{P\notin f^{-1}D_0}(e_f(P)-1)+
 \#(\Delta\setminus f^{-1}D_0).
$$
故右侧两个非负项全为零。$g$ 亦然。即两映射都只在三标记上方分歧，且标记的原像支撑相同。

还需原像的**重数**一致。令 $A=(j(f))_\infty$、$B=(j(g))_\infty$，均为次数 $6\delta$ 的极点除子。映射
$$
 P\longmapsto [1:j(f(P)):j(g(P))]
$$
拉回的超平面线丛对应逐点最大除子 $\max(A,B)$。因为用此除子清局部极点后，每处至少有一个坐标非零。由 (2) 其高度为 $2h-R=h+o(h)$，与第一函数的高度相比，次数也只能是 $6\delta$。于是 $A=B$，而 $(j)_\infty=2D_0$，故
$$
 f^*D_0=g^*D_0 .
$$

## 3　相同的带重数尖点决定同一个 $j$

**引理。** 复数上光滑连通射影曲线 $C$ 的两个非常数映射 $f,g:C\to\mathbb P^1$ 若都在三标记以外无分歧，且 $f^*D_0=g^*D_0$，则 $g$ 是 $f$ 后接置换三个标记的 Möbius 变换，因而 $j(f)=j(g)$。

考察三次微分
$$
 \omega_f=\frac{(df)^3}{f^2(f-1)^2}.
$$
在每个标记上方分歧指数为 $e$ 的点，阶数均为 $e-3$。在其他点无零极。$\omega_g$ 亦然，因此两者之比为非零常数。

取同时添加 $z^3=f(f-1)$ 与 $w^3=g(g-1)$ 所得函数域的光滑射影曲线 $C'$，只需一个连通分支。得到至椭圆曲线 $E_0:Z^3=X(X-1)$ 的两个非常数映射 $F,G$，以无穷远点为原点。该曲线的亏格由三重覆盖的三个全分歧点立即得到。$dX/Z^2$ 是无零全纯微分。两个拉回的三次方比例为常数，故拉回自身比例也为常数。令 $\sigma(X,Z)=(X,\zeta_3 Z)$，则 $T=\ker(1-\sigma)$ 恰为三个分歧点，$F^{-1}T=G^{-1}T$。置 $U=(1-\sigma)F$，$V=(1-\sigma)G$，得
$$
 U^{-1}(0)=V^{-1}(0),\qquad dV=c\,dU,\quad c\ne0,
$$
其中用复环面 $E_0=\mathbb C/\Lambda$ 上的不变微分记写。

对任意周期 $\lambda\in\Lambda$，取以 0 为起终点的闭路，周期为 $\lambda$，内部避开 $U$ 的有限多个分支值。把它沿 $U$ 抬到 $C'$，在两端用局部幂映射坐标延拓。所得路径的两个端点都在 $U^{-1}(0)$，所以也都在 $V^{-1}(0)$。沿该路径积分，知 $c\lambda\in\Lambda$。交换 $U,V$ 即得 $c\Lambda=\Lambda$。故乘以 $c$ 给出 $E_0$ 的群自同构 $u$。$V-uU$ 微分为零且有零点，所以 $V=uU$。由于 $u$ 和 $\sigma$ 在复环面上相互交换，$G-uF$ 恒为某个 $\tau\in T$。变换 $P\mapsto uP+\tau$ 与 $\sigma$ 交换，因而下降到商 $E_0/\langle\sigma\rangle=\mathbb P^1$，并置换其三个标记。引理得证。

把引理用于第二节的曲线，得每一点 $J=J'$，与原假设相反。因此 (1) 成立。这个证明没有把曲面上未知的例外曲线直接删去。

## 4　用于推论 3.12 的局部条件

使用 HEIGHT.md 第 1–2 节的假设和记号，并采用 MIXED.md 的位置约定。具体要求每个位置的原始缩放整壳张量都在同一包络中，或者针对每个域投影至少有相应最低赋值的张量像。无穷位贡献要求非负。令
$$
 k=\mathbb Q(J),\quad [k:\mathbb Q]\le d,\quad
 F_2=\mathbb Q(x),\quad j(x)=J .
$$
假设 $F_2$ 有一个自同构把 $J$ 送到不同的数。此时取 $y$ 为 $x$ 的对应共轭，$L=F_2$，$[L:\mathbb Q]\le6d$。例如 $F_2$ 是 Galois 且 $J$ 非有理时适用。选择 $x$ 的其他五个交比不改变这个条件。

**结论。** 对每个固定 $d$，上述条件下所有违反 $B\ge Q$ 的数对 $(J,\ell)$ 至多有限多。这里 $\ell$ 可以随 $J$ 改变。结论以截断高度定理和明确的体积条件为前提。

**第一步。** 对每个有理素数 $p$，以 $n_u$ 为 $u\mid p$ 的权，令 $q_u$ 是选中的归一化极点阶，未选的取 0。记
$$
 r_p=\min_{u\mid p}q_u,\qquad R_*=\sum_p r_p\log p\le R(x,y)\le h.
$$
第一个不等式来自每个完备域上的 $J,J'$ 都具有至少 $r_p$ 的极点阶，若 $r_p=0$ 则不加条件。令 $u_0,\ldots,u_j$ 为独立抽样，$\theta=1-1/d$。最小值出现的概率至少为 $1/d$，因此
$$
 \mathbb E\min_{0\le i\le j} q_{u_i}
 \le r_p+\theta^j\,\mathbb E q_u .
$$
按 HEIGHT.md 选最低赋值的壳元素，利用位置取并，并按 $1\le j\le m=(\ell-1)/2$ 平均，有
$$
 B\ \ge\ A\Gamma_{\rm full}-C R_*-
 \frac{h}{2\ell m}\sum_{j\ge1}j^2\theta^j,\qquad
 A=(\ell+5)/4,\quad C=(\ell+1)/24.
 \tag{5}
$$
若 $B<Q<0$，且 $\ell\to\infty$，则
$$
 \Gamma_{\rm full}\le R_*/6+O_d(h/\ell^3).
 \tag{6}
$$

**第二步。** 所选 $K_w$ 包含 $F_2$ 的相应局部域，因为满 2 阶扭点在基域有理，三个根的交比给出 $x$。$F_2/k$ 是 Galois，因为同一 $J$ 对应的全部交比已在 $F_2$ 中，故一个 $u$ 之上所有 $v$ 的 $e_v=e((F_2)_v/\mathbb Q_p)$ 都相同。写 $E_w=e(K_w/\mathbb Q_p)$。注意上层扭点域的次数无需有界。

在 $p>12d+3$，$F_2$ 只会驯分歧。若 $v$ 不接触三标记，$d(F_2)+N_{F_2}(x)$ 的归一化局部系数为 $1-1/e_v$。它不超过 $\rho_w$，因为 HEIGHT.md 第 6 节给出 $\rho_w\ge1-1/E_w$，惟一可能的损失在 $E_w=p-1$，此时 $E_w>2e_v$，$1-2/E_w$ 也够。若接触，系数为 1，且 $t=(-\nu_p J)^+>0$，满 $6\ell$ 阶扭点有理给 $E_wt\ge6\ell$。于是 $1\le \rho_w+t/(3\ell)$。按局部次数加权，有限多个小素数的判别式与截断计数由 $d$ 统一控制，得
$$
 d(F_2)+N_{F_2}(x)\le
 \Gamma_{\rm full}+\frac h{3\ell}+O_d(1).
 \tag{7}
$$

**第三步。** 若存在无穷多互异的例外对，先用 HEIGHT.md 第 5 节排除所有固定 $\ell$ 下的无穷子列。又满 $\ell$ 阶扭点通过 Weil 配对给出 $\mu_\ell\subseteq K_w$，故在 $p=\ell$ 有 $E_w\ge\ell-1$，$\rho_w\ge1-2/(\ell-1)\ge1/2$。从而 $\Gamma_{\rm full}\ge \tfrac12\log\ell$。由 (6) 可取 $\ell,h$ 同时趋于无穷的子列。把 (6)、(7) 代入 (1) 得
$$
 R(x,y)/6+\eta_{6d}h-C_{6d}
 \le R_*/6+O_d(h/\ell+1).
$$
因 $R_*\le R(x,y)$，矛盾。结论得证。

## 5　可推广之处与限制

即使 $y\notin F_2$，只要在所考虑的序列上 $d(F_2(y))-d(F_2)=o(h)$，相同证明也排除无穷多次失败。因为 $N_{F_2(y)}(x)\le N_{F_2}(x)$，仅多了一个 $o(h)$ 的判别式项。特别是将固定数域加入 $F_2$ 就能容纳 $y$ 的情形适用。

若 $J$ 有理，则根本没有满足 $J'\ne J$ 的共轭。若比较采用固定末位置，式 (5) 一般不成立。即使在适用范围内，这里也没有列出或排除有限的例外对。本篇没有把数值下界变成 (xi-f) 的形式逻辑证明。


## 6　刚性引理的独立文献核验

第三节引理也可以由 [Filom, The Belyi Characterization of a Class of Modular Curves，定理 3.1](https://jtnb.centre-mersenne.org/item/10.5802/jtnb.1031.pdf#page=8) 得到。先把 $C$ 换成 $(f,g)$ 的像的正规化。分歧指数的乘法性保证两支仍是 Belyi 映射且带重数的尖点除子相等。此时两映射生成函数域。按该文对共享标记原像的映射对的分类，容许分别置换目标标记后可写为 $\lambda(\tau)$、$\lambda(N\tau)$。在无穷尖点它们的局部次数之比为 $1:N$，故 $N=1$。本篇不把该刚性本身当作新结果。

另一条直接的定量观察不要求无额外分歧。若 $f^*D_0=g^*D_0$，记标记以外的分歧除子为 $E_f,E_g$。第三节的三次微分之比的除子为 $3(E_f-E_g)$。若
$$
 3\deg(E_f-E_g)_+<\operatorname{gon}(C),
$$
其中 $\operatorname{gon}(C)$ 为从 $C$ 到射影直线的非常数映射的最小次数，则比值必为常数，第三节余下的证明照用。这个观察并未给出只依赖 $\delta$ 的一般正比例界。
