# IUT III 推论 3.12 的数值检验与 Witt 幂图

**研究结论**　按本稿对 IUT III 和 IV 的解读，两组算术输入给出的下界高于上界。尚未确定两处原文是否确实约束同一个量。这项工作没有补全推论 3.12，也没有给出原推论的无条件反例。

[结论与适用范围](REPORT.md) · [主算例 A 和 B](RAW.md) · [复算说明](REPRODUCING.md) · [局部代数](POWERS.md)

## 一项可以复算的比较

望月新一在 [IUT III 推论 3.12](https://www.kurims.kyoto-u.ac.jp/~motizuki/Inter-universal%20Teichmuller%20Theory%20III.pdf#page=173) 中要比较一个指定的数 $Q$ 和一个对数体积 $B_\Theta$。如果 [IUT IV 定理 1.10 证明第 28 页](https://www.kurims.kyoto-u.ac.jp/~motizuki/Inter-universal%20Teichmuller%20Theory%20IV.pdf#page=28) 所用的分式理想确实给同一体积提供上界 $U$，就必须有

$$
Q \le B_\Theta \le U.
$$

我们可以暂时不用算出中间的体积，直接比较两端。取 $\ell=6000000001$、$A'=(\ell+1)/4$，把差额除以 $A'$ 后，再加上正的容差 $(\log 2)/2$。若上述比较成立，结果应当非负。[两组输入](RAW.md) 在下列条件下给出负的上界。

| 输入 | 代入的估计 | 放宽后差额的上界 |
|---|---|---:|
| A | 在坏位保留取整平均 | −0.3015477 |
| B | 在坏位使用较松的界，另计素数 5 处的分歧 | −1.3935311 |
| B | 在坏位保留取整平均，另计素数 5 处的分歧 | −5.1268644 |

**如何理解负号？** 它表明在所列前提下，没有实数能同时满足两端的要求。它无法单独指出哪一步出了问题。换用第四篇中更宽松的最终常数，上界可以为正。因此本稿也没有否定第四篇的最终定理。

## 哪些问题仍然开放

- **体积比较。** [伸缩检验](SCALE.md) 讨论为什么仅有同构还不足以确定输入的数值。[范围核查](SCOPE.md)、[数域条件](FIELDS.md) 和 [取包顺序](HULL_ORDER.md) 分别检查这项比较依赖的前提。
- **绕开第四篇。** [直接估计](DIRECT.md) 允许一组明确列出的变换。若要把它用于原推论，仍须证明原文允许的全部像都受同一上界约束。可先看[单脚本算例 GEN50](COMPACT.md)。
- **与 abc 方法的联系。** 对 $W(\mathbb F_{p^d})[t]$，本稿推导出幂图张成全部 Witt 鬼像的阈值 $s\le d+1$。超过阈值后会缺少某些整方向，但逐坐标取最小分式理想时差异消失。见[阈值](POWERS.md)、[首次失败的维数](POLYNOMIAL.md)和[单位作用](EQUIVARIANCE.md)。[有限障碍](OBSTRUCTION.md)与[两槽插值](WITT_INTERPOLATION.md)考察如何使用 [OpenAI 的 abc 论文定理 2.1](https://github.com/openai/math/blob/main/preprints/The-abc-conjecture-December-11-2026/build/main.tex#L769-L850)。所用编码尚未包含取包后的体积信息。

## 快速复算

在仓库根目录使用 Python 3.10 或更高版本，保留断言，无需第三方包。

~~~sh
python3 -B raw_margin.py
python3 -B direct.py
python3 -B witt_indices.py --check
~~~

第一条命令重算表中各项及其他参数组合，第二条计算条件性直接估计，第三条核对小规模未分歧算例。它们不覆盖完整素数筛，也不能验证对原文的解释。完整命令、参数对应和预期输出见[复算说明](REPRODUCING.md)。

<details>
<summary>按主题浏览研究笔记</summary>

以下包含早期探索和待审草稿。各文稿采用的假设可能不同，主结论与限制请以[研究报告](REPORT.md)为准。

| 主题 | 笔记 |
|---|---|
| 体积与同构 | [原生乘法](ACTION.md) · [整体下降](DESCENT.md) · [固定目标](CQU.md) · [局部对数格](LOCAL.md) · [等体积子包](HULL.md) · [复位投影](RADIAL.md) |
| 局部群与轨道 | [固定标签](GAP.md) · [群作用](GALOIS.md) · [剪切提升](LIFT.md) · [二进位置](DYADIC.md) · [野分歧](WILD.md) · [混合约化](MIXED.md) |
| 高度与参数 | [截断高度](HEIGHT.md) · [共轭参数](CONJUGATES.md) · [端点条件](ENDPOINTS.md) · [三标记覆盖](RIGIDITY.md) · [整数张量](INTEGERS.md) · [原生成元](GENERATOR.md) |
| 有理输入 | [分母](DENOMINATOR.md) · [一次系数](EXCESS.md) · [界的锐度](SHARPNESS.md) · [交比](LEGENDRE.md) · [有理 j 不变量](RATIONAL.md) |
| 插值与局部代数 | [Witt 增量](JETS.md) · [待复核的降维草稿](TEICH_REVIEW.md) · [线性读数](LINEAR.md) · [分歧整数环](RAMIFIED.md) · [多线性读数](TENSOR.md) |
| 算术检验 | [四次倍点](HEIGHT_ALT.md) · [张量空间](PACKET.md) · [参数族](FAMILY.md) · [单个好位](PRESSURE.md) · [早期输入](CERTIFICATE.md) · [Zhou 显式公式](ZHOU.md) |

</details>

## 研究状态

2026 年 12 月 26 日研究稿。研究与内部交叉核查由同一 AI 系统的 50 个智能体分批完成，未经外部同行评议。本仓库的推导未在 Lean 中形式化。引用的论文与软件各自独立，本稿不代表原论文作者或 OpenAI 的意见。

欢迎围绕具体公式提出更正。对原推论最关键的问题是 [RAW.md 式 (2)](RAW.md) 是否适用于 [IUT III 第 174 页](https://www.kurims.kyoto-u.ac.jp/~motizuki/Inter-universal%20Teichmuller%20Theory%20III.pdf#page=174) 规定的全部可能像。
