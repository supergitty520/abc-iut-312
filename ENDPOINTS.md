# 次数和辅助素数均可变化的一个高度判据

## 一　前提与结论

沿用 HEIGHT.md 的记号、已选中的极点和第 2 节的三个体积条件。**本篇不要求位置取并。** 写
```math
 x=J/1728,\qquad k=\mathbb Q(x),\qquad
 A=(\ell+5)/4,\quad \beta=\frac{(\ell-3)(\ell+4)}{6\ell(\ell+5)}.
```
已知 $`(B-Q)/A\ge\Gamma_{\rm full}-\beta Q_*`$。令 $`F_0\subseteq k`$，$`[F_0:\mathbb Q]\le b`$，$`n=[k:F_0]\ge2`$。设 $`P(T)`$ 是 $`x`$ 在 $`F_0`$ 上的最小多项式，可同乘非零常数，记最高次系数为 $`c`$。假设

1. $`P(1)=P(0)+c`$，$`P'(0)=0`$。
2. 在 $`F_0`$ 的每个有限位，$`P(0),c`$ 中至少一个系数的绝对值达到全体系数的最大绝对值。

**结论。** 以 [OpenAI 三标记推论](https://github.com/openai/math/blob/main/preprints/Vojtas-conjecture-and-strong-Bombieri-Lang-December-11-2026/build/main.tex#L290-L318) 为前提，给定 $`b`$ 后，此类中能违反比较的 $`(J,\ell)`$ 只有有限多对。$`n,\ell`$ 均无须预先固定。特别地适用于所有 $`T^n-a`$ 在 $`F_0`$ 上不可约的情形。也有非二项式例子。取 $`F_0=\mathbb Q`$，$`P(T)=B_0T^n+C_0T^2(T-1)-A_0`$，其中 $`n\ge4`$，$`A_0,B_0`$ 为互素非零整数，$`C_0`$ 为整数。在某个素数 $`r\nmid B_0`$ 有 $`r\parallel A_0,r\mid C_0`$ 时由 Eisenstein 判据不可约，满足以上两条。给出的多项式只说明适用对象的范围，不自动保证 IUT 初始数据的全部条件。

## 二　局部截断计数的估计

记 $`a=-P(0)/c`$，$`U=h(a)/n`$。因 $`P`$ 不可约且 $`n\ge2`$，有 $`a\ne0,1`$。对 $`F_0`$ 中的 $`v\mid p`$，令 $`x_1,\ldots,x_n`$ 是 $`P`$ 在 $`\overline{\mathbb Q}_p`$ 上的根（固定 $`F_0`$ 的嵌入），赋值归一为 $`\nu_p(p)=1`$。用第 2 条把 $`P`$ 缩放至 Gauss 范数 1。乘法性给出
```math
 \nu_p(P(0))=\sum_i\nu_p(x_i)^+,\quad
 \nu_p(P(1))=\sum_i\nu_p(1-x_i)^+,\quad
 \nu_p(c)=\sum_i(-\nu_p(x_i))^+.
```
第 1、2 条说明这三数依次为 $`\nu_p(a)^+,\nu_p(1-a)^+,(-\nu_p(a))^+`$。每个嵌入按相对局部次数计重，故 $`\nu_p(1728)\ge0`$ 给
```math
 Q_*\le\sum_{p,u\mid p} n_u(-\nu_p x)^+\log p\le U.
```
这里 $`n_u=[k_u:\mathbb Q_p]/[k:\mathbb Q]`$，而平方括号之外的 $`n`$ 为相对次数，两者不要混用。

令 $`\rho_i`$ 是该根所定的 $`k`$ 的素点上选定的 $`\rho_w`$，令 $`E_i`$ 是相应 $`K_w`$ 的绝对分歧指数。只看 $`p>\max(3,b)`$。当 $`E_i\ge2`$，由 LOCAL.md 第一节或 HEIGHT.md 第 6 节，$`\rho_i\ge1/2`$。当 $`E_i=1`$，若有 0 或 1 的接触，相应阶至少是 3 或 2。极点处总有 $`E_i(-\nu_p x_i)\ge6\ell`$。令
```math
 b_v=1-1/e_v+\mathbf1_{\text{接触 }0,1,\infty}/e_v,\qquad
 e_v=e((F_0)_v/\mathbb Q_p),
```
这里的接触指 $`a`$。这个系数给出 $`d(F_0)+N_{F_0}(a)`$ 在此处的归一化贡献，因为 $`p>b`$。有
```math
 b_v\le\sum_i\rho_i+
 \frac{\nu_p(a)^+}{4}+
 \frac{\nu_p(1-a)^+}{2}+
 \frac{(-\nu_p a)^+}{3\ell} .
 \tag{1}
```

- 若 $`e_v\ge2`$，所有 $`E_i\ge2`$，故 $`\sum_i\rho_i\ge n/2\ge1`$。若 $`e_v=1`$ 且无接触，左边为零。
- 若 $`e_v=1`$ 且接触 0，则 $`c`$ 是单位。$`P'(0)=0`$ 保证模极大理想的零根重数至少为 2。在代数闭包中按重数计，至少两个根有正赋值。若这些根对应的 $`E_i`$ 都大于 1，两份 $`\rho_i`$ 已足够。否则有一根的赋值至少 3，且还有其他正数。总和为正整数，故至少是 4。
- 若 $`e_v=1`$ 且接触 1，取一根 $`x_i`$ 满足 $`\nu_p(1-x_i)>0`$。若 $`E_i=1`$，该项至少是 2。否则 $`\rho_i\ge1/2`$，而 $`\nu_p(1-a)`$ 为正整数。
- 若 $`e_v=1`$ 且接触无穷，取有极点的一根 $`x_i`$，则 $`\rho_i\ge1-2/E_i`$，且 $`(-\nu_p a)^+\ge6\ell/E_i`$，相加即够。

## 三　统一极限

令
```math
 M_b=\sum_{p\le\max(3,b)}(1+\lfloor\log_p b\rfloor)\log p .
```
小素数在 $`d(F_0)+N_{F_0}(a)`$ 中贡献至多 $`M_b`$，用不同理想指数上界 $`e_v-1+e_v\nu_p(e_v)`$ 即可。在 (1) 中按 $`[(F_0)_v:\mathbb Q_p]\log p/[F_0:\mathbb Q]`$ 加权求和再除以 $`n`$。由三标记推论，取 $`\eta=1/23`$，存在仅依赖 $`b`$ 的 $`C_b`$ 使得
```math
 \frac{23}{24}U-\frac{C_b}{n}
 \le\frac{d(F_0)+N_{F_0}(a)}n
 \le \Gamma_{\rm full}+
 \left(\frac14+\frac12+\frac1{3\ell}\right)U+
 \frac{M_b+\tfrac12\log2}{n}.
```
这里使用 $`h(1-a)\le h(a)+\log2`$。因
```math
 \frac16-\beta-\frac1{3\ell}=\frac{\ell+1}{3\ell(\ell+5)}>0,
```
得到
```math
 \boxed{\frac{B-Q}{A}\ge
 \Gamma_{\rm full}-\beta Q_*\ge
 U/24-\big(C_b+M_b+\tfrac12\log2\big)/n.}
```
若比较失败，又因 $`\Gamma_{\rm full}\ge\tfrac12\log\ell`$ 和 $`\beta<1/6`$，必有
```math
 3\log\ell< U<24\big(C_b+M_b+\tfrac12\log2\big)/n.
```
这同时界定 $`n,\ell`$。由于中间系数可能无限变化，不能直接从 $`U`$ 有界推出 $`h(x)`$ 有界。此时使用 HEIGHT.md 第 5 节已经得到的定次数上界、定 $`\ell`$ 结论，即可推出有限性。

### 一个独立来源的显式常数

[MIT 的独立 Lean 核验页，第 168–177 行附近](https://math.mit.edu/~drew/abc-lean/) 记录 Luke Sernau 对 Alpöge–Anonymous–Claude 路线的改写。其 [abc_numberField_explicit 的原始文件](https://github.com/lsernau/abc-lean/blob/6b1a33c1a329/src/Theorems/AbcNumberField.lean) 与此处使用的 OpenAI 途径不同。按其形式陈述对应通常高度定义这一条件，取参数 22 可另取极大的
```math
 C_b=2^{2^{((b+3)!)^{160}\,24^2}}.
```
该常数说明明确量词，实际无法依赖此界枚举。MIT 核验页也区分了对形式命题证明的核验与对数学定义解释的核验。
