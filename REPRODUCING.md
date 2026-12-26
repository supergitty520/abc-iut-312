# Reproducing the calculations

**English** · [简体中文](REPRODUCING.zh-CN.md) · [English index](README.md) · [Research report](REPORT.md)

Run all commands from the repository root with Python 3.10 or later and assertions enabled. Leave `PYTHONOPTIMIZE` unset and avoid Python optimization flags. The repository includes the inputs and verification code for the main examples. No database download is required.

## 1. Check the table in the README

~~~sh
python3 -B raw_margin.py
python3 -B direct.py
~~~

For each parameter combination, [raw_margin.py](raw_margin.py) prints the input label, two Boolean flags, the contribution from the bad places, the remaining terms, and the total. The total includes an extra allowance. The table matches the flags to the notation in [Sections 6 and 7 of RAW.md](RAW.md).

| Input | half | tame5 | $`f`$ | $`C_5`$ | Upper bound on the total |
|---|---|---|---:|---:|---:|
| A | True | False | $`1/2`$ | $`43/12`$ | −0.3015477 |
| B | False | True | $`1`$ | $`2`$ | −1.3935311 |
| B | True | True | $`1/2`$ | $`2`$ | −5.1268644 |

The program rounds upper bounds upward to seven decimal places. The [report](REPORT.md) relaxes them further by rounding upward to six places. The output also covers alternative number fields and parameter choices. For example, setting both flags to `False` for B gives +1.1547455. This upper bound leaves the sign of the difference undetermined.

[direct.py](direct.py) checks the range of possible images specified in [DIRECT.md](DIRECT.md). The first pair of rows uses a fixed prime and omits the stronger torsion-point estimate. The totals are −0.2985204 and −0.3255604. Both scripts check only the arithmetic in the formulas. The assumptions behind those formulas require the checks in the next section and the arguments in the research notes.

## 2. Verify A and B from the inputs

Use a C++17 compiler with 128-bit integer support, such as GCC or Clang. First check the 17 points, the local computations, and the [height bounds obtained by four successive doublings](HEIGHT_ALT.md). Then compile both sieve implementations and run the controls.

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

If Clang on macOS encounters module cache problems, add `-fno-modules` to both compilation commands. The four doublings should yield upper bounds of 4404589115 for A and 10990293576 for B. The control script should confirm that both sieves detect all four deliberately introduced exceptions. It should also check 9588 small primes for each input and exit successfully.

### Sieve the full interval

These calculations can take several hours. The two programs share the same inputs and implement the arithmetic independently. Specify both inputs explicitly.

~~~sh
python3 -B raw_support.py A B
python3 -B independent_support.py A B
~~~

- For each input, the first script should print `PASS 100001 60000000011 2524028563` and the second should print `OK 100001 60000000011 2524028563`, each preceded by the input label on the same line. Both scripts should exit with status 0.
- This step checks the support condition in [Section 4 of RAW.md](RAW.md). Previous runs took about 1.9 to 2.6 hours per input per sieve. Section 9 of the same document records the runs and the interval endpoints.
- For an independent height check using seven successive doublings, run [raw_height.py](raw_height.py). The optional `gmpy2` package speeds up this computation. [CERTIFICATE.md](CERTIFICATE.md) describes an earlier set of inputs with different assumptions and build targets.

### Auxiliary primes and alternative assumptions

~~~sh
python3 -B direct.py --sieve
python3 -B family.py --sieve
python3 -B pressure.py --sieve
~~~

These commands recount the auxiliary primes for the [direct estimate](DIRECT.md), the [parameter family on a fixed curve](FAMILY.md), and the [estimate at a single place of good reduction](PRESSURE.md), respectively. Omitting `--sieve` checks only the formulas and the preset counts. Counting auxiliary primes and checking the support condition above are independent tasks.

## 3. Witt power maps and the action of units

These scripts use the Python standard library. Each checks only the finite set of cases it enumerates. For the general arguments, see the [generation threshold](POWERS.md), [polynomial rings](POLYNOMIAL.md), [ramified extensions](RAMIFIED.md), [the action of units](EQUIVARIANCE.md), and [maps on tensor products](TENSOR.md).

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

## 4. Additional examples

- The standalone arithmetic check for [GEN50](COMPACT.md) requires only [compact.py](compact.py) and `gmpy2`. Install the package before running the command below. This example does not require the additional Legendre field condition in IUT IV.
- [GEN41](ZHOU.md) tests another explicit inequality. The full coordinate calculation in [full_point.py](full_point.py) requires `gmpy2` and takes substantial time and memory.
- Some programs used to [search for rational points](SHARPNESS.md) require `python-flint`, `numpy`, and `gmpy2`. You can verify A and B without running the search programs.

~~~sh
python3 -B compact.py
~~~

### Rational cross-ratios and rational $`j`$-invariants

Run these commands in Bash or Zsh. The two pipelines correspond to [LEGENDRE.md](LEGENDRE.md) and [RATIONAL.md](RATIONAL.md), respectively. The Python checkers read the standard output of the sieves and check the row counts and intervals.

~~~sh
set -o pipefail
mkdir -p .work
TMPDIR="$PWD/.work" c++ -std=c++17 -O3 -Wall -Wextra abc_enumerate.cpp -o .work/abc_enumerate
.work/abc_enumerate 100000000 | python3 -B legendre_check.py 8987
TMPDIR="$PWD/.work" c++ -std=c++17 -O3 -Wall -Wextra rational_sieve.cpp -o .work/rational_sieve
python3 -B rational_cases.py 1000000000000000 | .work/rational_sieve | python3 -B rational_check.py 73
~~~

Use the following parameters for the larger enumeration of rational $`j`$-invariants.

~~~sh
python3 -B rational_cases.py 1000000000000000000 | .work/rational_sieve | python3 -B rational_check.py 222
~~~

## 5. Scope of verification

The programs can catch some errors in inputs, intervals, counts, or algebraic operations. They cannot determine whether the original definitions in IUT satisfy the assumptions used here. Start with [SCOPE.md](SCOPE.md) and [FIELDS.md](FIELDS.md) to review those assumptions one by one before assessing the [main report](REPORT.md).
