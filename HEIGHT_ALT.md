# 用四次倍点核验 A、B 的高度

本节独立复核 [RAW.zh-CN.md 第 3 节](RAW.zh-CN.md) 中两组点的 $`\log|uz|`$ 上界。仍用同一组有理点和系数。验算程序 [raw_height_alt.py](raw_height_alt.py) 从 raw_data.py 读入数据并调用输入检查，另行实现弦切法、倍点、高度误差和对数区间。只需 Python 3.10 或以上的标准库，在本项目目录运行

~~~sh
python3 -B raw_height_alt.py
~~~

| 组别 | 规范高度的开区间 | $`\log\lvert uz\rvert`$ 的严格上界 | RAW.zh-CN.md 采用的 $`L_0`$ |
|---|---|---:|---:|
| A | $`(1461829557,1468196322)`$ | 4404589115 | 4450000000 |
| B | $`(3641571198,3663431142)`$ | 10990293576 | 11200000000 |

本项只核验高度。RAW.zh-CN.md 第 4 节关于素数支持的检验仍须单独完成。

## 1　调整实处的高度

沿用 RAW.zh-CN.md 的辅助曲线 $`w^2=t^3+B`$，其中
```math
 B=2^4\cdot3^3\cdot7^3 PR,\qquad B/27\equiv2\pmod9.
```
若 $`t=X/Z`$，$`(X,Z)=1`$，$`Z>0`$，记
```math
 H_*=\max(|X|,B^{1/3}Z),\qquad h_*=\log H_*.
```
这里 $`Z`$ 是横坐标的普通分母，在 $`t=u/z^2`$ 的写法中等于 $`z^2`$。由于 $`0\le h_*-h\le(\log B)/3`$，按 [Silverman，第 VIII 章第 9 节](https://www.math.ens.psl.eu/~obenoist/refs/Silverman.pdf#page=264) 的规范高度仍有
```math
 \widehat h(S)=\lim_{r\to\infty}\frac{h_*(t(2^rS))}{2\cdot4^r}.
```
辅助曲线没有非零有理二阶点，因 $`v_P(B)=1`$ 排除了 $`t^3=-B`$。这保证有限有理点的连续倍点都有横坐标。

令
```math
 W=X^3+BZ^3,\qquad f=X(W-9BZ^3),\qquad g=4ZW .
```
倍点的横坐标为 $`f/g`$。先不约分，定义
```math
 R_*=\frac{\max(|f|,B^{1/3}|g|)}{H_*^4}.
```
则
```math
 \frac78\le R_*\le9. \tag{1}
```
事实上，若 $`|X|\le B^{1/3}Z`$，写 $`r=X/(B^{1/3}Z)`$，有
```math
 R_*=\max(|r(r^3-8)|,4|1+r^3|).
```
上界显然。$`|r|\ge1/2`$ 时第一项至少 $`7/2`$，$`|r|<1/2`$ 时第二项至少 $`7/2`$。若 $`|X|>B^{1/3}Z`$，写 $`s=B^{1/3}Z/X`$，有
```math
 R_*=\max(|1-8s^3|,4|s(1+s^3)|).
```
上界仍为 9。$`s\le0`$ 时第一项至少 1，$`0< s\le1/4`$ 时第一项至少 $`7/8`$，$`s\ge1/4`$ 时第二项至少 1。

记 $`G=\gcd(f,g)>0`$，则有精确等式
```math
 h_*(f/g)-4h_*(X/Z)=\log R_*-\log G . \tag{2}
```
对任意约分的 $`X/Z`$，$`G\mid36B^2`$。的确，$`\gcd(f,Z)=1`$，而 $`\gcd(f,W)=\gcd(9BXZ^3,W)\mid 9B^2`$，因为 $`\gcd(W,Z)=1`$ 且 $`\gcd(W,X)\mid B`$。由 (1)、(2)，左边至少为 $`-\log(288B^2/7)>-300`$，最后一步用 $`B<2^{129}`$。将各次误差除以 $`2\cdot4^{r+1}`$ 后求和，得到 $`h_*(t)/2\le\widehat h(S)+50`$。特别地，对于最终的线性组合 $`S`$，
```math
 \log|uz|\le\frac32h_*(t)\le3\widehat h(S)+150 . \tag{3}
```
下面求得的正高度排除 $`S`$ 为无穷远点。$`B`$ 不是平方，故 $`u`$ 也不为零。

## 2　四次倍点后公因子的稳定性

对于 17 个给定点和 136 个不同下标的两点和，程序逐个对四次倍点后的约分坐标 $`X/Z`$ 检验
```math
 \gcd(X,7PR)=1,\qquad
 2\mid X\Longrightarrow4\mid X,\qquad
 3\mid X\Longrightarrow X/3\equiv Z\not\equiv0\pmod3 . \tag{4}
```
这些条件在继续倍点时保持，且各点此后的公因子恒为
```math
 G=2^{6\,\mathbf1_{2\mid X}}3^{4\,\mathbf1_{3\mid X}}. \tag{5}
```

- 若 $`p\mid B`$ 且 $`p\nmid X`$，则 $`f\equiv X^4\not\equiv0\bmod p`$。因此 $`p\nmid G`$，约分后横坐标分子仍为单位。因 $`G\mid36B^2`$，只须再讨论 $`2\mid X`$ 或 $`3\mid X`$。
- 若 $`4\mid X`$，则 $`Z`$ 为奇数，$`v_2(W)=4`$，$`v_2(g)=6`$。由 $`W-9BZ^3=X^3-8BZ^3`$ 得 $`v_2(f)\ge8`$。所以 $`v_2(G)=6`$，约分后分子仍被 4 整除。
- 若 $`3\mid X`$，设 $`a=X/(3Z)\equiv1\bmod3`$。因 $`a^3\equiv1\bmod9`$，有 $`W=27Z^3(a^3+B/27)`$，$`v_3(W)=4`$。又 $`v_3(9BZ^3)=5`$，故 $`v_3(f)=5,\ v_3(g)=4`$，$`v_3(G)=4`$。新横坐标除以 3 等于 $`a(W-9BZ^3)/(4W)\equiv1\bmod3`$，故 (4) 继续成立。

## 3　逐点区间与合计

取 $`r=4`$，$`X/Z=t(2^r S)`$，$`M=\max(|X|^3,B Z^3)`$。此时 $`h_*=(\log M)/3`$。由 (1)、(2)、(5)，往后每次误差都在 $`[\log(7/(8G)),\log(9/G)]`$ 内。利用
$`\sum_{j=r}^{\infty}1/(2\cdot4^{j+1})=1/(6\cdot4^r)`$
得到
```math
 \frac{\log(7M)-\log(8G)}{6\cdot4^r}
 \le\widehat h(S)\le
 \frac{\log(9M)-\log G}{6\cdot4^r}. \tag{6}
```
所有取对数的参数都是正整数。程序以 2 的幂将参数缩至 $`[1,2]`$。超过 60 个二进位时，截取最高 60 位作下端，最高 60 位加一作上端，两端按相同的幂次缩放。对缩放后的有理数 $`x`$，令 $`y=(x-1)/(x+1)`$，使用
```math
 0\le\log x-2\sum_{j=0}^{15}\frac{y^{2j+1}}{2j+1}
 \le\frac{2y^{33}}{33(1-y^2)} .
```
下端向下、上端向上取整到 $`10^{-15}`$ 的格点，$`\log 2`$ 同样处理。全程使用整数和分数，不需要实际开立方根。

给定向量 $`(v_i)`$ 和 $`s=\sum v_i`$，按规范高度二次型的恒等式
```math
 \widehat h\left(\sum_i v_i S_i\right)=
 \sum_i v_i(2v_i-s)\widehat h(S_i)
 +\sum_{i< j}v_i v_j\widehat h(S_i+S_j)
```
合并 (6)，各系数为负时交换所乘的区间端点。规范高度上下端分别向外取整。将未取整的上端代入 (3)，再向上取整，即得表中第三列。
