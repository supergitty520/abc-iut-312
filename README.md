# Testing IUT III, Corollary 3.12

**English (default)** · [简体中文](README.zh-CN.md)

Can the methods in OpenAI’s *The abc conjecture* supply the numerical comparison in Shinichi Mochizuki’s proof? We test the proposed connection using Witt power vectors and two explicit elliptic curves.

**Finding.** Under the interpretation examined here, the lower bound exceeds the upper bound in both examples. The key question is whether an intermediate estimate in IUT IV covers every image allowed by IUT III. **We have neither completed the proof of Corollary 3.12 nor found an unconditional counterexample to the original statement.**

## English reading guide

| English (default) | Focus | 简体中文 |
|---|---|---|
| [Research report](REPORT.md) | Main findings, assumptions and limits | [中文版](REPORT.zh-CN.md) |
| [The scaling test for the degree comparison](SCALE.md) | The inference from (xi-e) to (xi-f) on page 184 | [中文版](SCALE.zh-CN.md) |
| [Arithmetic examples A and B](RAW.md) | Local bounds, height estimates and two prime sieves | [中文版](RAW.zh-CN.md) |
| [A direct estimate using IUT III](DIRECT.md) | Which operations the conditional bound covers | [中文版](DIRECT.zh-CN.md) |
| [When power vectors span the Witt ghost image](POWERS.md) | Generation thresholds and the effect of taking hulls | [中文版](POWERS.zh-CN.md) |
| [Applying OpenAI’s finite obstruction theorem](OBSTRUCTION.md) | What the interpolation argument can exclude | [中文版](OBSTRUCTION.zh-CN.md) |
| [Reproduction guide and expected output](REPRODUCING.md) | Short checks and full-interval computations | [中文版](REPRODUCING.zh-CN.md) |

## Comparing the bounds

In [IUT III, Corollary 3.12](https://www.kurims.kyoto-u.ac.jp/~motizuki/Inter-universal%20Teichmuller%20Theory%20III.pdf#page=173), Shinichi Mochizuki compares a specified number $`Q`$ with a signed log-volume $`B_\Theta`$. If the fractional ideals used on [page 28 of the proof of IUT IV, Theorem 1.10](https://www.kurims.kyoto-u.ac.jp/~motizuki/Inter-universal%20Teichmuller%20Theory%20IV.pdf#page=28) give an upper bound $`U`$ for that same volume, then

```math
Q \le B_\Theta \le U.
```

This lets us compare the endpoints without computing the volume between them. Set $`\ell=6000000001`$ and $`A'=(\ell+1)/4`$. The comparison requires a nonnegative difference. Dividing by $`A'`$ and adding a positive allowance gives the weaker necessary condition

```math
\frac{U-Q}{A'}+\frac{\log 2}{2}\ge 0.
```

[Data and derivation for A and B](RAW.md) · [Calculation script](raw_margin.py)

| Input | Estimate used | Upper bound after allowance |
|---|---|---:|
| A | Average the rounding terms at bad places | −0.3015477 |
| B | Use the coarser bound at bad places and refine the ramification estimate at 5 | −1.3935311 |
| B | Average the rounding terms and refine the estimate at 5 | −5.1268644 |

**What does the negative sign tell us?** Under the stated assumptions, no real number can satisfy both bounds. The sign alone cannot identify the faulty step. With the looser constants used later in IUT IV, the upper bound can become positive. This test therefore does not refute the final theorem of IUT IV.

## Open questions

**What does the isomorphism preserve?** The [scaling test](SCALE.md) explains why an isomorphism alone need not determine a particular numerical value. Other notes examine the [range of possible images](SCOPE.md), the [field assumptions](FIELDS.md) and the [order of hull operations](HULL_ORDER.md).

**Can we avoid using IUT IV?** Our [direct estimate](DIRECT.md) treats an explicit class of transformations. Applying it to the original corollary still requires a proof that the same bound covers every admissible image. [Example GEN50](COMPACT.md) gives a smaller arithmetic test with a single script.

**Does the failure of generation affect volume?** Over $`W(\mathbb F_{p^d})[t]`$, we derive the [threshold](POWERS.md) $`s\le d+1`$ for power vectors to span the full image of the Witt ghost map. Beyond that length, the integral span misses some directions. Taking the smallest fractional ideal in each coordinate erases the difference. Our notes on [finite obstructions](OBSTRUCTION.md) and [two-coordinate interpolation](WITT_INTERPOLATION.md) explore [Theorem 2.1 of OpenAI’s abc paper](https://github.com/openai/math/blob/main/preprints/The-abc-conjecture-December-11-2026/build/main.tex#L769-L850). The encoding studied here does not capture the volume after taking the hull.

## Quick checks

Run these commands from the repository root with Python 3.10 or later and assertions enabled. They use only the standard library.

~~~sh
python3 -B raw_margin.py
python3 -B direct.py
python3 -B witt_indices.py --check
~~~

The commands check the table, the conditional direct estimate and small unramified examples, respectively. They omit the full prime sieves and cannot settle the interpretation of the original papers. See the [reproduction guide](REPRODUCING.md).

## Supporting notes in Chinese

The following 41 supporting notes are in Chinese. Some explore different assumptions. See the [research report](REPORT.md) for the conclusions and their limits.

| Topic | Notes |
|---|---|
| Volumes and isomorphisms | [Multiplication](ACTION.md) · [Descent](DESCENT.md) · [Fixed targets](CQU.md) · [Log lattices](LOCAL.md) · [Equal-volume subhulls](HULL.md) · [Complex places](RADIAL.md) |
| Local groups and orbits | [Fixed labels](GAP.md) · [Group actions](GALOIS.md) · [Lifting shears](LIFT.md) · [Dyadic places](DYADIC.md) · [Wild ramification](WILD.md) · [Mixed reduction](MIXED.md) |
| Heights and parameters | [Truncation](HEIGHT.md) · [Conjugates](CONJUGATES.md) · [Endpoints](ENDPOINTS.md) · [Marked covers](RIGIDITY.md) · [Integral tensors](INTEGERS.md) · [Original generators](GENERATOR.md) |
| Rational inputs | [Denominators](DENOMINATOR.md) · [Linear term](EXCESS.md) · [Sharpness](SHARPNESS.md) · [Cross-ratios](LEGENDRE.md) · [Rational j](RATIONAL.md) |
| Interpolation and local algebra | [Increments](JETS.md) · [Draft on dimension reduction](TEICH_REVIEW.md) · [Linear maps](LINEAR.md) · [Codimension](POLYNOMIAL.md) · [Ramification](RAMIFIED.md) · [Unit actions](EQUIVARIANCE.md) · [Multilinear maps](TENSOR.md) |
| Arithmetic checks | [Four doublings](HEIGHT_ALT.md) · [Tensor spaces](PACKET.md) · [Families](FAMILY.md) · [One good place](PRESSURE.md) · [Earlier inputs](CERTIFICATE.md) · [Zhou’s formulas](ZHOU.md) |
| Scope of the comparison | [Possible images](SCOPE.md) · [Field assumptions](FIELDS.md) · [Order of hull operations](HULL_ORDER.md) · [Example GEN50](COMPACT.md) · [Two-coordinate interpolation](WITT_INTERPOLATION.md) |

## Research status

Research draft dated 26 December 2026. Fifty agents from a single AI system worked in batches on the research and internal checks. The arguments have not undergone external peer review or formalization in Lean. This draft does not speak for OpenAI or the authors of the papers cited.

We welcome corrections tied to specific formulas. The central question is whether [equation (2) in the arithmetic note](RAW.md) covers every possible image allowed on [page 174 of IUT III](https://www.kurims.kyoto-u.ac.jp/~motizuki/Inter-universal%20Teichmuller%20Theory%20III.pdf#page=174).
