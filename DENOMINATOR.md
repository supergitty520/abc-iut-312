# 只看有理参数的分母就能保证比较的范围

采用 RATIONAL.md 第 1 节前提，特别是 (G) 对**奇素数**成立。将 $`J/1728=u/t`$ 写成既约分数，$`t>0`$，$`J\ne0,1728`$。以下证明
```math
 t<3^{39}=4052555153018976267\quad\Longrightarrow\quad B>Q .\tag{1}
```
若也允许在 2 处使用 (G)，则可改成
```math
 t<13^{18}=112455406951957393129\quad\Longrightarrow\quad B>Q .\tag{2}
```
两个范围都不限制 $`u`$ 的大小，结论对所有允许的 $`\ell`$ 和所有非空坏位集合同时成立。这里只证明比较部分。取到端点时下文所用的下界可能不再为正，不能据此断言结论失效。

## 1　选中位置的代价

以下用 $`\alpha,\beta,\beta',g_\ell^*`$ 及 $`A'`$ 同 RATIONAL.md 第 5 节，故 $`g_\ell^*=1-1/(\ell-1)`$，只在 $`\ell\equiv1\bmod12`$ 时改为 $`1-2/(\ell-1)`$。取 $`\delta=0`$ 对应式 (1)，$`\delta=1`$ 对应式 (2)。

设 $`S`$ 为选中素数的非空集合。有理数情形一个素数只有一个模域位。$`p\in S`$ 必为奇素数、$`p\ne\ell`$，$`n_p=v_p(t)-3\mathbf1_{p=3}\ge1`$，且 $`\ell\nmid n_p`$。令
```math
 T(p,n)=\begin{cases}2\ell&p=3,\\6\ell/\gcd(n,6)&p\ge5,\end{cases}
 \quad
 U(p,T)=\begin{cases}0&p\ge T,\\
  \max_{b\in\mathbb Z_{\ge1}}(1+b-p^b/T)&p< T .
 \end{cases}
```
与 RATIONAL.md 式 (6) 相比，只须 $`p< T`$ 即可使用所有 $`b`$。因为使普通输入到达 $`G_1`$ 的论证只用 $`p< T`$，而 $`G_1\le p^{h_1+b}-(h_1+b)E`$ 对每个 $`b`$ 都成立。当 $`p^b\ge T`$ 时，后一项减此项为 $`1-(p-1)p^b/T<0`$，故只算到第一个 $`p^b\ge T`$ 的 $`b`$，**包括这一项**。记
```math
 C_p(n)=\max\{1-\beta n/6,\ U(p,T(p,n))-\beta'n/6\}.
```
对未选中的普通位只取恒等，惟在 $`\ell,3,2`$ 处保留已得下界。利用 RATIONAL.md 第 2、5 节及 $`\delta=1`$ 时 DYADIC.md 式 (1)，有
```math
 \frac{B-Q}{A'}\ge
 \alpha g_\ell^*\log\ell+\delta\alpha\log2
 +\mathbf1_{3\notin S}\frac{\alpha}{2}\log3
 +\sum_{p\in S}C_p(n_p)\log p .\tag{3}
```
令 $`V_p=\max(1,U(p,\ell\cdot 2^{\mathbf1_{p=3}}))`$。由于 $`\beta'<\beta`$，$`U`$ 对 $`T`$ 不减，而且 $`\sum_{p\in S}n_p\log p\le\log t`$，于是
```math
 \frac{B-Q}{A'}\ge
 \alpha g_\ell^*\log\ell+\delta\alpha\log2
 +\mathbf1_{3\notin S}\frac{\alpha}{2}\log3
 +\sum_{p\in S}V_p\log p-\frac\beta6\log t .\tag{4}
```

## 2　大辅助素数

有
```math
 V_p\log p\ \ge\ \log\ell+\mathbf1_{p=3}\log2-0.18 .
```
$`p>\ell`$ 时显然。否则设 $`T=\ell\cdot2^{\mathbf1_{p=3}}=p^b x`$，$`1\le x< p`$，$`b\ge1`$。取 $`b,b+1`$ 两项，在 $`x=p-1`$ 相交。减去 $`\log T`$ 后，第一项为 $`(1-1/x)\log p-\log x`$，第二项为 $`(2-p/x)\log p-\log x`$。前者在 $`[1,p-1]`$ 上的最小值在端点，后者在 $`[p-1,p]`$ 上递增。故最大者至少为
```math
 \min(0,-\log p/(p-1)-\log(1-1/p)).
```
括号内第二项在 $`p\ge5`$ 递增，因为 $`\log p>2-2/p`$。在 3、5 处均大于 $`-0.18`$。

$`\alpha g_\ell^*\ge1`$，$`S\ne\varnothing`$，且不论 3 是否选中，总能再得 $`\tfrac12\log3`$。所以对 $`\ell\ge L,t\le N`$，式 (4) 至少为
```math
 2\log L+\delta\log2+\tfrac12\log3-0.18-\tfrac16\log N .
```
取 $`(L,N)=(31,3^{39}-1)`$ 或 $`(41,13^{18}-1)`$ 时，这一值分别大于 $`0.0963,0.7947`$。

## 3　小辅助素数的有限核验

设 $`\ell< L`$。下面三类不需额外筛选任何 $`r,s`$。

- 若有选中位 $`p\ge101`$，式 (4) 只留其 $`V_p\log p\ge\log101`$，其余正项只留 $`\ell`$ 及 $`\delta`$ 项，负项用 $`t\le N`$。
- 若至少两个选中位且均小于 101，取其中两个 $`V_p\log p`$ 之和，其他同上。
- 若只有一个选中位 $`p<101`$，则用式 (3)，列出所有 $`p^{n+3\mathbf1_{p=3}}\le N`$ 且 $`\ell\nmid n`$ 的正整数 $`n`$。

用 denominator_check.py 及 LEGENDRE.md 第 4 节的有理对数区间算法。下表数字为各类下界的向下截断，后两类括号内为核查的组合数。

| $`N`$ | $`\delta`$ | $`L`$ | 有大选中位 | 至少两小位 | 恰一小位 | 末列最小 $`(\ell,p,n)`$ |
|---|---:|---:|---:|---:|---:|---|
| $`10^{18}`$ |0|29|0.75916|0.97862 (1771)|0.04098 (1966)|(13,5,24)|
| $`3^{39}-1`$ |0|31|0.53618|0.77872 (2024)|0.01571 (2312)|(13,3,35)|
| $`13^{18}-1`$ |1|41|0.89785|1.34369 (2530)|0.35602 (3159)|(11,3,39)|

因此式 (1)、(2) 成立。第一行可与 RATIONAL.md 的全体小高度整数筛交叉核验。这里没有用 OpenAI 任何渐近定理，也没有把对 $`\ell`$ 的有限枚举冒充全部辅助素数。全部大 $`\ell`$ 已由第 2 节统一处理。
