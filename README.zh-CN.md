# IUT III 推论 3.12 的数值检验与 Witt 幂图

[English (default)](README.md) · **简体中文**

OpenAI 的《The abc conjecture》所用方法，能否补足望月新一证明中的数值比较？我们从 Witt 幂图和两条具体椭圆曲线出发，检验这一联系。

**结论**　按本稿对原文的解读，两组算术输入给出的下界高于上界。关键问题是第四篇证明中的中间估计能否约束第三篇允许的全部像。**本研究没有补全推论 3.12，也没有给出原推论的无条件反例。**

## 中文阅读索引

| 中文版 | 内容 | English |
|---|---|---|
| [研究报告全文](REPORT.zh-CN.md) | 主要结论、假设及局限 | [English](REPORT.md) |
| [从同构到数值比较的伸缩检验](SCALE.zh-CN.md) | 第 184 页从 (xi-e) 到 (xi-f) 的推理 | [English](SCALE.md) |
| [主算例 A 和 B 的数据与推导](RAW.zh-CN.md) | 局部上界、高度估计与两套素数筛 | [English](RAW.md) |
| [从第三篇出发的直接估计](DIRECT.zh-CN.md) | 条件性上界覆盖的运算范围 | [English](DIRECT.md) |
| [幂图生成的精确阈值](POWERS.zh-CN.md) | 生成阈值及取包的影响 | [English](POWERS.md) |
| [OpenAI 有限障碍定理的应用范围](OBSTRUCTION.zh-CN.md) | 插值论证能够排除的情形 | [English](OBSTRUCTION.md) |
| [复算说明与预期输出](REPRODUCING.zh-CN.md) | 快速检查与全区间复算 | [English](REPRODUCING.md) |

## 如何检验两个界

望月新一在 [IUT III 推论 3.12](https://www.kurims.kyoto-u.ac.jp/~motizuki/Inter-universal%20Teichmuller%20Theory%20III.pdf#page=173) 中要比较一个指定的数 $`Q`$ 和一个有符号的对数体积 $`B_\Theta`$。如果 [IUT IV 定理 1.10 证明第 28 页](https://www.kurims.kyoto-u.ac.jp/~motizuki/Inter-universal%20Teichmuller%20Theory%20IV.pdf#page=28) 所用的分式理想确实给同一体积提供上界 $`U`$，就必须有

```math
Q \le B_\Theta \le U.
```

这样就能直接比较两端，无须先求出中间的体积。取 $`\ell=6000000001`$、$`A'=(\ell+1)/4`$。如果上式成立，那么即使把差额除以 $`A'`$ 再加一项正的容差，结果也应该非负。

```math
\frac{U-Q}{A'}+\frac{\log 2}{2}\ge 0.
```

[算例 A 和 B 的数据与推导](RAW.zh-CN.md) · [计算程序](raw_margin.py)

| 输入 | 代入的估计 | 放宽后差额的上界 |
|---|---|---:|
| A | 坏位保留取整平均 | −0.3015477 |
| B | 坏位使用较松的界，细算 5 处的分歧 | −1.3935311 |
| B | 坏位保留取整平均，细算 5 处的分歧 | −5.1268644 |

**负号说明什么？** 在所列前提下，没有实数能同时满足两端的要求。单凭负号无法指出哪一步出了问题。换用第四篇中更宽松的最终常数，上界可以为正。因此这次计算也没有否定第四篇的最终定理。

## 哪些问题仍然开放

**同构保留了什么？** [伸缩检验](SCALE.zh-CN.md) 讨论为什么仅有同构还不足以确定输入的数值。[范围核查](SCOPE.md)、[数域条件](FIELDS.md)和[取包顺序](HULL_ORDER.md)分别检查这项比较依赖的前提。

**能否绕开第四篇？** [直接估计](DIRECT.zh-CN.md) 允许一组明确列出的变换。若要用于原推论，仍须证明原文允许的全部像都受同一上界约束。可先看[单脚本算例 GEN50](COMPACT.md)。

**幂图缺额能改变体积吗？** 在 $`W(\mathbb F_{p^d})[t]`$ 上，本稿推导出幂图张成全部 Witt 鬼像的阈值 $`s\le d+1`$。超过阈值后会缺少某些整方向，但逐坐标取最小分式理想时差异消失。[有限障碍](OBSTRUCTION.zh-CN.md)和[两槽插值](WITT_INTERPOLATION.md)考察如何使用 [OpenAI 的 abc 论文定理 2.1](https://github.com/openai/math/blob/main/preprints/The-abc-conjecture-December-11-2026/build/main.tex#L769-L850)。目前所用的编码缺少取包后的体积信息。

## 快速复算

在仓库根目录使用 Python 3.10 或更高版本，保留断言，无需第三方包。

~~~sh
python3 -B raw_margin.py
python3 -B direct.py
python3 -B witt_indices.py --check
~~~

三条命令依次核对数值表、条件性直接估计和未分歧小算例。它们不覆盖完整素数筛，也不能验证对原文的解释。详见[复算说明](REPRODUCING.zh-CN.md)。

## 中文专题笔记

部分笔记记录早期探索，假设各有不同。结论与限制以[研究报告](REPORT.zh-CN.md)为准。

| 主题 | 笔记 |
|---|---|
| 体积与同构 | [原生乘法](ACTION.md) · [整体下降](DESCENT.md) · [固定目标](CQU.md) · [局部对数格](LOCAL.md) · [等体积子包](HULL.md) · [复位投影](RADIAL.md) |
| 局部群与轨道 | [固定标签](GAP.md) · [群作用](GALOIS.md) · [剪切提升](LIFT.md) · [二进位置](DYADIC.md) · [野分歧](WILD.md) · [混合约化](MIXED.md) |
| 高度与参数 | [截断高度](HEIGHT.md) · [共轭参数](CONJUGATES.md) · [端点条件](ENDPOINTS.md) · [三标记覆盖](RIGIDITY.md) · [整数张量](INTEGERS.md) · [原生成元](GENERATOR.md) |
| 有理输入 | [分母](DENOMINATOR.md) · [一次系数](EXCESS.md) · [界的锐度](SHARPNESS.md) · [交比](LEGENDRE.md) · [有理 j 不变量](RATIONAL.md) |
| 插值与局部代数 | [Witt 增量](JETS.md) · [降维待审稿](TEICH_REVIEW.md) · [线性读数](LINEAR.md) · [精确余维](POLYNOMIAL.md) · [分歧扩张](RAMIFIED.md) · [单位作用](EQUIVARIANCE.md) · [多线性读数](TENSOR.md) |
| 算术检验 | [四次倍点](HEIGHT_ALT.md) · [张量空间](PACKET.md) · [参数族](FAMILY.md) · [单个好位](PRESSURE.md) · [早期输入](CERTIFICATE.md) · [Zhou 显式公式](ZHOU.md) |
| 比较的适用范围 | [可能像](SCOPE.md) · [数域条件](FIELDS.md) · [取包顺序](HULL_ORDER.md) · [算例 GEN50](COMPACT.md) · [两槽插值](WITT_INTERPOLATION.md) |

## 研究状态

2026 年 12 月 26 日研究稿。研究与内部交叉核查由同一 AI 系统的 50 个智能体分批完成，未经外部同行评议。本仓库的推导未在 Lean 中形式化。本稿不代表原论文作者或 OpenAI 的意见。

欢迎围绕具体公式提出更正。尤其希望核查 [RAW.zh-CN.md 式 (2)](RAW.zh-CN.md) 是否适用于 [IUT III 第 174 页](https://www.kurims.kyoto-u.ac.jp/~motizuki/Inter-universal%20Teichmuller%20Theory%20III.pdf#page=174) 规定的全部可能像。
