# 有理交比参数的无加法常数判据与穷尽计算

这篇笔记处理原数据中某个交比 $`\lambda`$ 有理的情形。可在**所有奇素数**使用 GENERATOR.md 的 (G)，无穷位要求不负，权重同该文。这是对真实包所需的明示假设。只使用原生解析分支的生成元与局部群自同构，不用上层扭点域次数界，不用标号位置取并，不需要 OpenAI 定理。最后再将得到的必要条件送入 OpenAI 的异常区间定理。

## 1　输入和结论

通过置换三标记可写 $`\lambda=a/c`$，其中 $`a+b=c`$，$`0<a\le b`$ 且 $`a,b`$ 互素。此时 $`J=j(\lambda)`$ 有理，模域为 $`\mathbb Q`$。记 $`Z`$ 为 $`abc`$ 的奇数部分，$`n_p=v_p(Z)`$。因
```math
 J=256\frac{(a^2+ab+b^2)^3}{a^2b^2c^2},
```
在奇素数 $`p\mid Z`$ 处有极点阶 $`2n_p`$，其他奇素数处无极点。$`2`$ 和 $`\ell`$ 在定义中不能为选中坏位。设
```math
 A'=(\ell+1)/4,\qquad
 \beta=1-\frac8{\ell(\ell+1)},\qquad \beta'=1-\frac{12}{\ell(\ell+1)} .
```
得到
```math
 \boxed{\frac{B-Q}{A'}\ \ge\
 \log\operatorname{rad}(abc)-\log c+
 (1-\beta)\log(c/2)+\frac{\beta}{3}\log\ell .} \tag{1}
```
这个结果把所有非异常三元组排除在可能的失败数据之外。进一步，令 $`p`$ 遍历奇素数，$`n=n_p>0`$，$`p\ne\ell,\ \ell\nmid n`$。置
```math
 T_p=\ell\min(3/\gcd(3,n),p-1),\qquad
 D_p=\max\left(\{0\}\cup
     \{1+b-2p^b/T_p:\ b\ge1,\ p^b<T_p\}\right),
```
这里 $`b`$ 在大括号内为整数指标。则有加强的判据
```math
 \boxed{
 \frac{B-Q}{A'}\ \ge\ F(a,b,c;\ell)
 :=\log\ell+
  \sum_{\substack{p\mid Z,\ p\ne\ell\\\ell\nmid n_p}}
 \max\left(1-\frac{\beta n_p}{3},\
       D_p-\frac{\beta' n_p}{3}\right)\log p .} \tag{2}
```

## 2　未选中位的普通因子

对任一局部 $`K`$，写 $`E=e(K/\mathbb Q_p)`$，$`h_1=h(1)`$，$`M=E/p^{h_1}`$，$`f`$ 为剩余次数，$`g_1=-\min_\alpha \nu_p(\alpha1)`$。模域为有理数，$`K/\mathbb Q_p`$ 正规。若 $`\mu_p\not\subset K`$，则 $`h_1=0`$，因为主单位对数单射，给 1 作任意深层开根的主单位都要在 $`\mathbb Q_p`$。若 $`\mu_p\subset K`$，则 $`\bar w(1)`$ 不在例外线上。理由是该向量被域自同构固定，而例外线上的作用是非平凡圆分特征。又 $`(p-1)p^{h_1}\mid E`$。这些论证参看 GENERATOR.md 第 2、3 节及 WILD.md 第 3–5 节，对这里 $`p=3`$ 也适用。

**在 $`p=\ell`$ 处。** $`K`$ 含 $`\mu_\ell`$，$`M=(p-1)m_0`$。若 $`m_0\ge2`$，有 $`g_1\ge1`$。若 $`m_0=1`$，有 $`g_1\ge1-2/(p-1)`$，其中 $`f\ge2`$ 时加强为 $`1-1/(p-1)`$。这是 GENERATOR.md 第 7 节首层和次层的论证。为包括 $`p=5,7`$，当 $`p\mid m_0`$ 仍可用前四层，因为 $`4<p`$ 且 $`4p<(p-1)m_0`$ 在 $`p>5`$ 成立，$`p=5`$ 时取等号也足够。$`p=5`$ 必有 $`f\ge2`$ 因为含 $`\mu_3`$。于是对全部 $`\ell\ge5`$
```math
 (1+1/A')g_1\ge1 .
```

**在 $`p\ne\ell,\ n_p>0,\ \ell\nmid n_p`$ 处。** 由满 $`6\ell`$ 扭点有理，$`6\ell\mid2n_p E`$，故 $`\ell\cdot 3/\gcd(3,n_p)\mid E`$。这是在至多非分歧二次扩张后对 Tate 参量取根，与 $`p=3`$ 相容。并且
```math
 M\ge T_p,\qquad M\ge\ell .
```
当 $`h_1=0`$ 显然成立。否则 $`\mu_p\subset K`$，且 $`\ell\nmid p-1`$ 时 $`(p-1)\ell\mid M`$。若 $`\ell\mid p-1`$，在 $`F_v`$ 上的 Tate 阶仍素于 $`\ell`$，$`K/F_v`$ 由添加 Tate 参量的 $`\ell`$ 次根给出，为全分歧循环扩张。按 GENERATOR.md 第 6 节的范数论证，深度 $`h_1`$ 已在 $`F_v`$ 上达到，且 $`F_v/\mathbb Q_p`$ 正规，故 $`\mu_p\subset F_v`$，仍有 $`(p-1)\ell\mid M`$。

若 $`p\nmid E`$ 且 $`E\le p-1`$，由 GENERATOR.md 第 6 节 $`g_1\ge1-2/E\ge1-2/\ell`$。若 $`p\nmid E,\ E>p`$，首层无相消且 $`G_1\le p-E<0`$，$`f=1`$ 时迹为单位，得 $`g_1\ge1`$。若 $`p\mid E`$，当 $`h_1=0`$ 有 $`p\ell\mid E`$，当 $`h_1>0`$ 用前段的范数论证，故总有 $`M\ge\ell(p-1)`$。对 $`f\ge2`$ 取前两层、$`f=1`$ 取前三层，阈值 $`-h_1E`$ 时坏子空间余维至少二。这里 $`f=1`$ 必有 $`6\ell\mid p-1`$，所以 $`3<p`$。用 $`2p\le\ell(p-1)`$ 或 $`3p\le\ell(p-1)`$ 保证前述阈值，故 $`g_1\ge1`$。于是全部情形 $`(1+1/A')g_1\ge1`$。

若 $`p^b<T_p`$，因 $`T_p\le3\ell`$ 有 $`f\ge2`$（否则 $`6\ell\mid p-1`$）。取阈值 $`2p^{h_1+b}-(h_1+b)E`$，其坏子空间余维至少 $`2f-1`$，故
```math
 g_1\ge1+b-2p^b/M\ge1+b-2p^b/T_p .
```
这里 $`2<p`$，且 $`E>p`$。综上未选中位归一贡献至少 $`\max(1,D_p)\log p`$。


## 3　选中位及合并

若 $`p\mid Z`$ 被选中，必为 $`p\ne\ell,\ \ell\nmid n_p`$，因为选中位在 $`F_v`$ 中的 Tate 参数阶与 $`\ell`$ 互素，而 $`F/\mathbb Q`$ 次数也与 $`\ell`$ 互素。使用 WILD.md 式 (1) 和第 8 节，普通因子与末标号收益合计除以 $`A'`$ 后至少是 $`1-n_p/(3\ell A')`$。减去原生位移再加回 $`-Q`$ 在该处的份额，净贡献至少是
```math
 (1-n_p/(3\ell A')-\beta' n_p/3)\log p
 =(1-\beta n_p/3)\log p .
```
此外第 2 节最后的普通因子阈值可与所有末标号无损同时实现。确实，$`p^b<T_p`$ 时 $`f\ge2`$，阈值的坏子空间余维至少 $`2f-1`$，普通因子坏比例至多 $`p^{2-2f}/(1-p^{2-d})`$。当 $`\mu_p`$ 存在且 $`\ell\mid p-1`$，改用 WILD.md 第 6 节的多项式法；其余情形用该文式 (3) 对末标号求和，$`p=3`$ 时用第 8 节的概率和。故 $`D_p>0`$ 时另有净贡献下界 $`(D_p-\beta' n_p/3)\log p`$。若 $`D_p=0`$，恒等变换给同一式。第 2 节未选中位的下界显然也满足这两个下界。对 $`p=\ell`$ 单独用 $`\log\ell`$，其余未选中的位置只取零下界。于是得到式 (2)。

要推出式 (1)，在式 (2) 中每个最大值只取第一项。$`\ell\mid n_p`$ 时 $`1-\beta n_p/3\le1-\beta\ell/3<0`$，故可把这些项加入下界。若 $`\ell\nmid Z`$，保留的 $`\log\ell`$ 是额外项；若 $`\ell\mid Z`$，这项在扣去 $`1-\beta n_\ell/3`$ 的贡献后仍多出至少 $`(\beta/3)\log\ell`$。故
```math
 F\ge\log\operatorname{rad}(Z)-\tfrac\beta3\log Z+
   \tfrac\beta3\log\ell .
```
$`abc`$ 必为偶数且 $`ab\le c^2/4`$，所以 $`Z\le c^3/8`$，$`\operatorname{rad}(Z)=\operatorname{rad}(abc)/2`$。这就是式 (1)。

更精确地，以 $`R=\operatorname{rad}(Z)`$，令 $`Z_\ell=Z/\ell^{v_\ell(Z)}`$。对 $`\ell\nmid Z`$ 且 $`\ell^3R^3\ge Z`$ 时，第一项之和已足够，因为 $`\beta<1`$ 且有整个 $`\log\ell`$。对 $`\ell\mid Z`$ 且 $`R^3\ge Z_\ell`$ 同样成立。因此每个三元组只需检查
```math
 \ell\nmid Z,\quad\ell^3 R^3<Z
 \qquad\text{或}\qquad
 \ell\mid Z,\quad R^3<Z_\ell.
 \tag{3}
```
式 (3) 避免了任意指定一个辅助素数截断。无须先判断是否存在给定数据的某个允许的 $`F`$。


## 4　枚举与证明覆盖

**结果。** 在本篇条件下，$`c<10^8`$ 时对每个允许的 $`\ell`$、每个允许的坏位集合、每个满足所用局部条件的上层字段，都有 $`B>Q`$。这一范围是把有理交比写成 $`0<a/c\le1/2`$ 后的分母范围。并非所有 $`J\in\mathbb Q`$ 的交比都在 $`\mathbb Q`$ 中。

本机从头枚举，不依赖大文件。计数与 [de Smit 第 15 页](https://pub.math.leidenuniv.nl/~smitbde/edu/bachsem/pdf/abc_20080130.pdf#page=15) 和 [OEIS A216370](https://oeis.org/A216370) 在此范围的项一致。

1. 由式 (1) 只需考虑 $`\operatorname{rad}(abc)<c`$。在 $`c<N`$ 时，把三个根数按 $`x<y<z`$ 排序。除 $`(1,1,2)`$ 外，三数互素保证根数互异，那个例外又不满足严格不等式。因 $`x y^2<xyz<c<N`$，最小的两个根数都小于 $`\sqrt N`$。abc_enumerate.cpp 用每个素数幂 $`p^k,\ k\ge2`$ 对倍数多记一个 $`p`$，恰好筛出 $`n/\operatorname{rad}(n)`$。按根数列出小的两项，第三个整数只可能为其和或正差。直接检验互素、第三个根数最大以及完整乘积不等式，即得全部三元组，每组出现一次。$`N=10^8`$ 时有 229966 个小根数输入，422097930 对通过 $`xy^2<N`$，最终有 8987 个三元组。
2. legendre_check.py 再核查三项乘积及相应素因子，按式 (3) 过滤，剩 191 个不同三元组、379 个组合，最大 $`\ell`$ 为 2089。对每个组合计算式 (2)。取整数 $`t`$，写 $`t=2^k y,\ 1\le y<2`$，用 $`z=(y-1)/(y+1)`$ 及下式对 $`y`$ 和 2 做有理数区间算术
```math
 0\le\log y-2\sum_{i=0}^{13}\frac{z^{2i+1}}{2i+1}
 \le \frac{2z^{29}}{29(1-z^2)} .
```
再以 $`10^{-12}`$ 为单位向外取整，各个有理系数乘区间时分别取两端较小值和较大值。未用浮点数判定正负。
3. 在需精算的 379 组里，最小的 $`F`$ 出现在
```math
 (a,b,c,\ell)=(3906250,4782969,8689219,11),\qquad
 0.262942233481\le F\le0.262942233487.
```
次小下界为 $`0.543695537909`$。这个最小值并非所有允许输入的实际最小体积差。枚举命令见[复算说明](REPRODUCING.zh-CN.md)。

## 5　直接到 OpenAI 异常区间

若 $`B<Q`$，式 (1) 给 $`\log\operatorname{rad}(abc)<\beta\log c`$，因为 $`\beta\log\ell/3\ge (1-\beta)\log2`$ 在 $`\ell\ge5`$ 时成立。故可将 [OpenAI《The abc conjecture》异常区间定理](https://github.com/openai/math/blob/main/preprints/The-abc-conjecture-December-11-2026/build/main.tex#L252-L272) 直接用于 $`\eta=8/(\ell(\ell+1))`$，对任一固定 $`\ell`$ 无需先略过一段小高度。用同文有效界可另给 $`c`$ 的上界。对于大 $`\ell`$，EXCESS.md 的一次容差更有利。
