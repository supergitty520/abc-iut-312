# 选中坏位的原生成元下界可容许任意模域分歧

这是 GENERATOR.md 第 6 和第 8 节的加强。只研究纯数学局部问题，不给 (G) 增加整环输入。用到 LIFT.md 的有限层提升。这里单列新的证明，以便在不采用本篇时，仍可使用原来只涉及较大素数的全局估计。

## 1　命题与记号

沿用 GENERATOR.md 的局部条件。$p\ge11$ 为一个选中坏位的剩余特征，$\ell\ge5$ 为不同的素数，$m=(\ell-1)/2$，$A'=(m+1)/2$。令 $K/F_v$ 为添加全部 $\ell$ 阶扭点的局部扩张，$E=e(K/\mathbb Q_p)$，$f$ 为剩余次数，$d=Ef$，$H=\nu_p(E)$，$v=E\nu_p$。令
$$
 L=(2p)^{-1}\log\mathcal O_K^\times,\qquad
 \theta_j=q^{j^2}\zeta_j,\qquad
 M_0=v(q)=E q_u/(2\ell),\quad a_j=v(\theta_j)/E.
$$
$q$ 是 Tate 参数的 $2\ell$ 次根，$\zeta_j\in\mu_{2\ell}$，$q_u$ 是 Tate 参数的 $\nu_p$ 阶。由 INTEGERS.md 第 3 节，$3\mid M_0,\ \ell\nmid M_0,\ \ell\mid E$，$K$ 包含 $\mu_{6\ell}$。$K/F_v$ 的惯性循环且阶为 $\ell$，在各 $\theta_j$ 上的作用给出 $m$ 个互异非平凡特征。由满 3 阶扭点，乘法约化在 $F_v$ 上已经分裂。

**命题。** 存在同一个局部绝对 Galois 群连续自同构 $\alpha$ 的诱导加性作用，使得
$$
 \boxed{\quad A'(-\nu_p(\alpha1))+
       \frac{1}{m}\sum_{j=1}^m(a_j-\nu_p(\alpha\theta_j))
   \ \ge\ A'-\frac{M_0}{3E} .\quad} \tag{1}
$$
不要求 $p>e(k_u/\mathbb Q_p)+1$。扣去平均 $\frac1m\sum a_j=C q_u$，正好得到 GENERATOR.md 式 (6)。使用 (1) 仍需在所考虑的各位允许 (G) 中的那些自同构。这里不主张仅靠这一局部结果就能处理所有未选中位。

对 $x\ne0$，写 $h(x)=\max\{k\in\mathbb Z:x\in p^kL\}$、$w(x)=p^{-h(x)}x$、$c(x)=v(2p w(x))$，简记 $h=h(1)$、$c_j=c(\theta_j)$。$c_j$ 模 $E$ 两两不同。令
$$
 G_i=\min_{b\ge0}(ip^b-bE),\quad M_{\log}=\log\mathcal O_K^\times,\quad
 C_0=\min v(M_{\log}\setminus\{0\}),\qquad
 \mathcal B(c)=\operatorname{im}\{z\in L:v(2pz)>c\}\subset L/pL .
$$
见 LOCAL.md 第 1–2 节、GENERATOR.md 第 4 节。若前 $k<p$ 层均有 $G_i\le c$ 且 $E\ge p-1$，则 $\mathcal B(c)$ 余维至少 $kf-1$。若 $\mu_p\not\subset K$，没有首项相消，余维至少 $kf$。这里按 $U^1/U^{k+1}$ 计数，$(U^1)^p\subset U^{k+1}$，$k$ 层中至多一层并列，其核维数至多一。

若 $h>0$，有主单位 $u$ 使 $\log u=p^{1-h}$，故 $u^{p^h}=\exp(p)\zeta$，$\zeta$ 为某个 $p$ 幂单位根。与 GENERATOR.md 第 3 节同样，由赋值分别为 $1$ 或 $1/(p^{b-1}(p-1))$ 的右端减一逐层取根得 $p^h\mid E$，即
$$
 0\le h\le H. \tag{2}
$$
这一推导不需要小分歧条件。对任意有限非分歧扩张 $K'/K$，同样有 $h_{K'}(1)\le H$。

## 2　没有 p 次单位根

设 $\mu_p\not\subset K$，写 $M=E/p^h$，则 $\ell\mid M$。由 LIFT.md，可用完整的模 $p$ 本原迹稳定子。先记一个同时避开子空间的估计。

若 $E\ge p-1$，要保证 $\nu_p(\alpha\theta_j)\le a_j$，当 $c_j<C_0+E$ 时，只需让 $\alpha\bar w(\theta_j)$ 避开 $\mathcal B(c_j)$。后者不含 $\bar w(\theta_j)$。将这些 $c_j$ 从小到大排列，对应的子空间严格递降，因为较大阈值对应的本原向量在前一个子空间而不在自己的子空间中。各余维至少依次为 $1,2,3,\ldots$。当 $c_j\ge C_0+E$ 时，统一避开 $\mathcal B(C_0+E)$，余维至少 $4f-1$，由 $G_i\le G_1+E$ 对 $1\le i\le4$ 成立即得。

对固定非零迹纤维或穿孔迹核，落入一个不含整个轨道的余维 $r$ 子空间的比例至多 $\min(1/p,p^{1-r})/(1-p^{2-d})$。这个较宽的写法也适用于后文有 $\mu_p$ 时非例外向量的轨道（删去例外线）。因 $m\le(p^f-1)/2$，上述全部坏比例之和至多
$$
 \frac{2/p+1/(p(p-1))+p^{2-3f}/2}{1-p^{2-d}} .
 \tag{3}
$$
再加一个比例至多 $1/(p(1-p^{2-d}))$ 的事件仍小于 1。

若 $M\ge p$，则 $M=p$ 不可能。$G_1\le p^{h+1}-(h+1)E<-hE$，故 $\mathcal B(-hE)$ 真。若 $M\ge2p$ 或 $f\ge2$，余维至少 2。若 $p<M<2p$ 且 $f=1$，$\operatorname{Tr}(w(1))=M$ 为单位，$w(1)$ 的非零迹纤维张满全空间。因而可同时避开这个子空间和式 (3) 的所有坏事件。这给 $-\nu_p(\alpha1)\ge1$ 且所有末标号无损，已足够。

若 $M<p$，则
$$
 G_i=i p^h-hE\quad (1\le i\le M).
$$
由比较相邻两项可知在 $b=h$ 取到最小值，包括可能的并列。无 $\mu_p$ 时 $C_0=G_1$。$\mathcal B(G_1)$ 余维至少 $f$。若 $f=1$，它含 $w(1)$ 的约化，且该向量迹为单位，因此不含迹核。故对任意本原向量，其迹轨道落入这一坏子空间的概率至多 $1/p$。这里即使 $E<p-1$ 也可直接用 $pL=\mathfrak m$ 的描述。由于 $m+1<p$，存在同一个 $\alpha$ 将上述 $m+1$ 个本原向量送到最低赋值。于是 $-\nu_p(\alpha1)=1-1/M$，对 $\theta_j$ 的收益为 $(c_j-G_1)/E$。

$c_j<G_M$ 的数只能是 $G_1,\ldots,G_{M-1}$，因为主单位第 $i$ 层对数深度就是 $G_i$，且 $G_i$ 严格递增。若没有 $c_j=G_1$，按从小到大排序可见平均收益至少 $A'/M$。若有，平均收益至少 $(A'-1)/M$。后一情形由 $c_j\equiv j^2M_0\bmod E$ 和 $j<p$ 得 $p^h\mid M_0$，故 $M_0/(3E)\ge1/M$。两种情况均得式 (1)。


## 3　含单位根时的第二个深度

本节和接下来的两节可独立使用，只要求 $K/\mathbb Q_p$ 有限，含 $\mu_p$，$p$ 奇，$d\ge4$。于是 $d$ 偶。令
$$
 n=p^w=|\mu_{p^\infty}(K)|,\qquad Q_c=p^s=|\mu_{p^\infty}(K^{\rm tame})|,\qquad 1\le w\le s\le H+1 .
$$
记 $K^{\rm nr}$ 为最大非分歧扩张，$L_{\rm nr}$ 为空间 $L(K')$ 对所有有限非分歧扩张 $K'/K$ 的并。对 $x\ne0$ 令 $r(x)$ 表示 $x$ 在 $L_{\rm nr}$ 中的深度，定义同 $h(x)$。

取 [JW §1.2–1.4](https://epub.uni-regensburg.de/26689/1/jannsen17.pdf#page=5) 的呈示。按 LIFT.md 第 8 节取 $\beta(\tau^i)=1$，并使 $\nu_p(g-1)=w$。这可行，因为 $G_K$ 对 $\mu_{Q_c}$ 的作用经由非分歧商，若 $w<s$，该商的任一生成元作用的模 $p^s$ 值与 1 之差的阶即为 $w$。当 $w=s$ 时取 $g=1+p^s$。于是主单位在对数格中的关系为 $(g-1)z_0+Q_c z_1=0$，$z_1,\ldots,z_d$ 是整基。本原迹 $t$ 是第二坐标乘一个单位，见 LIFT.md 第 6 节。对
$$
 x=a_1 z_1+\cdots +a_d z_d \in L\setminus\{0\}
$$
有如下精确公式，约定 $\nu_p(0)=+\infty$，
$$
 \boxed{r(x)=\min(\nu_p(a_1)+w,\ \nu_p(a_2),\ldots,\nu_p(a_d)).} \tag{4}
$$

### 3.1　Hilbert 符号的坐标

用局部互反把 $V=K^\times/K^{\times n}$ 识别为 $G_K$ 的模 $n$ 交换化。其 $\mathbb Z/n$ 基为 $\Sigma,X_0,\ldots,X_d$，即 $\sigma,x_0,\ldots,x_d$ 的像，因为关系模 $n$ 变成零。后 $d+1$ 项张成主单位像 $W$。固定 $\mu_n$ 与 $\mathbb Z/n$ 的一个同构，记 $B$ 为 $n$ 阶 Hilbert 符号。$B$ 完美交替，每个连续群自同构作用于 $V$ 的矩阵 $M$ 满足 $M^{\mathsf T} B M=\lambda B$，其中 $\lambda$ 是单位。

为说明最后一条并不需要群自同构来自域，记 $C$ 为 $H^1(G_K,\mathbb Z/n)=V^*$ 上的杯积矩阵，$A$ 为 Kummer 映射 $V\to V^*$ 的矩阵。依 [Milne, CFT III 定理 4.4 及注记 4.5](https://www.jmilne.org/math/CourseNotes/CFT.pdf#page=122)，$A^{\mathsf T}CA=B=\pm A^{\mathsf T}$，其中符号依互反约定而定。于是 $B$ 是 $C^{-1}$ 的单位倍。杯积自然性给出 $M C M^{\mathsf T}=\lambda C$，从而有前述公式。

GALOIS.md 第 2 节的 $X_2\mapsto X_2+X_1$ 固定其余所有基向量。固定超平面模 $p$ 不可能全各向同性，其上有配对值为单位的一对，故 $\lambda=1\bmod n$。与各固定向量配对得 $B(X_1,X_i)=0$ 对所有 $i\ne2$，同样 $B(X_1,\Sigma)=0$，所以 $B(X_1,X_2)$ 是单位。对尾部各对的双向剪切给出相同结论，每个尾部基向量只与配偶非平凡配对且该值为单位。同样的结论在模 $p^b,\ 1\le b\le w$ 时也成立。

### 3.2　把 $z_1$ 除以 $p^w$

记 $\chi_{\rm cyc}$ 为真正的 $p$ 进圆分特征。绝对惯性 $I_K$ 的像为 $1+p^s\mathbb Z_p$，因为其驯商的素数因子均异于 $p$ 而 $\mu_p\subset K$，故其像等于野惯性的像。由 $Q_c$ 的定义和 $p$ 奇得此等式。特别是 $\mu_{Q_c}\subset K^{\rm nr}$。在惯性上
$$
 (\chi_{\rm cyc}-1)/p^s\equiv(\log\chi_{\rm cyc})/p^s\pmod {p^w}.
$$
左边是 $\zeta_{Q_c}$ 的 $n$ 阶 Kummer 特征，用 $\zeta_{Q_c n}$ 开根。右边按互反定律是 $t$ 的单位倍，因为主单位上 $\log\chi_{\rm cyc}=\pm\operatorname{Tr}\circ\log$，且像为 $p^s\mathbb Z_p$，故 $\operatorname{Tr}(L)=p^{s-1}\mathbb Z_p$。而由 3.1 节，$X_1$ 的 Kummer 特征限制到 $I_K$ 也是 $t$ 的单位倍。选取对应 $x_1$ 的主单位 $u_1$，故在 $K^{\rm nr}$ 中
$$
 u_1=\zeta_{Q_c}^{b}v_1^{n},\qquad v_1\in U^1(K^{\rm nr})
$$
对某整数 $b$ 成立。取对数可见 $z_1\in p^w L_{\rm nr}$。这就给出式 (4) 中的下界。

### 3.3　反向包含

若 $x\in L\cap p^a L_{\rm nr}$，取主单位 $u\in K,\ v_0\in K^{\rm nr}$，$\log u=2p x$，则 $u=\zeta v_0^{p^a}$，$\zeta\in\mu_{Q_c}$。若 $1\le a\le w$，上面的 Kummer 描述说明 $u$ 模 $p^a$ 的配对在 $W$ 上是 $t$ 的倍数。它与 $X_1$ 及各尾部基向量配对为零。因此 $u$ 的第二坐标和全部尾部坐标模 $p^a$ 都为零，投影后 $x\in\mathbb Z_p z_1+p^a L$。

若 $a>w$，设 $\phi$ 为 Frobenius。$\phi(v_0)/v_0$ 的对数为零，因而在 $\mu_{Q_c}$ 中。映射 $\phi-1$ 在 $\mu_{Q_c}$ 上的像是它的 $p^w$ 次幂子群。故 $v_0^{p^w}$ 乘一个扭子即可被 $\phi$ 固定，因而在 $K$ 内。于是 $x/p^{a-w}\in L\cap p^w L_{\rm nr}$，再用上一段即得
$$
 L\cap p^a L_{\rm nr}=p^{\max(0,a-w)}\mathbb Z_p z_1+p^a L\qquad(a\ge0).
$$
这也证明非零元素的深度有限，得式 (4)。若 $\mu_p\not\subset K$，则 $\phi-1$ 在 $K^{\rm nr}$ 的 $p$ 幂单位根上可逆，同理直接给出 $r(x)=h(x)$。


## 4　两个可提升的代换

这里的 $d$ 偶、$d\ge4$，$\mu_p\subset K$。以下两种代换都来自绝对 Galois 群的连续自同构。需要保留模 $Q_c$ 的指定条件，并且在 $w=s$ 时还需要知道某一系数的下一位。

### 4.1　离开直线

在 LIFT.md 第 2 节的每个有限驯层，用那里的 $D,V=D/D_2,W=D_2/D_3,A,I$。本节临时重用记号 $V,W,X_i$，$X_i$ 为 $x_i$ 在 $D/D_2$ 的像。记 $e_I$ 为平均投影，$R=\mathbb Z/Q_c$，$r_0=(\sigma-g)e_I\in R[A]$，星号按 $a^*=\chi(a)a^{-1}$。取
$$
 X'_1=X_1+r_0 X_3,\qquad X'_4=X_4-r_0^*X_2,\qquad
 X'_i=X_i\quad(i\ne 1,4).
$$
令 $\sigma,\tau$ 不动。交换子在 $W_{A,\chi}$ 中的增量为
$B(r_0X_3,X_2)-B(X_3,r_0^*X_2)=0$，幂项的增量来自 $r_0P_{Q_c} X_3$，其在特征余商也为零。故只需沿 $W$ 更改 $x_0$ 的提升即可得首次满射。满射性可由 $X'_2,X'_3$ 不变、先复原 $X_1,X_4$ 和 Frattini 性质看出。

按 LIFT.md 第 4–5 节提升到自同构 $\alpha_0$，**这里在每个指定的有限驯层保留整个 $X/D_2$ 上的投影**。因为高层提升保留这一条件，且 $F$ 扩大时 $e_I$ 归到小层的平均投影，星号与群环投影相容，故任意有限多个条件都在某个共同高层可解。紧性给出同时解。在主单位对数格上取增广得到
$$
 \alpha_0 z_1\equiv z_1+(1-g)z_3,\qquad
 \alpha_0 z_4\equiv z_4\pmod{Q_cL},
$$
其余 $z_i$ 不变模 $Q_cL$，因为 $r_0^*=g e_I(\sigma^{-1}-1)$ 在 $R[A]$ 中。特别是 $\alpha_0$ 模 $pL$ 等于恒等。

还需证明 $\alpha_0 z_1$ 的 $z_3$ 系数的阶**恰为 $w$**，包括 $w=s$。为此取
$$
 \Lambda=\mathbb Z_p[\epsilon]/(\epsilon^2),\qquad
 \Pi=\Lambda\rtimes\mathbb Z_p,
$$
其中 $b\in\mathbb Z_p$ 对加法群 $\Lambda$ 乘 $1+b\epsilon$。由 JW 关系，$\sigma\mapsto(0,1)$、$x_3\mapsto(1,0)$、其余生成元映到单位元定义连续同态 $G_K\to\Pi$。取 $\Lambda$ 坐标的常数项给出第三个主单位坐标，在野惯性上正是 $z_3$ 系数。把两个分量都模 $Q_c$ 后，此同态经某层 $X/D_2$ 分解。事实上选 $F$ 使第二分量模 $Q_c$ 经 $A$ 分解，$G_F$ 就映进指数整除 $Q_c$ 的加性子群。

记 $\alpha_0 x_i$ 的像为 $(b_i,0)$。由于指定了这些投影，$\alpha_0$ 在 $G_K/P$ 上恒等。$\alpha_0\sigma$ 在 $\Pi$ 中的像为 $(b,1)$，其中 $b$ 无须为零。其共轭作用仍为乘 $1+\epsilon$。$\alpha_0\tau$ 的像为单位元，因为 $\tau$ 为 pro-$p'$ 元，$\Pi$ 为 pro-$p$ 群。由有限投影和未截断关系，在 $\Lambda$ 中有
$$
 b_0\equiv0,\quad b_1\equiv 1+\epsilon-g\pmod{Q_c},\qquad
 (1+\epsilon-g)b_0=Q_c b_1.
$$
最后一个等式是**未截断**关系，$\tau$ 的像为 1，交换子在加性群中消失，$\langle x_0,\tau\rangle$ 的像为 $b_0$。写 $b_0=Q_c(c_0+c_1\epsilon)$，消去 $Q_c$ 后比较一次项得 $c_0+(1-g)c_1\equiv1\bmod Q_c$，故 $c_0$ 为单位。常数项 $(1-g)c_0$ 的赋值正是 $w$，证毕。

### 4.2　改变直线上的标量

取任意正整数 $u$，$p\nmid u$。可实现 $\beta_u$ 使其在 $L/Q_cL$ 上将奇数下标的 $z_i$ 乘 $u$ 而保持偶数下标的 $z_i$（此处 $1\le i\le d$）。首次提升时将 $x_0$ 也取 $u$ 次幂，驯生成元固定。在 $V$ 中 $\sigma X_0=g e_I X_0$，所以 $X_0=e_I X_0$。在 $D/D_3$ 中 $x_0$ 的各个 $\tau$ 共轭同模 $D_2$，因而相互交换。此处 $\langle x_0,\tau\rangle=(x_0\tau)^\varpi$，用趋向 $\varpi$ 的非负整数幂，最终杀掉素于 $p$ 的 $\tau$，遂有 $\langle x_0^u,\tau\rangle=\langle x_0,\tau\rangle^u$。故野关系右端各因子取 $u$ 次幂，这些因子除首项外都在 $D_2/D_3$，与首项交换。左端也取 $u$ 次幂。满射及后续提升同上。

## 5　单个输入的精确轨道

本节先取奇 $p$、$d\ge3$，第 9 节补完 $d=1,2$。对 $0\ne x\in L$ 有
$$
 \boxed{\operatorname{Aut}(G_K)x=
 \{y\in L\setminus\{0\}: t(y)=t(x),\ h(y)=h(x),\ r(y)=r(x)\}.} \tag{5}
$$
先看必要性。前两项已知不变。非分歧扩张的各层都是特征的。事实上在 LIFT.md 第 7 节的驯商中，导群的闭包为 $(p^f-1)I_{\rm tame}$，故 $I_{\rm tame}$ 是交换化中扭子群的原像。非分歧商 $\widehat{\mathbb Z}$ 的各有限指数子群特征。于是可将 $\alpha$ 限制到各有限非分歧层的绝对群。交换化的转移与此限制相容，[局部互反下](https://www.jmilne.org/math/CourseNotes/CFT.pdf#page=116)正是 $K^\times\hookrightarrow K'^\times$，在对数格上是 $L\hookrightarrow L(K')$。因而 $r$ 也不变。

以下证明充分性。先说明纯剪切的整数版本。GALOIS.md 第 2 节的剪切在格上的任意 $\mathbb Z_p$ 次幂都可用，因为有限生成 profinite 群的自同构群紧，整幂取极限即可。也可对所有给定精度取普通整数参数，用模有限商的紧性得到一次共同提升。尾部各对的双向剪切在本原向量上传递。具体地，选有单位系数的一对，以 $\mathrm{SL}_2(\mathbb Z_p)$ 把它化为 $(0,1)$。对另一对以对内剪切使其成 $(c,0)$，用跨对剪切的 $-c$ 次幂将它消去。对中无单位时，先把共同的 $p$ 幂提出再作同一消元。换对可用对交换，或先在空对中造出单位系数再消去旧对。

偶数次时，固定第二坐标 $b$，在去掉第一坐标后仍本原的向量上传递。若 $b$ 是单位，跨对剪切及尾部换基可加上任意尾部，产生的第一坐标误差用 $z_2\mapsto z_2+c z_1$ 修正。若 $b$ 非单位，把本原尾部化为 $z_4$，用跨对剪切将第一坐标增加任意 $c$ 的同时会产生 $cb z_3$，用对内剪切即可复原尾部。

若 $\mu_p\subset K$，令 $h=h(x),r=r(x)$。由式 (4)，除第一坐标以外的系数最低阶 $k$ 满足 $k\ge r$。若 $k>r$，必有 $r=h+w$。用第 4.1 节的 $\alpha_0$，便由 $z_3$ 系数知可令 $k=r$，同时不改变第一坐标模 $p^r$。对 $x,y$ 都作此规范化。若 $r>h$，二者第一坐标的阶皆为 $h$，且 $r-h\le w\le s$，可用 $\beta_u$ 使两第一坐标模 $p^r$ 相同。若 $k$ 因此变大，再用一次 $\alpha_0$ 恢复 $k=r$。若 $r=h$，同余自动成立。现在把这两个向量写成
$$
 a z_1+p^r x',\qquad a z_1+p^r y'.
$$
$x',y'$ 第二坐标相同，去掉第一坐标后仍本原。由前段的纯剪切可互达，并且这些剪切固定 $z_1$。

若 $\mu_p\not\subset K$，则 $r=h$。除去 $p^h$ 后，若 $d$ 偶，用 LIFT.md 的模 $p$ 迹稳定子分别使两向量在去掉第一坐标后仍本原，再用上面的纯剪切。若 $d$ 奇，第一坐标为迹乘单位，先以模 $p$ 迹稳定子令尾部本原，用尾部剪切即可。至此式 (5) 得证。$d=1$ 时迹已决定整个向量。本节不声称此论证覆盖 $d=2$。

同一证明还给出
$$
 \sum_{\alpha}\mathbb Z_p(\alpha x-x)=
 \ker t\cap p^{h(x)}L\cap p^{r(x)}L_{\rm nr}.
 \tag{6}
$$
上界由三个不变量即得。对含 $\mu_p$ 的情况，规范至 $k=r$ 后，纯剪切轨道差已张满 $p^r\ker t$，由上述传递性模 $p$ 取差及 Nakayama 引理即得。若 $r>h$，再取 $\beta_2$ 的差即得第一坐标上的 $p^h\mathbb Z_p z_1$，参看第 3.3 节。无 $\mu_p$ 时模 $p$ 迹稳定子已足够。

式 (5) 只刻画**单个**输入。给所有标号选择同一个自同构时，还要另证同时性。


## 6　含单位根时选中位估计的证明

回到第 1 节的条件，假设 $\mu_p\subset K$。用 $Z=\mathbb F_p\bar z_1$ 表示例外线。由 GENERATOR.md 第 2 节的论证，任何域自同构在 $Z$ 上按模 $p$ 圆分特征 $\chi$ 作用。这也覆盖 $\chi$ 在相关子群上平凡的情形。下文 $\tau_0$ 是 $K/F_v$ 的 $\ell$ 阶惯性生成元，区别于 JW 的驯生成元。

**$\chi(\tau_0)=1$ 时。** 因 $\mu_p$ 在 $K/F_v$ 的非分歧部分中，
$$
 E\ge \ell(p-1)p^H .
$$
每个 $\bar w(\theta_j)$ 都不在 $Z$，因为 $\tau_0$ 的轨道和等于零，而在 $Z$ 上轨道和是乘 $\ell$。根据式 (2)、(4) 得 $r=r(1)\le H$。用一次 $\alpha_0$ 或恒等，如第 5 节规范化，令
$$
 1\ \mapsto\ a z_1+p^r x',\qquad x'\in\langle z_2,\ldots,z_d\rangle\ \text{本原}.
$$
这一步在 $L/pL$ 上为恒等，所以没有改变各 $\bar w(\theta_j)$。

再均匀取纯剪切群在模 $p$ 的像，其中每个元素任取一个由纯剪切给出的提升 $\gamma$。这些提升都固定 $z_1$。对末标号照用式 (3)。为控制 1，置 $c=4p^{r+1}-(r+1)E$。$\mathcal B(c)$ 的余维至少 $4f-1$，因为 $G_i\le ip^{r+1}-(r+1)E$。若两个提升都使
$$
 v\big(2p(a z_1+p^r\gamma x')\big)>rE+c,
$$
则它们作用于 $\bar x'$ 的差在 $\mathcal B(c)$ 内。因此这些坏像在同一个仿射平移内，比例至多 $p^{2-4f}/(1-p^{2-d})$。加式 (3) 仍小于 1。取一个同时成功的选择，则所有末标号无损，且
$$
 \nu_p(\alpha1)\le -2+4p^{r+1}/E\le -2+4p/(\ell(p-1))\le-1.
$$
得式 (1)。

**$\chi(\tau_0)\ne1$ 时。** 这时 $\ell\mid p-1$，$\mu_\ell\subset\mathbb Q_p$，$m+1<p$，且 $\bar w(1)\notin Z$。以下凡是逐一可由纯剪切达到的赋值上界，都可用 GENERATOR.md 第 4.4 节的多项式法同时达到。每个剪切使用独立参数，将所有逐个输入的剪切串依次相连，每个输出在每个参数上的次数至多一。把各输出除以各自系数的最低赋值幂后约化，它们的乘积非零且逐变量次数至多 $m+1<p$，故可在剩余素域网格上取到非零值。允许个别输入只以恒等达到其原有赋值。

记 $N=p-1,\ M=E/(Np^h)$。若 $M\ge2$，如 GENERATOR.md 第 7 节，用 $\mathcal B(-hE)$。当 $p\mid M$ 时前四层已给余维至少 3。否则第 1 层不并列且 $G_1<-hE$，余维至少 $f$。若 $f=1$，则 $\operatorname{Tr}(w(1))=NM$ 是单位，轨道张满，故也可避开。这给 $-\nu_p(\alpha1)\ge1$，末标号无损即可。

只剩 $E=Np^H,\ h=H$。取 $k=1$ 当 $f>1$，$k=2$ 当 $f=1$。此时
$$
 G_i=ip^H-HE\qquad(1\le i\le N).
$$
$\mathcal B(G_k)$ 真且不含整个迹核。确实，余维至少 $kf-1$，若该下界为 1，则 $f=1$ 或 2，$w(1)$ 的迹为单位且 $v(2pw(1))=(1-H)E>G_k$。因此每个模 $p$ 非例外本原向量都可由纯剪切移到 $v(2pz)\le G_k$。这给普通因子收益至少 $1-k/N$，每个非例外末标号收益至少 $(c_j-G_k)/E$，也可改用零作下界。

设 $\pi$ 为一致化元，$\eta=\overline{\tau_0\pi/\pi}$，其阶为 $\ell$。由 $\zeta_p-1$ 的深度为 $p^H$，有 $\chi(\tau_0)=\eta^{p^H}=\eta$。在 $\theta_j$ 上的特征模 $p$ 是 $\eta^{M_0j^2}$。所以至多有一个候选例外，条件为 $M_0j^2\equiv1\bmod\ell$。将这样的候选全部略去，给其收益零，余下的标号集合记为 $S$。

- 若 $p^H\mid M_0$，令 $t_0=M_0/(3p^H)\ge1$，$b_j$ 为 $3t_0j^2$ 模 $N$ 的最小非负余数。它们非零且两两不同。$c_j\equiv b_j p^H\bmod E$ 且 $c_j\ge G_1$，故 $c_j\ge G_{b_j}$。为证式 (1)，只须
$$
 \sum_{j\in S}(b_j-k)\ge m(kA'-t_0). \tag{7}
$$
当 $k=1$，删去候选后不能留有 $b_j=1$，剩余至少 $m-1$ 项，故左端至少 $m(m-1)/2$，足够。当 $k=2$，$6\ell\mid N$，所有 $b_j$ 为 3 的正倍数，故左端至少 $(m-1)(3m-4)/2$。$m\ge7$ 时这不小于 $m^2$。$m<7$ 只须验 $\ell=5,7,11,13$，$1\le t_0\le m$，用模 $6\ell$ 的余数给 $b_j$ 作下界。按此顺序各行左端最小值为 $11,36,79,119$，各自均大于 $m^2$。详见 wild_check.py。
- 若 $p^H\nmid M_0$，则 $j<p$，故 $c_j$ 不是 $p^H$ 的倍数。对 $j\in S$，$2p w(\theta_j)$ 是主单位的对数，且在 $\tau_0$ 下属某个 $\mathbb Z_p^\times$ 值特征 $\psi_j$，其模 $p$ 约化不是 $\eta$。在主单位群上用投影 $\ell^{-1}\sum_{i=0}^{\ell-1}\psi_j(\tau_0)^{-i}\tau_0^i$，其作用按 $\mathbb Z_p$ 模结构理解。它保持该对数不变，并使所取原像落在 $U^2$，因为 $U^1/U^2$ 上作用为 $\eta$。第 $i=2,\ldots,N-1$ 层的对数没有并列，深度为 $G_i$，均为 $p^H$ 倍数。第 $N$ 层以及更深处对数深度至少为 $G_N$。故 $c_j\ge G_N$。留下的标号合计收益至少 $(m-1)(N-k)/N$，而 $(m-1)(N-k)\ge mkA'$ 由 $N\ge2\ell$（$k=1$）或 $N\ge6\ell$（$k=2$）直接得到。

这证明式 (1) 的全部情形。特别地，在条件 (G) 下可以去掉选中坏位上 $p>e_u+1$ 的要求，只需 $p\ge11$。取 $\alpha$ 时不曾更换第一个区域为整个对数壳。


## 7　为什么未选中位仍有障碍

有无穷多组符合 [IUT I 定义 3.1](https://www.kurims.kyoto-u.ac.jp/~motizuki/Inter-universal%20Teichmuller%20Theory%20I.pdf#page=61) 算术条件的例子，使未选中位的原生成元上
$$
 -\min_\alpha\nu_p(\alpha 1)=0,\qquad
 b_u-t_0/3-t_1/2-t_\infty/(6\ell)=1-1/p .
$$
这里 $b_u$ 指 HEIGHT.md 第 4 节的表达式，真正野分歧不同理想给出的贡献更大。故 GENERATOR.md 式 (8) 若同时去掉 $p>e_u+1$ 和对野分歧的修正，连单个素数上的弱化版都不成立。以下缺口随 $\log p$ 无界。

取素数 $p>31,\ p\equiv1\bmod342$，其有无穷多个。令 $u^p=1+p$，$k=\mathbb Q(u)$。把多项式平移 1 后在 $p$ 处为 Eisenstein 多项式，故 $k$ 次数为 $p$，在此处唯一一位且全分歧。于 3 和 19 都有 $u\equiv2$ 的一次素位，由 Hensel 引理得到。取正整数 $a$，使 $a\equiv1\bmod 3p$ 且 $au\equiv3\bmod19^2$ 于上述一次素位。设
$$
 T=a u,\qquad \mathcal E:y^2=x^3+x+T,\qquad
 J=6912/(4+27T^2),\qquad F=k(i,\mathcal E[30]),\quad \ell=11.
$$
$J$ 生成 $k$，这是因为 $u$ 的次数为奇数而 $J$ 决定 $u^2$。$F/k$ 正规且次数素于 11。用 [IV 命题 1.8](https://www.kurims.kyoto-u.ac.jp/~motizuki/Inter-universal%20Teichmuller%20Theory%20IV.pdf#page=19) 的满扭点判据，曲线在 $F$ 处处半稳定。上述 19 位有 $4+27T^2\equiv247=13\cdot19\bmod19^2$，从而 $J$ 有一阶极点，选择这一位为唯一选中坏位。到 $F$ 后极点阶仍素于 11。19 处给出非平凡幺幂元，3 处好约化且点数为 4，迹为零，$X^2+3$ 模 11 不可约。因此像包含 $\mathrm{SL}_2(\mathbb F_{11})$，限制到 $F$ 后仍包含它，论证同 GALOIS.md 第 4 节。$J$ 非有理排除 [Explicit estimates 命题 2.1](https://www.kurims.kyoto-u.ac.jp/~motizuki/Explicit%20estimates%20in%20IUTeich.pdf#page=21) 所列全部例外。几何商、尖点和坏位提升可同 GALOIS.md 第 4 节选择。

在 $p$ 处，$T\equiv1$，$4+27T^2\equiv31$，曲线有好约化，$J,J-1728$ 都为单位。所有所加扭点及 $i$ 的扩张都非分歧，所以 $K=F(\mathcal E[11])$ 在此处完备后 $E=p$。主单位的对数最低阶至少为 $G_1=0$，即 $pL\subseteq O$。又
$$
 \log u=\log(1+p)/p \in\mathbb Z_p^\times ,
$$
故 $1\in pL$。任何允许的局部群自同构都保持 $pL$，所以 $\alpha1$ 都是整数，恒等时取到零阶。另一方面 $e_u=p$，甚至用定义多项式的导数 $p u^{p-1}$ 可知不同理想指数恰为 $p$。归一判别式在此处贡献 $\log p$，而原生生成元轨道仅给零。

样本 $p=2053,\ a=1034713$，19 处取 $u\equiv249\bmod361$。可运行 python3 -B wild_check.py 核对算术。**这不是原推论 3.12 的反例。** 其他位置可有补偿，且原文若允许起点有普通整数倍或整个壳，局部下界本身也会改变。


## 8　选中位包括 3、5、7

[定义 3.1(b)、(c)](https://www.kurims.kyoto-u.ac.jp/~motizuki/Inter-universal%20Teichmuller%20Theory%20I.pdf#page=61) 排除了 2 和 $\ell$。式 (1) 可扩展到全部剩余的选中位，条件仍为该位允许 (G) 的像。$p=3$ 时可用满 2 阶扭点和满 3 阶扭点，分裂性也可由 Tate 表示的模 3 商判断。以下只需 $\ell$ 阶惯性及其在参数根上的作用，该结论在无分歧扩张到分裂时不变。GENERATOR.md 第 2、8 节所用例外线和传递性证明只要求 $p$ 奇且 $d\ge6$，这里 $E\ge\ell$，$f\ge2$，故也适用。

当 $p=5,7$ 时 $\ell\nmid p-1$，故 $f\ge2$。若无 $\mu_p$，第 2 节情形 $M<p$ 只在 $p=7,\ell=5,M=5$ 可能，仍有 $m+1<p$。式 (3) 在 $f\ge2$ 时加一个坏比例仍小于 1。若有 $\mu_p$，$\chi(\tau_0)=1$，第 6 节的 $4p\le \ell(p-1)$ 成立，且 $4<p$，故论证原样适用。

若 $p=3$，必有 $\mu_3\subset K$，且 $f\ge3$，因为 $3^i-1$ 在 $i=1,2$ 时没有阶至少为 5 的素因子。仍为 $\chi(\tau_0)=1$。第 6 节普通因子改用
$$
 c=2p^{r+1}-(r+1)E ,
$$
余维至少 $2f-1$，达标即给 $\nu_p(\alpha1)\le-1$，因为 $2p\le\ell(p-1)$。相应坏比例至多 $p^{2-2f}/(1-p^{2-d})$。对 $c_j\ge C_0+E$ 用 $\mathcal B(C_0+E)$，因 $G_2\le G_1+E$，余维至少 $2f-1$。剩下的末标号仍按 $c_j$ 递增，其相应余维从至少 $f-1$ 严格递增，因为 $c_j\ge G_1$。故所有坏比例的和至多
$$
 \frac{(1+m)p^{2-2f}+p^{2-f}/(1-p^{-1})}{1-p^{2-d}}<1 .
$$
末不等式用 $m\le(p^f-1)/2,\ f\ge3,\ d\ge10f$。从而在每个选中位上可同时控制所有标号，且无须扣除任何小素数误差。这个加强不触及第 7 节的未选中位障碍。


## 9　补足二次扩张

若 $d=2$ 且没有 $\mu_p$，LIFT.md 第 9 节已得完整的整迹稳定子。若有 $\mu_p$，必为 $p=3,\ w=s=1$。此时第 3 节的 Hilbert 符号证明仍适用，因为 $X_2\mapsto X_2+X_1$ 的不动超平面有维数三，在四维辛空间中不可能全各向同性。此处没有尾部。

取第 4.2 节的 $u=1+p$。仍使用 LIFT.md 的分次，此时 $Q_c=p$。该代换在 $X/D_4$ 中已满足关系。事实上模 $D_4$ 时，$x_0$ 的各个 $\tau$ 共轭模 $D_2$ 一致，彼此交换子的值都在 $D_3/D_4$ 中，对 $D$ 中心且指数整除 $p$。在计算 $\langle x_0^u,\tau\rangle$ 时，先取被 $\tau$ 的阶整除的非负整数次幂趋于 $\varpi$，比较共轭元乘积的 $u$ 次幂与各个共轭元 $u$ 次幂的乘积，误差指数为 $\binom{u}{2}$ 的倍数，故消去。又
$$
 [x_1^u,x_2]\equiv [x_1,x_2]^u \pmod {D_4}
$$
因为二重交换子的指数同样为 $\binom{u}{2}$。右边首项与 $x_1^p[x_1,x_2]$ 的交换子也在 $D_3/D_4$，故对整个右端取 $u$ 次幂时没有额外项。这样左、右两端都取 $u$ 次幂。由 LIFT.md 第 4 节从 $i=3$ 开始，保留 $X/D_3$，得到迹核上的标量 $1+p\bmod p^2$。它的幂在 $1+p\mathbb Z_p$ 中稠密。由紧性和第 4.2 节其余单位剩余类的代换，核上的任意单位标量均可实现。$z_2\mapsto z_2+c z_1$ 可实现所有附加平移，故作用仍是完整的整迹稳定子。

由此式 (5)、(6) 覆盖每个奇素数及每个有限局部次数。三项不变量中的 $r$ 在二次情形由 $t,h$ 决定。若无 $\mu_p$ 则 $r=h$，若有则 $r=\min(h+w,\nu_p(t(x)))$。式 (6) 在 $d=2$ 时也可用 $x=p^h(a z_1+b z_2)$ 直接验证，$b$ 为单位时用平移，否则 $a$ 为单位用核方向的标量 2 取差。$d=1$ 时核为零。
