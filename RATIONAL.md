# 有理 j 不变量的定量归约，无加法误差

本篇只假设模域 $k=\mathbb Q(J)=\mathbb Q$，不假设交比有理。采用 GENERATOR.md 的 (G) 对每个奇素数成立、无穷位不负、体积归一化同该文。只计算同一个有限包的下界。没有假定这个包是全部允许输出，也不将 (G) 视为已经形式验证的原文定理。

## 1　结论

写 $J/1728=u/t$，$u$ 为非零整数，$t$ 为正整数，$\gcd(u,t)=1$。令
$$
 r=|u|,\quad s=|t-u|,\quad H=\max(r,s,t),\quad R=\operatorname{rad}(rst).
$$
排除 $J=0,1728$。$r,s,t$ 中最大者等于另两数之和。令
$$
 A'=(\ell+1)/4,\quad \alpha=1+1/A',\quad
 \beta=1-\frac{8}{\ell(\ell+1)},\quad
 \gamma=\frac1{42A'} .
$$
有如下逐数据不等式
$$
 \boxed{\frac{B-Q}{A'}\ \ge\
 (1+\gamma)\log(R/H)
 +\frac{\gamma}{6}\log H
 +\frac{1-\beta}{6}\log t
 +\frac{\log\ell}{32}.} \tag{1}
$$
特别地，若 $B<Q$，则必有
$$
 \boxed{
 \log R<\left(1-\frac1{63\ell+69}\right)\log H
       -\frac{\log\ell}{32(1+\gamma)} .} \tag{2}
$$
这给 EXCESS.md 第 11 节一个没有小高度例外、没有加法误差的加强。后文也给出可单独运行的有限核查。权重 $1/3,1/2,1/6$ 不对称，故不能一开始就按大小把三数重排后忘掉各自的标号。

## 2　逐素数要求

设 $a_p=v_p(r),\, b_p=v_p(s),\, c_p=v_p(t)$。三个整数中至多一个有正的 $p$ 进阶，记
$$
 Y_p=(1+\gamma)(\mathbf1_{p\mid rst}-a_p/3-b_p/2)-\beta c_p/6 .
$$
其和 $\sum_p Y_p\log p$ 为
$$
 (1+\gamma)\log R-(1+\gamma)(\tfrac13\log r+\tfrac12\log s)-\tfrac\beta6\log t.
$$
记 $L_p$ 为 $(B-Q)/A'$ 的第 $p$ 处可保证系数，实际贡献还要乘 $\log p$。未选中时可取 $\alpha g_1$，$g_1=-\min_\xi\nu_p(\xi1)$，$\xi$ 为局部绝对 Galois 群的连续自同构。恒等代表可保证 $g_1\ge0$。在选中位 $p$，设 $q_p$ 是 $J$ 的极点阶，原生位移及 $-Q$ 两项合计为 $-(1-12/(\ell(\ell+1)))q_p/6$。由 WILD.md 式 (1) 及第 8 节，普通和末标号因子之和给出
$$
 L_p\ \ge\ 1-\beta q_p/6.
$$
各局部自同构可对所有 $j$ 和所有重复位置同时使用。因 $J$ 有理，每个 $p$ 只有一个模域位。

### 2.1　$p\ge5,\ p\ne\ell$

要证 $L_p\ge Y_p$。先看 $p\mid t$，此时 $q_p=c_p$ 若选中。若 $p>7$ 且选中，EXCESS.md 式 (12) 在 $D=1$ 时给
$$
 L_p\ge 1+\gamma-\beta c_p/6=Y_p.
$$
这里 $P_u$ 正是除去 $1-\beta q_p/6$ 后的局部余量。

若 $p=5,7$ 且选中，令 $E,f$ 为完备域绝对分歧指数与剩余次数。因 $\mu_\ell$ 在其中，$f\ge2$，因 $\ell\nmid p-1$，不存在 $\ell$ 阶惯性在例外线上非平凡作用的问题。若 $E\le p-1$，仅可能 $p=7,\ell=5,E=5$，此时 $m+1<p$，$L=\pi^{1-E}O$。EXCESS.md 第 9 节第一种计算原样成立，无需 $p>7$。若 $E>p$ 且 $p\nmid E$，则 $h(1)=0$，$G_1\le p-E$，首层无并列，普通输入的轨道可避开余维至少为 $f$ 的坏子空间。由 WILD.md 式 (3) 与第 8 节，同时使末标号无损，得普通因子收益至少 $2-p/E\ge1+1/(p+1)>1+\gamma$。若 $p\mid E$，则 $M=E/p^{h(1)}\ge\ell(p-1)$，见 LEGENDRE.md 第 2 节。普通输入改用前两层的阈值，收益至少 $2-2p/M>1+\gamma$，其余同样。$E=p$ 不可能。这样完成所有选中位 $p\ge5$。

未选中且 $p\mid t$ 时，满扭点条件给 $6\ell\mid E c_p$。若 $\ell\nmid c_p$，则 $\ell\mid E$，LEGENDRE.md 第 2 节的证明给 $\alpha g_1\ge1$，只需把 Tate 阶 $2n_p$ 写成 $c_p$。而 $\gamma<\beta/6$，故足够。若 $\ell\mid c_p$ 且 $c_p\ge2\ell$，已有 $Y_p<0$。若 $c_p=\ell$，则 $6\mid E$，$g_1\ge1/2$，故也足够，因为 $1+\gamma-\beta\ell/6<1/2$。下段一并说明这个 $g_1$ 下界。

$p\mid r$ 时，若 $a_p=1,2$，有 $3\mid E$。$p\mid s$ 时，若 $b_p=1$，有 $2\mid E$。这是 $J=c_4^3/\Delta,\ J-1728=c_6^2/\Delta$ 及上层好约化的结果。其他正指数只要求 $Y_p\le0$。当 $3\mid E$ 有 $g_1\ge2/3$，当 $2\mid E$ 有 $g_1\ge1/2$。确实 $E\le p-2$ 时 $g_1=1-1/E$。$E\ge p-1$ 时依 GENERATOR.md 第 7 节有 $g_1\ge1-2/(p-1)$，若 $p=5$ 则用 $f\ge2$ 得 $1-1/(p-1)$。原文该节小素数限制对 $p=5,7$ 的这一应用可由 WILD.md 第 8 节及 LEGENDRE.md 第 2 节核对。若无 $\mu_p$ 而 $p\mid E$，主单位的第一层在 $E\ge p$ 给 $G_1\le0$，余维至少 $f$，在 $f=1$ 时由 $E$ 有因子 2 或 3 且 $p\ge5$，必有 $E\ge2p$，用前两层即可。若含 $\mu_p$，写 $M=(p-1)m_0$，$m_0=1$ 用前两层，$m_0\ge2$ 用第一层或 $p\mid m_0$ 时用前四层，均同 LEGENDRE.md 第 2 节。故对上述三类有 $\alpha g_1\ge Y_p$。

### 2.2　$p=\ell$ 及两个小素数

令
$$
 d_\ell=\begin{cases}1&\ell=5,7,11,\\2&\ell\ge13,\end{cases}
 \qquad g_\ell^*=1-d_\ell/(\ell-1).
$$
因 $\mu_{12}\subset K$，前三个素数的剩余次数都大于一，故 LEGENDRE.md 第 2 节给 $g_1\ge g_\ell^*$。又 $Y_\ell\le1+\gamma-\beta/6$，所以此处至少比 $Y_\ell$ 多
$$
 \alpha g_\ell^*-1-\gamma+\beta/6 .
$$
$p=2$ 只能未选中，取零下界，至多损失 $1+\gamma-\beta/6$。$p=3$ 含 $\mu_3$，且 $f\ge3$。未选中时 $g_1\ge1/2$。事实上 $M=2m_0$，若 $m_0=1$ 用 $G_1\le3^{h_1}-h_1 E$，第一层即便相消，余维仍至少 $f-1\ge2$。若 $m_0\ge2$ 则 $G_1\le3^{h_1+1}-(h_1+1)E\le-h_1E$，同理。这里同样用 $K/\mathbb Q_3$ 正规，$\bar w(1)$ 非例外。若 3 被选中，必有 $c_3>3$，$q_3=c_3-3$，故 $L_3\ge1-\beta(c_3-3)/6$。合在一起，$p=3$ 最多损失
$$
 1+\gamma-\beta/6-\alpha/2
$$
即取 $Y_3$ 的最大值减去未选中下界，选中时的损失甚至不超过 $\gamma-\beta/2$。


## 3　无穷处的实数约束和常数

因为三数中最大者等于其余两数之和，
$$
 G=\frac13\log(H/r)+\frac12\log(H/s)+\frac16\log(H/t)
 \ \ge\ \frac16\log(27/4).
$$
当 $H=s$ 时最大化 $r^2t/H^3$ 得 $4/27$。当 $H=r$ 时最大化 $s^3t/H^4$ 得 $27/256$。当 $H=t$ 时相应最大值为 $(2/5)^2(3/5)^3$。取三者最大值即得。因 $r,s\le H$，还有
$$
 \sum_pY_p\log p\ge
 (1+\gamma)\log(R/H)+\frac{\gamma}6\log H
 +\frac{1-\beta}6\log t+G.
$$
因此只需检查
$$
 \begin{aligned}
 T_\ell={}&\tfrac16\log(27/4)
 +(\alpha g_\ell^*-1-\gamma+\beta/6-1/32)\log\ell\\
 &-(1+\gamma-\beta/6)\log2
 -(1+\gamma-\beta/6-\alpha/2)\log3>0 .\tag{3}
 \end{aligned}
$$
$\ell\ge256$ 时 $\beta\ge0.99,\ \gamma\le0.001,\ \alpha g_\ell^*\ge1$，只须用 $\log\ell\ge8\log2$。$5\le\ell<256$ 的 52 个素数可用 rational_check.py 的有理上下界验证。最小值在 $\ell=13$，仍严格大于 $0.00036$。由此得式 (1)、(2)。这个证明只给充分下界，对 $B<Q$ 时给必要条件。

**与 OpenAI 接口。** 固定任意 $L\ge5$，若 $\ell\le L$ 且 $B<Q$，把 $r,s,t$ 重排为三元组后，在所有高度上都有 $\log R<(1-1/(63L+69))\log H$。于是 [OpenAI 的异常区间结论](https://github.com/openai/math/blob/main/preprints/The-abc-conjecture-December-11-2026/build/main.tex#L252-L272) 直接给出区间数上界 $\exp(\exp(\exp(10^{12}(63L+69))))$。[同文有效界](https://github.com/openai/math/blob/main/preprints/The-abc-conjecture-December-11-2026/build/main.tex#L120-L150) 则给出
$$
 H\le\operatorname{tow}_6(10^{15}(63L+69)).
$$
这里的 $H$ 是最大整数，区别于对数高度。这个有限上界依然极大。两处结论均不依赖对交比的次数另作假设。


## 4　用精确指数余数筛去有限范围内的所有例外

设 $D$ 为 $t$ 去掉因子 2、3 后的根数，$d$ 为去掉这些因子后的数。这里 $D$ 不表示模域次数。令
$$
 X=\prod_{\substack{p\ge5\\3\nmid a_p}}p,\qquad
 Y=\prod_{\substack{p\ge5\\2\nmid b_p}}p,\qquad
 w_3=\begin{cases}3&c_3\le3,\\9-c_3&c_3>3,\end{cases}
 \qquad W=3^{w_3}X^4Y^3D^6/d .
$$
用 $w_p$ 表示 $W$ 的第 $p$ 个指数，可能是负数。有
$$
 \boxed{\frac{6(B-Q)}{A'}\ \ge\ \log(W\ell^{6-w_\ell}).}\tag{4}
$$
理由如下。

- $p\ne\ell$ 时，若 $p\ge5$ 整除 $X$ 或 $Y$，第 2 节的判别式论证只用到指数除以 3 或 2 的余数非零，故分别给予 $4/6$ 或 $3/6$。若 $p\mid t$ 且 $p\ge5$，第 2 节的证明给 $1-c_p/6$。当 $\ell\mid c_p$ 时这只在 $c_p=\ell=5$ 才要求正下界，此时 $6\mid E$ 足够。
- $p=3$ 时，若 $c_3\le3$ 则 $g_1\ge1/2$。若 $n=c_3-3>0$，只需 $1-n/6$。选中时已知，未选中且 $\ell\mid n$ 时下界 $1/2$ 也已足够。否则 $2\ell\mid E$，故 $2\ell\mid M=E/3^{h_1}$，首层 $G_1\le3^{h_1+1}-(h_1+1)E\le-h_1 E$，坏子空间余维至少 $f-1\ge2$，普通输入非例外，由此 $g_1\ge1$。
- $p=\ell$ 时取 $\alpha g_\ell^*\ge1$，替换原有的 $w_\ell/6$。$p=2$ 仍只取零下界。

因为 $w_\ell\le5$，若 $B\le Q$，必须 $5W\le1$。由 $3^{w_3+c_3}\ge27$ 得
$$
 135 D^6 X^4 Y^3\le t\le H. \tag{5}
$$
式 (4) 比仅用 $\operatorname{rad}(rst)$ 的必要条件更便于枚举。

## 5　最后一轮的局部系数

只对式 (4) 右端不正的 $(r,s,t,\ell)$ 做这一轮。用下面的系数乘以 $\log p$ 后相加，得到 $(B-Q)/A'$ 的下界 $F_0$。

1. $p=\ell$ 取 $\alpha(1-d_\ell/(\ell-1))$，其中若 $\ell\not\equiv1\bmod12$ 取 $d_\ell=1$，否则取 2。由于 $\mu_{12}\subset K$，前一情形 $f\ge2$。
2. $p\ne\ell$ 且 $p$ 不是极点时，取 $\alpha w_p/6$。在 2 处即使有极点也取零下界。
3. 对其他极点，令 $n=c_p$ 当 $p\ge5$，$n=c_3-3$ 当 $p=3$。若 $\ell\mid n$，必未选中。$p=3$ 或 $6\nmid n$ 时取 $\alpha/2$，其余取 0。这由 $6\ell\mid En$ 及第 2 节得到。
4. 剩下的极点有 $\ell\nmid n$。设
$$
 T=\begin{cases}\ell\cdot 6/\gcd(n,6)&p\ge5,\\2\ell&p=3,\end{cases}
 \quad D_p=\max\big(\{0\}\cup\{1+b-p^b/T:\ b\in\mathbb Z_{\ge1},\ p^b<T\}\big).
$$
取
$$
 \max\left(1-\frac{\beta n}{6},\ D_p-\frac{\beta' n}{6}\right),\qquad
 \beta'=1-\frac{12}{\ell(\ell+1)}.\tag{6}
$$
第一项在选中时由 WILD.md 式 (1) 得到。未选中时有 $\alpha g_1\ge1$。第二项作如下核验。因 $p\nmid T$ 且 $T\mid E$，有 $T\mid M=E/p^{h_1}$。若 $p^b<T$，则 $f\ge2$，否则 $p\ge5$ 且 $6\ell\mid p-1$，与 $p<T\le6\ell$ 矛盾。主单位对数首层 $G_1$ 不会并列，因为并列意味着 $E=(p-1)p^i$，与 $T\mid E,\ T>p$ 矛盾。因此坏子空间余维至少 $f$。由于基域为 $\mathbb Q_p$，普通向量非例外，从而可使
$$
 \nu_p(\alpha 1)\le h_1-1+G_1/E
 \le -1-b+p^b/M .
$$
这里 $\alpha 1$ 的 $\alpha$ 临时指代局部自同构。在选中位要求末标号同时无损，若 $\mu_p\subset K$ 且 $\ell\mid p-1$ 则用 WILD.md 第 6 节的多项式法。其余情形，普通向量的坏比例至多 $p^{1-f}/(1-p^{2-d_K})$，$d_K=[K:\mathbb Q_p]$。与该文式 (3) 之和小于 1。$p=3$ 时用该文第 8 节对应的末标号界，分子总计至多 $13/81+1/2+1/9$，分母至少 $1-3^{-28}$。因此同时性成立。再扣去原生位移即得式 (6) 的第二项。

## 6　有限计算的覆盖证明

固定上界 $H\le N\le10^{18}$。程序可通过管道从头复算，无需任何外部三元组表。

1. rational_cases.py 由式 (5) 列出 $D$ 的素因子集合，再列出所有正指数以生成 $d$，然后补上 2 和 3 的所有可能指数。要求 $5\cdot 3^{w_3}D^6\le d$。每个分母仅一次。固定分母后写 $r=r_0 z^3$，$r_0$ 无立方因子。$r_0$ 中至少为 5 的素因子支持恰为 $X$，每个指数可选 1 或 2。按 $5\cdot3^{w_3}D^6X^4\le d$ 列出全部可能，再对 $2,3$ 取指数 0、1、2，须与 $t$ 互素。剩下的范围为
$$
 1\le z\le\lfloor\sqrt[3]{N/r_0}\rfloor,\qquad
 Y\le\lfloor\sqrt[3]{d/(5\cdot3^{w_3}D^6X^4)}\rfloor.
$$
2. rational_sieve.cpp 列出上述 $z$，检查 $s=r+t$ 和 $s=|r-t|$，去掉零值、越界和不互素的情形。$s$ 去掉 2、3 后按升序试除到当前 $Y$ 上界。每遇奇指数，把剩余额度除以该素数向下取整。超出剩余额度的部分须为平方。平方剩余筛只排除不可能的情形，最后用经整数校正的平方根精确检验。$z\le10^6$，$r+t\le2\cdot10^{18}$，所有候选产品和平方及平方根校正都在 64 位无符号整数范围内。$Y$ 上界由式 (5) 可取 $\lfloor\sqrt[3]{10^{18}/135}\rfloor<200000$。
3. rational_check.py 复核候选的互素、指数和 $5W\le1$。只需查在 $w_p$ 表里的 $p\ge5$ 满足 $W p^{6-w_p}\le1$ 的那些素数，以及表外 $\ell^6W\le1$ 的所有素数。没有独立设置 $\ell$ 的截断值。按 LEGENDRE.md 第 4 节的有理区间算法核对式 (6) 及 $F_0$ 的符号。


### 已复算的计数

| $N$ | 分母数 | 区间数 | 区间中 $z$ 的总长度 | $5W\le1$ | 式 (4) 后三元组 | 配对 |
|---|---:|---:|---:|---:|---:|---:|
| $10^{12}$ |1267|3643|22976761|25|2|2|
| $10^{15}$ |9086|37304|1868262314|73|10|14|
| $10^{18}$ |63672|343974|137746884581|222|55|67|

区间长度含提前按 2、3 整除性排除的值。最大一档截回较小上界，候选集合逐个相同。最大一档的 67 组中，$\ell$ 最大为 31，$F_0$ 最小的参数为
$$
 (r,s,t,\ell)=(106335412520410081,\ 106475201031144967,\ 139788510734886,\ 7),
$$
其 $F_0$ 在 $[1.424240218918,1.424240218922]$ 内。第二小的下界为 $1.605141403872$。所以本篇假设下 **$H\le10^{18}$ 一律有 $B>Q$**。这里的最小值仅指经过两轮过滤的 67 组下界。

另有不需枚举 $r,s$ 的解析论证，见 DENOMINATOR.md。这里保留这一独立的全枚举检验。两路证明共有 (G) 和局部轨道理论前提。
