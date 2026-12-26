# 如何复算

[English](REPRODUCING.md) · **简体中文** · [中文索引](README.zh-CN.md) · [研究报告](REPORT.zh-CN.md)

所有命令从仓库根目录执行。使用 Python 3.10 或更新版本，打开断言。请勿使用优化开关或设置 PYTHONOPTIMIZE。主算例的输入和验证代码都在仓库里，运行时无需下载数据库。

## 1　核对首页表格

~~~sh
python3 -B raw_margin.py
python3 -B direct.py
~~~

[raw_margin.py](raw_margin.py) 逐行输出输入名、两个布尔参数、坏位项、其余项和合计。合计含额外容差。参数与 [RAW.zh-CN.md 第 6、7 节](RAW.zh-CN.md) 的记号关系如下。

| 输入 | half | tame5 | $`f`$ | $`C_5`$ | 合计上界 |
|---|---|---|---:|---:|---:|
| A | True | False | $`1/2`$ | $`43/12`$ | −0.3015477 |
| B | False | True | $`1`$ | $`2`$ | −1.3935311 |
| B | True | True | $`1/2`$ | $`2`$ | −5.1268644 |

程序把上界向上取到七位小数。[报告](REPORT.zh-CN.md)进一步放宽至六位。程序还会输出替代的数域与参数设置。例如 B 组在两个参数都取 False 时得到 +1.1547455，这一估计不足以判断差额的符号。

[direct.py](direct.py) 检验的是 [DIRECT.zh-CN.md](DIRECT.zh-CN.md) 给定的像范围。第一组固定素数、未使用较强扭点估计的两行合计为 −0.2985204 和 −0.3255604。两段程序都只检查公式的算术，前提依赖下一节和文中的推导。

## 2　从输入核验 A、B

使用支持 128 位整数的 C++17 编译器，例如 GCC 或 Clang。先核对 17 个点、局部计算和[四次倍点高度界](HEIGHT_ALT.md)，再编译两套筛程序做对照。

~~~sh
python3 -B raw_data.py
python3 -B raw_local.py
python3 -B raw_affine.py
python3 -B raw_height_alt.py
mkdir -p .work
TMPDIR="$PWD/.work" c++ -O3 -Wall -Wextra -std=c++17 wide_support.cpp -o .work/wide_support
TMPDIR="$PWD/.work" c++ -O3 -Wall -Wextra -std=c++17 independent_support.cpp -o .work/independent_support
python3 -B raw_controls.py
~~~

macOS 上的 Clang 如遇模块缓存问题，可在两条编译命令中加 -fno-modules。四次倍点所得上界应分别为 4404589115 和 10990293576。对照程序应在两套筛中都检出四个预设异常，并对 A、B 各核查 9588 个小素数。控制程序本身应正常退出。

### 全区间筛查

以下为长时间计算。两套程序共用输入，各自采用不同的算术实现。请显式指定两组。

~~~sh
python3 -B raw_support.py A B
python3 -B independent_support.py A B
~~~

- 对每个输入，第一套应输出 PASS 100001 60000000011 2524028563，第二套应输出 OK 100001 60000000011 2524028563。组名在行首。两个脚本都应以状态码 0 退出。
- 这一步核验 [RAW.zh-CN.md 第 4 节](RAW.zh-CN.md) 的支撑条件。此前每个输入每套筛耗时约 1.9 至 2.6 小时。运行记录与区间端点见同文第 9 节。
- 如需独立检查七次倍点高度，另运行 [raw_height.py](raw_height.py)。可使用 gmpy2 加速。另有一套较早的输入，见 [CERTIFICATE.md](CERTIFICATE.md)，使用的假设和编译目标不同。

### 辅助素数区间与替代条件

~~~sh
python3 -B direct.py --sieve
python3 -B family.py --sieve
python3 -B pressure.py --sieve
~~~

这三条命令重数辅助素数，分别对应[直接估计](DIRECT.zh-CN.md)、[同一曲线的参数族](FAMILY.md)与[单个好位的估计](PRESSURE.md)。省略 --sieve 只核对公式及预置的计数。辅助素数计数与前面的支撑条件是两项独立检查。

## 3　Witt 幂图与单位作用

以下脚本使用 Python 标准库。每项只检验程序枚举的有限情形，通用推导请读[幂图阈值](POWERS.zh-CN.md)、[多项式环](POLYNOMIAL.md)、[分歧扩张](RAMIFIED.md)、[单位作用](EQUIVARIANCE.md)和[张量读数](TENSOR.md)。

~~~sh
python3 -B witt_indices.py --check
python3 -B polynomial_check.py
python3 -B linearity_check.py
python3 -B raw_witt.py
python3 -B ramified_check.py
python3 -B ramified_smith.py
python3 -B equivariance.py
python3 -B tensor_check.py
~~~

## 4　其他算例

- [GEN50](COMPACT.md) 的独立算术核验仅需 [compact.py](compact.py) 和 gmpy2。安装该依赖后运行下列命令。此例不要求 IV 的额外 Legendre 域条件。
- [GEN41](ZHOU.md) 给出另一种显式不等式的检验。完整坐标程序 [full_point.py](full_point.py) 需要 gmpy2，耗时和内存占用较大。
- [有理点搜索](SHARPNESS.md)中用到的部分候选检索程序需要 python-flint、numpy、gmpy2。复核 A、B 不需要运行搜索程序。

~~~sh
python3 -B compact.py
~~~

### 有理交比和有理 j 不变量

在 Bash 或 Zsh 中运行。以下命令分别对应 [LEGENDRE.md](LEGENDRE.md) 和 [RATIONAL.md](RATIONAL.md)。Python 接收筛程序的标准输出，并检查行数和区间。

~~~sh
set -o pipefail
mkdir -p .work
TMPDIR="$PWD/.work" c++ -std=c++17 -O3 -Wall -Wextra abc_enumerate.cpp -o .work/abc_enumerate
.work/abc_enumerate 100000000 | python3 -B legendre_check.py 8987
TMPDIR="$PWD/.work" c++ -std=c++17 -O3 -Wall -Wextra rational_sieve.cpp -o .work/rational_sieve
python3 -B rational_cases.py 1000000000000000 | .work/rational_sieve | python3 -B rational_check.py 73
~~~

更大的有理 j 不变量枚举可改用下列参数。

~~~sh
python3 -B rational_cases.py 1000000000000000000 | .work/rational_sieve | python3 -B rational_check.py 222
~~~

## 5　复核的边界

程序能发现输入、区间、计数或代数运算中的部分错误。它们不能决定 IUT 的原定义是否满足本稿采用的假设。读者可以从 [SCOPE.md](SCOPE.md) 与 [FIELDS.md](FIELDS.md) 开始逐项核查这些前提，再据此评估[主报告](REPORT.zh-CN.md)。
