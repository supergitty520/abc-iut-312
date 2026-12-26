# 把原生次数置入 OpenAI 有限障碍定理

[English](OBSTRUCTION.md) · **简体中文** · [中文索引](README.zh-CN.md) · [研究报告](REPORT.zh-CN.md) · [复算说明](REPRODUCING.zh-CN.md)

本篇区分一项可以真正调用 OpenAI 定理的否定结果、一项相反方向的有限插值结果，以及两者和推论 3.12 之间尚缺的推理。以下以 [OpenAI《The abc conjecture》定理 2.1 原稿](https://github.com/openai/math/blob/main/preprints/The-abc-conjecture-December-11-2026/build/main.tex#L724-L850) 为引用定理。参看 [MIT 汇集的核验信息](https://math.mit.edu/~drew/abc/)。本文对该定理的使用独立于其最终的 abc 应用。

## 1　由同一条曲线给出任意长的表

固定 [RAW.zh-CN.md](RAW.zh-CN.md) 的 B 组，设 $`D_J>1`$ 是有理数 $`J`$ 在既约形式的正分母。以其全部极点为坏位，记
```math
 m_i=(\ell_i-1)/2,\qquad b_i=\sum_{j=1}^{m_i} j^2=\ell_i(\ell_i^2-1)/24.
```
选任意递增而无界的可用辅助素数 $`\ell_i`$。在 [FAMILY.md](FAMILY.md) 第 2 节的像论证中，只要删去有限个素数，即可去掉 $`\ell_i`$ 的上端点。具体地删去小于 $`3800000000`$ 的素数、方程的坏素数和分母素数、$`2,3,5,7,P,R`$、整除某个非零极点阶的素数及其余不满足指定好约化坐标条件的素数。保留下来的 $`\ell_i`$ 处有好约化，见证公因数小于 $`\ell_i`$，在 $`P`$ 处仍有非平凡幺幂元。初始数据采用 [FIELDS.md](FIELDS.md) 中的 Legendre 读法。这一步既不要求在所有坏位有 $`e\le p-2`$，也没有将 RAW.zh-CN.md 的负差额推广到无界的 $`\ell_i`$。即使完全撇开初始数据的争议，以下定理对任何固定正整数 $`D_J>1`$ 和这样的指数序列都成立。

按 [ACTION.md 第 1 节](ACTION.md) 的原生读数，
```math
 Q_i=-\frac{\log D_J}{2\ell_i},\qquad
 \eta_i=\frac{b_i}{m_i}Q_i.
```
乘以 $`-2\ell_i m_i`$，再指数化得到两个正整数。把两者放在两个分离的行块内，取
```math
 H_i=b_i\log D_J,\quad
 S_{i,1}=D_J^{m_i T}\binom10,\qquad S_{i,2}=D_J^{b_i T}\binom01.
 \tag{1}
```
原文所比较的全纯包体积为 $`B_{\Theta,i}`$，这里的 $`\eta_i`$ 只计入原生乘法。式 (1) 是本文选择的编码。它准确保留两个有符号次数，但主动丢掉了区域、局部标号间的关联和取包次序。

## 2　统一的固定维数证书不可能

固定 $`s\ge2,\ T_0\ge1,\ C_*\ge1,\ \rho>0`$。设每个输入有 $`f`$ 个整数坐标 $`z_i`$，$`f`$ 有固定上界 $`F`$，并且
```math
\log\max(1,\|z_i\|_\infty)=o(H_i).
```
例如把 $`\ell_i`$ 和它的若干固定整系数多项式作为坐标满足此条件。将各整数用整数映射送进长度 $`s`$ 的 Witt 向量，写 $`P_p=p^{s-1}`$，取 $`J_0=\lfloor\rho TP_p\rfloor`$。本篇 $`p`$ 是检验素数，可以远大于表中所有辅助素数。

**断言。** 不能对该无穷序列的每个有限子表、所有充分大的 $`T_0`$ 的倍数 $`T`$ 和任意大的检验素数 $`p\equiv1\bmod4`$，在同一个 $`p`$ 上为表中每个目标 $`i_*`$ 都找到一行加权次数不超过 $`C_*TP_p`$ 的标量多项式 $`G`$，使
```math
 G(S_{i,1}-S_{i,2})\equiv0\quad\text{在所有 }z_i,\qquad
 GS_{i_*,1}\equiv1\quad\text{在 }z_{i_*}.
 \tag{2}
```
这里同余是 Witt 加法平移后增量的加权次数穿过 $`J_0`$ 的形式 jet 等式。不同目标允许不同的 $`G`$。等价地，能选出一个有限子表，对任意大的可用 $`T`$，所有足够大的 $`p\equiv1\bmod4`$ 都至少有一个目标失败，门槛可依赖该表和 $`T`$。

**证明。** 可取 $`K=\mathbb Q(i)`$。两列都是非零整列，分离支撑，$`r=2,d=1,b_0=2`$，取 $`A_0=2`$。无穷处对数最大值为 $`TH_i`$，最小值为 $`m_iT\log D_J`$，在有限处对最小值的归一化求和给 $`-b_iT\log D_J`$。故全局最小值之和为
```math
 -(b_i-m_i)T\log D_J\le-\tfrac12TH_i .
```
于是可固定 $`\zeta=1/2`$。取定理要求的充分大 $`k`$，再取 $`F,A_0`$ 给出的 $`N,H_{\min},\Lambda`$。由输入增长条件和 $`H_i`$ 无界，递归抽取 $`N`$ 行，满足 $`H_1\ge H_{\min}`$、$`H_{i+1}\ge\Lambda H_i`$ 及 $`\|z_i\|_\infty\le\exp(2H_i/k)`$。定理条件 (i)、(ii) 都已成立，故 (iii) 失败。这里的 $`G`$ 及两列都在素域上讨论。对 $`K=\mathbb Q(i)`$，无分歧一次位置恰对应 $`p\equiv1\bmod4`$，未对惰性素数作结论。也可以把 $`K`$ 换成该子表各自数域的全虚合成域，同时把素数条件换成该域上存在无分歧一次位置。定理中的表长、起点与间隔独立于这个域。证毕。


## 3　任意给定有限表有低维显式解

对任意 $`N\ge2`$，令 $`f=\lceil\log_2N\rceil`$，每一行给不同的二进向量。只使用每个 Witt 向量的第零槽。任取 $`p\nmid D_J`$，在 $`\mathbb F_p[X_1,\ldots,X_f]`$ 中置
```math
 t_j=X_j^2-X_j,\quad I=(t_1,\ldots,t_f)=\bigcap_{x\in\{0,1\}^f}\mathfrak m_x .
```
最后一个等号可由逐变量除法及多重一次多项式在立方体上的唯一性证明。各极大理想两两互素，因此
$`I^{J_0+1}=\bigcap_x\mathfrak m_x^{J_0+1}`$。
由中国剩余定理，可以任意指定所有顶点的 $`J_0`$ 阶普通 jet。利用 $`X_j^2=t_j+X_j`$ 约化，商空间由 $`X^\epsilon t^a`$ 张成，其中 $`\epsilon_j\in\{0,1\}`$、$`|a|\le J_0`$。每一组 jet 因而都有次数至多 $`2J_0+f`$ 的代表。

取目标点处的 jet 为常数行
```math
 (D_J^{-m_{i_*}T},\,D_J^{-b_{i_*}T}),
```
其余点全部为零。第零槽的 Witt 加法等于普通加法，权为 1，所以恰满足 (2)。只要 $`C_*>2\rho`$，对充分大的 $`TP_p`$ 次数就足够。任意满列秩且分块的探针也可以如此做，只需换成目标处各自的左逆，避开降秩素数。

这个维数在二进编码中是最小的。若两行同码，取第一行为目标，单看两处的常数项，强制 $`D_J^{(b_i-m_i)T}=D_J^{(b_{i'}-m_{i'})T}\bmod p`$。两边是互不相等的正整数，固定 $`T`$ 时只有有限个可能的 $`p`$。特别地，同一条曲线若只用不随辅助素数变化的编码，第二个标签就可能失败。

若限定只用第零槽，且 $`\rho=1`$，则两行不同的标签还要求次数至少 $`2J_0+1`$。固定 $`T`$，去掉有限个坏素数，将 $`G`$ 作用在第二行的列差上，沿第一个标签到第二个标签的仿射直线限制。在首点得到一个非零常数 jet，在另一点为零 jet。归一化后有
```math
 g=1\bmod X^{J_0+1},\qquad g=0\bmod (1-X)^{J_0+1}.
```
除去 $`(1-X)^{J_0+1}`$ 后，第 $`J_0`$ 次系数为 $`\binom{2J_0}{J_0}=\binom{2T}T\bmod p\ne0`$，因为 $`J_0=Tp^{s-1},p>2T`$。高槽有 Witt 进位，不能对使用高槽的多项式照搬直线证明。

## 4　原定理直接给的最坏维数下界

用 [原文第 834–850 行](https://github.com/openai/math/blob/main/preprints/The-abc-conjecture-December-11-2026/build/main.tex#L834-L850) 的定量选取。固定初始参数、充分大的常数 $`B_0`$（原文的 $`B`$）和随后选定的 $`k`$。取 $`Q_0`$ 为不小于 $`\max(2,F)`$ 的最小 2 幂，$`n=Q_0^2`$，则
```math
N_F=\lceil\exp(1000nB_0)\rceil\le\lceil\exp(4000B_0F^2)\rceil .
```
对充分大的 $`N`$，选 $`F=\lfloor\sqrt{\log N/(4000 B_0)}\rfloor`$，先定相应的 $`H_{\min}`$ 与 $`\Lambda`$，再取 $`N`$ 个充分分离的辅助参数。前 $`N_F`$ 行排除所有维数 $`f\le F`$、满足 $`\|z_i\|_\infty\le\exp(2H_i/k)`$ 的整数编码。即使编码在看到表以后才选，也无法避免这个结论。对这些最坏表，直接引用原文得到一般整数小坐标编码的下界 $`\Omega(\sqrt{\log N})`$，而 $`C_*>2\rho`$ 时上节给出 $`O(\log N)`$ 上界。

## 5　与推论 3.12 的逻辑距离

原推论是关于单一初始数据经过全部不确定性和全纯包处理以后的体积不等式。原文没有要求存在 (1) 这种编码的跨参数 jet，也没有声称 $`B_\Theta=\eta`$。因此第 2 节排除的是一种具体加强版的统一比较，不排除其他编码、随表长增加维数的构造或单点方法。第 3 节反过来说明，在有限表上得到一份证书也不能证明其来自局部 Kummer 箭头，更不能证明单个输入的下界。OpenAI 定理的检验素数、IUT 的辅助素数、曲线的坏素数在本文是三种角色。


## 6　放松极化引理对矩阵的要求，得到对数级下界

以下为本次推导，使用 OpenAI 证明的其余环节。此结论超出原文直接给出的表长选择。本节把 $`c`$ 固定为原文的 $`10^{-4}`$，矩阵行数改为 $`n=10^4F`$。只谈 (1) 所需的 $`A_0=2`$。下述源代码行号按下载的 TeX **包括空行** 计算。

**替换引理。** 对 $`1\le f\le F`$，存在 $`n\times f`$ 的正负一矩阵 $`A`$，对任一至多 $`cn`$ 行的子阵 $`A_S`$ 有
```math
 A^\top A\succeq (2/5)n\,\mathrm{id},\qquad
 A_S^\top A_S\preceq (n/20)\,\mathrm{id} .\tag{3}
```
取独立等概率的符号。对固定单位向量 $`v`$，令 $`Y_i=a_iv`$，其中 $`a_i`$ 是第 $`i`$ 行。二、四阶矩分别为 $`1`$ 和 $`3-2\sum_j v_j^4\le3`$。引入独立标准正态变量 $`g`$，得
```math
 \mathbb E e^{Y_i^2/4}
 =\mathbb E_{g,Y_i}e^{gY_i/\sqrt 2}
 \le\mathbb E_g e^{g^2/4}=\sqrt2 .
```
不等式用 $`\cosh t\le e^{t^2/2}`$。另由 $`e^{-x}\le1-x+x^2/2`$ 对 $`x\ge0`$ 成立，得
$`\mathbb E e^{-Y_i^2/12}\le1-1/12+3/288\le e^{-7/96}`$。利用独立性和 Markov 界得到
```math
\begin{aligned}
 \Pr(\|Av\|^2>2n)&\le e^{(\log2-1)n/2},\\
 \Pr(\|Av\|^2<3n/4)&\le e^{-n/96},\\
 \Pr(\|A_Sv\|^2>n/30)&\le e^{-n/120}2^{cn/2}\quad(|S|=cn).
\end{aligned}
```
单位球面有大小至多 $`17^f`$ 的 $`1/8`$ 网，取极大分离集并比较半径 $`1/16`$ 球的体积即得。网点和行集同时失败的并集概率至多
```math
17^f\left(e^{(\log2-1)n/2}+e^{-n/96}
 +(e/c)^{cn}e^{-n/120}2^{cn/2}\right)<1.
```
最后一步以 $`f\le F`$，$`n=10^4 F`$ 代入，每项都小于 $`e^{-60F}`$。从网推广到整个球面，
```math
 \|A\|\le\frac87\sqrt{2n},\qquad
 \sigma_{\min}(A)\ge\sqrt{3n/4}-\frac17\sqrt{2n}>\sqrt{2n/5},\qquad
 \|A_S\|^2\le\frac{64n}{49\cdot30}< n/20 .
```
较小的行集只会减小最后一项。故 (3) 成立。

**对极化论证的逐项替换。** [原等变极化引理](https://github.com/openai/math/blob/main/preprints/The-abc-conjecture-December-11-2026/build/main.tex#L1902-L1964) 规定方向矩阵的二阶矩为恒等倍数，四阶矩有上界。改用 (3) 并无理由保留原来对任意 $`\ell^2`$ 权重的删除结论。实际需要的仅是下列两项。

1. [低位的独立性](https://github.com/openai/math/blob/main/preprints/The-abc-conjecture-December-11-2026/build/main.tex#L2166-L2207) 只要求删至多 $`cn`$ 行后仍满列秩。剩余矩阵的 Gram 矩阵至少为 $`7n/20`$ 倍恒等阵，故在实数域成立。只有有限多种行集，去掉有限多个素数以后在素域上一并成立。
2. [最高位的交换子](https://github.com/openai/math/blob/main/preprints/The-abc-conjecture-December-11-2026/build/main.tex#L2211-L2304) 取 $`0\le d_i< q`$、$`\sum d_i\le cnq`$。对任意 $`v`$，$`\sum_i(d_i/q)(a_iv)^2`$ 不超过最大的 $`cn`$ 项 $`(a_iv)^2`$ 之和，因为系数均在 $`[0,1]`$ 且总和至多 $`cn`$。据 (3)，该和至多 $`n\|v\|^2/20`$。对剩余行集 $`I`$ 因而有
```math
 \sum_{i\in I}(q-1-2d_i)a_i^\top a_i
 \succeq n\left(\frac7{20}(q-1)-\frac{2q}{20}\right)\mathrm{id}\succ0\qquad(q\ge2).
```
于是 Koszul 复形的正外次数 Laplace 算子在所需范围内正定，原来的逐次自由性、有限多个行列式的模素数约化、张量与特化回升论证逐字适用。开头用 $`A^\top/n`$ 给的朴素延拓仅用来说明问题，实际构造不依靠这个左逆。

[解码参数](https://github.com/openai/math/blob/main/preprints/The-abc-conjecture-December-11-2026/build/main.tex#L2523-L2545) 继续使用同一常数 $`c`$，符号矩阵仍在整数上给出 $`|y_{ij}|\le f\|z_i\|_\infty`$。[拼装命题](https://github.com/openai/math/blob/main/preprints/The-abc-conjecture-December-11-2026/build/main.tex#L3234-L3314) 中整除 $`Q_0^2`$ 用于选择符号矩阵，改为上述存在性，$`n\ge\log 2`$ 仍成立。不相容命题对每个 $`n\ge1`$ 成立。[定理收尾](https://github.com/openai/math/blob/main/preprints/The-abc-conjecture-December-11-2026/build/main.tex#L4886-L4899) 同样选择新 $`n`$ 即可。没有改动原文有效 abc 的附录或给出其新常数。

**结果。** 在第 4 节里把 $`N_F`$ 换为 $`\lceil\exp(10^7B_0F)\rceil`$，取 $`F=\lfloor\log N/(10^7B_0)\rfloor`$。这证明最坏的充分分离表要求 $`f=\Omega(\log N)`$。当 $`C_*>2\rho`$ 时，和第 3 节合并得到 $`\Theta(\log N)`$，坐标用任意小整数也不能改变量级。这里的大常数和间隔使下界不适合第 1 节那两个有限的实际素数区间。此为针对 (1) 可行编码规模的结论，不是对原推论大小的估计。


## 7　使用第一、第二个 Witt 坐标

[WITT_INTERPOLATION.md 第 7–9 节](WITT_INTERPOLATION.md) 把第 3 节存在性范围扩展到 $`C_*>\sqrt{2}\rho`$，并对只使用这两个槽的多项式证明必要条件 $`C_*\ge\sqrt2\rho`$。因此第 6 节得到的最坏编码维数 $`\Theta(\log N)`$ 在这个放宽区间也适用。下界适用全部槽，上界只须使用两个槽。若 $`s=2`$，两个槽就是整个 Witt 向量。对 $`s>2`$，没有证明更多槽不能使最佳次数进一步减小。

一个适用于任意长度的简单不可能区间是 $`C_*\le\rho`$。此时 (2) 的目标条件已确定 $`G`$ 两个分量在该点的 jet 均为常数。Witt 加法平移不增权次数，故阶已覆盖整个平移后的多项式。逆平移得 $`G`$ 本身为常数，出现第二个标签时由第 3 节的常数项矛盾即得不可能。这里避开有限个坏素数，固定 $`T`$ 后再令检验素数任意大。
