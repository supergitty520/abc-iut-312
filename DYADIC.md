# 二进位置的原生成元

为避免不同假设相互混淆，本篇的结果在使用 (G) **包含二进位置**的版本时才回代。RATIONAL.md 第 1–6 节均不需要这一加强。

## 1　要证的局部界

设 $K/\mathbb Q_2$ 为有限 Galois 扩张，$i=\sqrt{-1}\in K$，绝对分歧指数为 $E$，剩余次数 $f\ge4$，$d=Ef$。设 $H=\nu_2(E),\ m=E/2^H$，$L=\tfrac14\log\mathcal O_K^\times$。用局部互反在主单位上的交换化取对数，记 $\xi$ 为本地绝对 Galois 群连续自同构所诱导的加性作用。则
$$
 \boxed{g_1:=-\min_\xi\nu_2(\xi1)
 \ \ge\ \max_{b\in\mathbb Z_{\ge0}}(2+b-2^b/m)\ \ge1.}\tag{1}
$$
这里 $1\in L$，其主单位代表为 $\exp(4)$。在有理 $J$ 的初始数据中，$K$ 在这里表示上层扭点域在 2 处的完备化。[IUT I 定义 3.1](https://www.kurims.kyoto-u.ac.jp/~motizuki/Inter-universal%20Teichmuller%20Theory%20I.pdf#page=61) 与注记 3.1.5 给出上述条件。事实上含 $\mu_{3\ell}$ 意味着 $3\ell\mid2^f-1$，故 $f\ge4$。2 处不能选为坏位，于是 $(B-Q)/A'$ 可计入 $\alpha g_1\log2$。若 $J$ 在 2 处有极点且极点阶不被 $\ell$ 整除，Tate 参数给 $\ell\mid E$，可进一步用 $m\ge\ell$。

## 2　群呈示与本原迹

用 [Diekert 定理 3.1，原刊第 166 页](https://gdz.sub.uni-goettingen.de/fulltext/PPN243919689_0350/00000172?_format=xml) 的 $\mu_4\subset K$ 情形，亦见 [Nishio 命题 1.1 与定义 1.5](https://arxiv.org/pdf/2512.05095#page=5)。取生成元 $\sigma,\tau,x_0,\ldots,x_d$，其中 $x_i$ 的闭正规包为野惯性，除驯关系外的关系为
$$
 \sigma x_0\sigma^{-1}=(x_0\tau)^{\pi g}
 x_1^{2^s}[x_1,x_2]\cdots[x_{d-1},x_d].
$$
$\pi$ 为到 2 分量的幂等元，$g\ne1$，$s\ge2$，$g\equiv1\bmod4$。记主单位在 $L$ 上的像为 $z_i$。交换化得 $(1-g)z_0=2^s z_1$。由主单位的秩和生成性，$z_0,z_1$ 张成本原直和因子 $\mathbb Z_2 z_*$，且 $z_*,z_2,\ldots,z_d$ 为整基。实际主单位群的扭子也都在 $x_0,x_1$ 的交换化像所张成的子群中，因为其余基向量整线性无关。

GALOIS.md 第 2 节的逐对剪切、尾部对交换、首对第二元剪切及跨对剪切仍可用。它们保持 $x_0,x_1$ 和交换子乘积，保持闭正规包为 pro-2 的条件，故连同逆代换均给群自同构。交换子采用相反约定时先反演各相应生成元给出同样的代换。本原迹 $t=\operatorname{Tr}_{K/\mathbb Q_2}/\operatorname{Tr}_{K/\mathbb Q_2}(L)$ 的写法意指除以迹理想的任一生成元。它在这些代换下不变，因为圆分特征由群恢复，$\log\chi_{\rm cyc}$ 在主单位上为 $\pm\operatorname{Tr}\log$。也可直接据 [Diekert 定理 4.1](https://gdz.sub.uni-goettingen.de/fulltext/PPN243919689_0350/00000174?_format=xml) 的圆分特征公式。由 $g\ne1$ 及上述秩知 $z_1\ne0$。纯剪切迫使 $t$ 消去尾部和 $z_1$，从而也消去 $z_*$，故 $t$ 正是第二坐标乘一个单位。

## 3　本原线的两个约束

令 $V=K^\times/K^{\times4}$，基为 $\Sigma,X_0,\ldots,X_d$，从群的模 4 交换化取出。的确 $\tau$ 在此消失，主单位含 $\mu_4$，故主单位像 $W$ 为秩 $d+1$ 的自由 $\mathbb Z/4$ 模，$V$ 的阶为 $4^{d+2}$。记 $J_0\subset W$ 为 $t\bmod4$ 的核，即由 $X_0,X_1,X_3,\ldots,X_d$ 张成。用四阶 Hilbert 符号 $B$，依 WILD.md 第 3.1 节的杯积论证，群自同构保持 $B$ 至一个单位倍。这里只用反对称性和完美性，模 4 的 $B$ 未必交替。

对 $X_2\mapsto X_2+X_1$，固定超平面上有配对值为单位的一对，因模 2 后非退化，超平面不可能全各向同性。故该单位倍为 1。从而 $X_1$ 除 $X_2$ 外与所有基向量配对为零，尾部两向剪切同理。再用 $B(x,x)=B(x,-1)$，而 $[-1]=2[i]$，$[i]$ 在 $X_0,X_1$ 的张成中。因此 $B(X_0,X_0)$ 等于其一个偶数倍，必为零。由秩和完美性得到
$$
 J_0^\perp=\langle X_0,X_1\rangle.
$$

对任意 $\rho\in\operatorname{Gal}(K/\mathbb Q_2)$、$x\in K^\times$，$\rho(x)/x$ 有赋值零且范数为 1，去掉奇阶剩余域单位后主单位对数的迹为零。故 $V/J_0$ 上域作用平凡。由 Hilbert 符号的自然性，$J_0^\perp$ 上作用为模 4 圆分特征，投影到 $L/4L$ 可知 $z_*$ 模 4 按该特征作用。因 $K/\mathbb Q_2$ 正规，可选 $\rho$ 把 $i$ 送到 $-i$。写
$$
 1=a_*z_*+\sum_{j\ge2}a_j z_j,\qquad
 k=\min_{j\ge2}\nu_2(a_j),\quad h=\min(k,\nu_2(a_*)).
$$
若 $k\ge h+2$，则 $2^{-h}1$ 在模 4 的该线上本原且被 $\rho$ 固定，与 $\rho$ 乘 $-1$ 矛盾。由此
$$
 k\le h+1.\tag{2}
$$

另令 $L_{\rm nr}$ 是有限非分歧扩张对数格的并。我们有
$$
 z_*\in 2L_{\rm nr}.\tag{3}
$$
确实，取主单位 $u_*$ 表示 $z_*$，模 2 仍在 $X_0,X_1$ 张成中，故它的二阶 Kummer 特征限制到惯性是 $t\bmod2$ 的倍数。令 $\chi_{\rm cyc}(I_K)=1+2^a\mathbb Z_2$，其中 $a\ge2$。$\zeta_{2^a}\in K^{\rm nr}$，且其二阶 Kummer 特征在惯性上为
$$
 (\chi_{\rm cyc}-1)/2^a\equiv\log(\chi_{\rm cyc})/2^a
 \equiv t \pmod2.
$$
这里最后一个同余在主单位上读出，因圆分特征像的定义已经确定了迹除尽的 2 次幂。故 $u_*$ 在 $K^{\rm nr}$ 里等于一个 2 幂单位根乘一个平方，取对数即得式 (3)。

## 4　深度和首层

若 $1\in2^a L_{\rm nr}$，则 $a\le H$。只需讨论 $a\ge1$。取主单位 $u$ 使 $u^{2^a}=\exp(4)\zeta$，其中 $\zeta$ 为某个 2 幂单位根。若 $\zeta$ 阶为 $2^j>1$，则右端减 1 的赋值为 $2^{1-j}$，开根逐步使其减半，故 $2^a\mid E$。若 $\zeta=1$，取 $N=\mathbb Q_2^{\rm nr}$，$y=u^{2^{a-1}}$。有 $y^2=\exp(4)\equiv5\bmod8$。写 $y=1+2z$ 得 $z^2+z=(\exp(4)-1)/4$，其模 2 约化不可约，故 $y\in N$ 且 $\nu_2(y\pm1)=1$。$y$ 和 $-y$ 在 $N$ 中均不是平方，因为剩余类 1 的单位平方必为 1 模 4。若 $y=(b+ci)^2$，则 $2bc=0$，故在 $N(i)$ 中仍不是平方。每开一次平方根，新根的相对范数为旧根的相反数，由 $-1$ 已是平方，归纳得每步均为二次扩张。因此
$$
 2^a=[N(i,u):N]\ \mid [KN:N]=E.
$$
综合式 (2)、(3)，若 $k>H$ 则必 $h=H$，并会有 $1\in 2^{H+1}L_{\rm nr}$，矛盾。所以 $k\le H$。

设 $G_1=\min_{j\ge0}(2^j-jE)$，$v=E\nu_2$。由主单位第一层对数，$L/2L$ 内 $v(4x)>G_1$ 的像余维至少 $f-1$。首项并列时约化形式为 $aX^{2^j}+bX^{2^{j+1}}$，核维数至多一，且主单位平方属于第二层，故这个余维界仍成立。将 $1$ 写为 $a_*z_*+2^kx'$，其中 $x'$ 的尾部或第二坐标有单位。模 2 的纯剪切轨道至少有 $2^{d-2}-1$ 个像。事实上第二坐标为零时尾部的非零向量均可达，为 1 时尾部任意值均可达。所有提升固定 $z_*$。若两个提升均有 $v(4\xi1)>kE+G_1$，它们在 $x'$ 上的像之差就在上述坏子空间。该空间大小至多 $2^{d-f+1}<2^{d-2}-1$，故有一个提升满足
$$
 \nu_2(\xi1)\le k-2+G_1/E\le -2-b+2^b/m
$$
对所有整数 $b\ge0$ 同时成立，最后用了 $j=H+b$。式 (1) 得证。


## 5　精确最小值和正规性带来的加强

记 $r=r(1)=\max\{a:1\in 2^a L_{\rm nr}\}$。由式 (2)、(3) 有 $r\ge k$。另一方面，WILD.md 第 5 节的转移论证也适用于 2，故 $r(\xi1)=r(1)$。任一有限非分歧层有同一 $E$，其主单位对数的赋值仍至少为 $G_1$。由此 $\nu_2(\xi1)\ge r-2+G_1/E$，而第 4 节已经取得 $\nu_2(\xi1)\le k-2+G_1/E$。所以
$$
 \boxed{r=k,\quad g_1=2-r-G_1/E.}\tag{4}
$$

还有更强的分歧界。令 $w,s$ 为 $K,K^{\rm nr}$ 内 2 幂单位根数的 2 进阶。则
$$
 r\le\min(w,H-s+2)\le\left\lfloor H/2\right\rfloor+1 .
$$
设 $a=r\ge1$，$C=N(\mu_{2^\infty})$。令 $y=\sqrt{\exp(4)}\in N$。$y$ 在 $C$ 内也不是平方。否则取在 $N$ 上为 Frobenius 且固定全部圆分根的 $\sigma$，另取固定 $N$ 且对圆分根取逆的 $\tau$。这两个自同构存在并互相交换，因为非分歧和全分歧圆分塔线性无交。但 $\sigma(y)=-y$，故 $\sigma(\sqrt y)=\pm i\sqrt y$，而 $\tau(\sqrt y)=\pm\sqrt y$，矛盾。

按第 4 节取 $u$，则 $u^{2^{a-1}}=y\zeta'$，$\zeta'$ 是 2 幂单位根。$y\zeta'$ 在 $C$ 内仍不是平方。由逐层范数论证 $[C(u):C]=2^{a-1}$。而 $[K^{\rm nr}\cap C:N]$ 被 $2^{s-1}$ 整除，故 $2^{a+s-2}\mid E$。把 $\sigma$ 提升到绝对群，其作用稳定 $K^{\rm nr}$，且 $\sigma(u)/u$ 为本原 $2^a$ 次根。这个根甚至在 $K$ 内。事实上对任意 $\phi\in\operatorname{Gal}(K^{\rm nr}/K)$，$\phi(u)/u$ 为 2 幂单位根，故被 $\sigma$ 固定。$\phi$ 与 $\sigma$ 在 $K^{\rm nr}$ 上交换，因为它们在 $K$ 和 $N$ 上都交换。故 $\phi$ 固定 $\sigma(u)/u$，得 $a\le w$。

于是式 (1) 的右端还可加上 $H-\min(w,H-s+2)$。初始数据有 $s\ge w\ge2$，故该项非负。

## 6　对奇素数同样可用的正规性界

设 $p$ 是奇素数，$K/\mathbb Q_p$ 有限 Galois 且含 $\mu_p$。在 $L=\log U/(2p)$ 上记 $H=\nu_p(E)$，$w,s$ 同理。则
$$
 r(1)=h(1)\le \min(s,H-s+1)\le\lfloor(H+1)/2\rfloor .
$$
这里 $h(1)=r(1)$ 可由 WILD.md 式 (4) 和本原向量非例外得到。当 $d=2$ 时 $p=3,H=0$，由该文式 (2) 及其对非分歧层的适用性直接得 $h(1)=r(1)=0$。令 $N=\mathbb Q_p^{\rm nr}$，$C=N(\mu_{p^\infty})$。$\exp(p)$ 在 $C$ 内不是 $p$ 次幂。因为 $(1+T)^p-\exp(p)$ 在 $N$ 上为 Eisenstein 多项式，一个根若落在上述阿贝尔扩张内，其生成的 $p$ 次扩张须正规，故含 $\mu_p$，度数矛盾。设 $a=r(1)>0$。取 $\log u=p^{1-a}$，则 $u^{p^a}=\exp(p)\zeta$。由同样范数论证 $[C(u):C]=p^a$，故 $p^{a+s-1}\mid E$。从 $\operatorname{Gal}(\bar{\mathbb Q}_p/C)$ 取使 $u$ 的像为 $u$ 乘一个本原 $p^a$ 次根的自同构，由 $K^{\rm nr}/\mathbb Q_p$ 正规，得 $a\le s$。本节不适用于 WILD.md 第 7 节中模域非有理、$K/\mathbb Q_p$ 不保证正规的例子。
