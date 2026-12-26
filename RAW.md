# A numerical consistency test for Corollary 3.12 of IUT III and the proof of Theorem 1.10 of IUT IV

**English** · [简体中文](RAW.zh-CN.md) · [English index](README.md) · [Research report](REPORT.md) · [Reproduction guide](REPRODUCING.md)

This research draft has not undergone external peer review. Both inputs A and B passed the full-interval check in Section 4. Under the reading of the source texts in Section 1, the two estimates are numerically incompatible. That fact alone does not determine whether the difficulty lies in IUT III or IUT IV.

## 1. A necessary condition

Write $`Q`$ for Shinichi Mochizuki’s $`-|\log(q)|`$ and $`B_\Theta`$ for $`-|\log(\Theta)|`$. The original text defines the latter as a signed log-volume. We ask whether the following two claims can hold simultaneously.

- [IUT III, Corollary 3.12, pp. 173–174](https://www.kurims.kyoto-u.ac.jp/~motizuki/Inter-universal%20Teichmuller%20Theory%20III.pdf#page=173) gives the lower bound $`Q\le B_\Theta`$.
- [IUT IV, proof of Theorem 1.10, steps (iv)–(vii), pp. 26–30](https://www.kurims.kyoto-u.ac.jp/~motizuki/Inter-universal%20Teichmuller%20Theory%20IV.pdf#page=26) gives upper bounds for the same volume, place by place. We use only the **volume of the rightmost fractional ideal** referred to at the beginning of page 28. The calculation requires neither a new definition of “possible images” nor the assumption that all of them lie in some intermediate lattice on page 27.

Specifically, take the field of moduli to be $`\mathbb Q`$, and set $`m=(\ell-1)/2`$, $`j=1,\ldots,m`$, and $`n=j+1`$. There is just one place of the field of moduli above each rational prime $`p`$. The tuple on page 27 of IUT IV therefore consists of that place repeated $`n`$ times. Write $`k`$ for the chosen completion, $`O=O_k`$, $`e=e(k/\mathbb Q_p)`$, and $`d=v_p(\mathfrak D_{k/\mathbb Q_p})`$, with the normalization $`v_p(p)=1`$. Let $`J`$ be the $`j`$-invariant of the elliptic curve. Set $`q_p=\max(0,-v_p(J))`$. In these examples we select all poles as bad places. Following [IUT IV, Propositions 1.1, 1.2, and 1.4, pp. 9–10 and 13](https://www.kurims.kyoto-u.ac.jp/~motizuki/Inter-universal%20Teichmuller%20Theory%20IV.pdf#page=10), put

```math
 a_p=\begin{cases} 2,&p=2,\\ \lceil e/(p-2)\rceil/e,&p>2,\end{cases}
 \quad b_p=\lfloor\log_p(pe/(p-1))\rfloor-1/e,\quad
 \lambda_{p,j}=q_p j^2/(2\ell).
```

At a rational prime that ramifies in $`K`$, let $`\widetilde R`$ be the integral closure of $`O^{\otimes_{\mathbb Z_p}n}`$. The rightmost ideal used in IUT IV is

```math
 D_{p,j}=p^{\lfloor\lambda_{p,j}-n(d+a_p)\rfloor-nb_p}\widetilde R.
```

A fractional exponent simply specifies a lower bound on the valuation in each component. Each component contains a copy of $`k`$, and the exponent lies in $`e^{-1}\mathbb Z`$. For $`r\in e^{-1}\mathbb Z`$, consider multiplication in each component by an element of valuation $`r`$. Its $`e`$-th power is multiplication by $`p^{er}`$ followed by multiplication by a unit. Units preserve the ring of integers, so multiplicativity of the Haar modulus gives a volume shift of $`-r\log p`$ in the original normalization. Since $`\mu(\widetilde R)=0`$ and $`\mu(p\,\widetilde R)=-\log p`$, the volume of the ideal is exactly

```math
 W_{p,j}:=\big(-\lfloor\lambda_{p,j}-n(d+a_p)\rfloor+nb_p\big)\log p .
 \tag{1}
```

At the remaining finite places set $`W_{p,j}=0`$, and at infinity set $`W_{\infty,j}=n\log\pi`$. The opening of page 28 of IUT IV states that an upper bound for the volume on the right gives an upper bound for the volume of the holomorphic hull in question. Pages 29 and 30 give bounds for the other two types of places. Combining these statements, the only upper bound we need is

```math
 B_\Theta\le U:=\sum_{p\le\infty}\frac1m\sum_{j=1}^m W_{p,j}.
 \tag{2}
```

[IUT III, Proposition 3.9, pp. 115–117](https://www.kurims.kyoto-u.ac.jp/~motizuki/Inter-universal%20Teichmuller%20Theory%20III.pdf#page=115) specifies the shifts under multiplication by $`p`$ and by $`\exp(1)`$, the averaging over labels, and the sum over places. Pages 26–30 of IUT IV follow the same rules. Page 28 states that an upper bound on the volume on the right suffices and then gives one such bound. Step (vi) on page 29 and step (vii) on page 30 follow the same reasoning after establishing explicit containments. Step (viii) on page 30 adds the local upper bounds. One of our tests does not require the exact value in (1). In the [last group of formulas in the proof of Proposition 1.4(iii), IUT IV, p. 14](https://www.kurims.kyoto-u.ac.jp/~motizuki/Inter-universal%20Teichmuller%20Theory%20IV.pdf#page=14), the first upper bound the author gives for the same volume on the right is precisely

```math
 W_{p,j}\le\big(-\lambda_{p,j}+n(d+a_p+b_p)+1\big)\log p .
 \tag{2a}
```

For the row with $`f=1`$ for input B below, it suffices to use (2a) at all ramified places and to follow pages 29–30 at the other places.

**A necessary condition is $`Q\le U`$.** Ordinary number field and local field arithmetic determine both endpoints. The abstract quantity $`B_\Theta`$ has been eliminated. At infinity we allow a factor of $`2^{(n-1)/2}`$ in the radius of the entire Hermitian tensor product ball relative to the complex direct sum norm. To accommodate it we further increase the right-hand side to $`U+\frac{A'}2\log 2`$, where $`A'=(\ell+1)/4=\operatorname{avg}(n-1)`$.

The bound (2) tested here occurs in the proof in IUT IV before several relaxations. The **final statement** of Theorem 1.10 of IUT IV has larger constants. Even $`Q>U`$ would not directly refute that final inequality.

## 2. Rational points used as input

Let

```math
 P=3305847422693,\quad R=1312719545984323365517,\quad
 D=7^3 PR,\quad B=432D,\quad\ell=6000000001 .
```

The three numbers $`P,R,\ell`$ are prime, $`\ell\equiv1\bmod4`$, and $`60\ell+1<P<R`$. We have $`B/16\equiv5\bmod8`$, $`B/27\equiv2\bmod9`$, and $`B\equiv6\bmod25`$. Here $`B`$ is the constant in the equation of the auxiliary curve and is distinct from $`B_\Theta`$.

On $`w^2=t^3+B`$, take $`t_i`$ to be four times the respective entries in the following list of 17 rational numbers. Choose the positive square roots $`w_i=\sqrt{t_i^3+B}`$.

```math
\begin{gathered}
757573329793,\ -2116705797555,\ -769203050657,\ 2783979928513,\\
2922536900145,\ 3388626073785,\ -1851211719105,\ -246871020695/4,\\
184903737432015,\ 635766945574845,\ 69692757769369/9,\ -31027514938215/16,\\
49022929756479/25,\ -31778006424891/25,\ 558760636828569/100,\\
124844700337874265/64,\ 7757407459613095/41209.
\end{gathered}
```

These horizontal coordinates come from the [ICARM table of Mordell curves](https://elliptic-rank.icarm.cloud/curves?family=mordell), record 5355 in the [public JSON data](https://elliptic-rank.icarm.cloud/api), submitted by wgxli on 21 October 2026. The original model is $`y^2+y=x^3+b`$, with $`b=10047375884514418897613567832949774835`$. The change of variables is $`t=4x,w=\pm(8y+4)`$, with $`16(4b+1)=B`$. We thank ICARM and acknowledge the support of NSF Grant DMS 2425401 in maintaining these public data. We use only the point coordinates, all of which raw_data.py checks again. We make no assumptions about the rank or whether these points generate the group.

Using the usual elliptic curve group law, define

```math
 (t,w)=\sum_i v_i(t_i,w_i)=(u/z^2,v/z^3),\qquad
 z>0,\quad\gcd(u,z)=\gcd(v,z)=1.
```

The two integer coefficient vectors are given below.

- A is $`(5357,9325,8028,-5187,-2322,2618,-11248,-1605,-3181,-1381,4529,-2849,-8378,3108,-3980,-5335,3904)`$.
- B is $`(-5285,-8953,-5861,846,-17306,1345,11958,12479,3068,1632,12293,-19200,25819,861,-1520,16039,-5694)`$.

Take

```math
 T=\mathbb Q(\sqrt B),\quad
 \lambda=\frac{1+w/\sqrt B}{2},\qquad
 E_\lambda:\ y^2=x(x-1)(x-\lambda).
```

Writing $`s=\lambda(\lambda-1)=t^3/(4B)`$, we obtain

```math
 J=256\frac{(1+s)^3}{s^2}
  =64\frac{(t^3+4B)^3}{Bt^6}\in\mathbb Q .
 \tag{3}
```

Thus the prime factors of a single integer $`uz`$ control the bad places. The high multiplicities at the two specified large primes magnify $`\log(q)`$, whereas each prime contributes only once to the sum of logarithms of distinct primes.

## 3. Certificates for primality, valuations, and heights

For each candidate prime $`p`$, raw_data.py recursively verifies the complete set of prime factors of $`p-1`$ and then checks that a unit has order $`p-1`$. Here the factorizations are

```math
 P-1=2^2\cdot617\cdot34147\cdot39227,\quad
 R-1=2^2\cdot3\cdot163\cdot4991843\cdot134444234777,\quad
 \ell-1=2^{10}\cdot3\cdot5^9 .
```

To form the linear combinations of points, we perform addition in Jacobian coordinates over the integers modulo $`p^k`$. At each normalization step we divide $`X,Y,Z`$ by $`p^{2a},p^{3a},p^a`$, respectively, discarding $`3a`$ digits of precision. The program checks the curve equation and primitivity at each step. At the end it checks that the orders of all numerators and denominators are strictly below the retained precision. The results from raw_local.py are as follows.

| $`p`$ | $`(v_p(t),v_p(w),v_p(J))`$ for A | $`(v_p(t),v_p(w),v_p(J))`$ for B |
|---|---|---|
| 2 | $`(2,2,17)`$ | $`(2,2,23)`$ |
| 3 | $`(1,2,6)`$ | $`(1,2,6)`$ |
| 5 | $`(0,1,0)`$ | $`(0,0,0)`$ |
| 7 | $`(1,2,0)`$ | $`(1,2,0)`$ |
| $`P`$ | $`(-4,-6,-13)`$ | $`(-8,-12,-25)`$ |
| $`R`$ | $`(-4,-6,-13)`$ | $`(-2,-3,-7)`$ |

At 5, the two choices of square root give the sets $`\{8,18\}`$ and $`\{2,24\}`$ for $`\lambda\bmod25`$ in A and B, respectively.

Put $`h(t)=\log\max(|u|,z^2)`$. Then $`\log|uz|\le3h(t)/2`$. We use the canonical height quadratic form $`\widehat h(S)=\lim_{r\to\infty} h(t(2^rS))/(2\cdot4^r)`$ from [Silverman, VIII.9](https://www.math.ens.psl.eu/~obenoist/refs/Silverman.pdf#page=264). If $`t=X/Z`$ is in lowest terms, the horizontal coordinate after doubling is

```math
 \frac{X(X^3-8BZ^3)}{4Z(X^3+BZ^3)}.
```

The greatest common divisor of the numerator and denominator divides $`36B^2`$. Indeed, the numerator is coprime to $`Z`$ and congruent to $`-9BXZ^3`$ modulo $`X^3+BZ^3`$, and $`\gcd(X,X^3+BZ^3)\mid B`$. At the real place, set $`H=\max(|X|,|Z|)`$. The larger absolute value of the unreduced numerator and denominator lies between $`H^4/(4B)`$ and $`(8B+1)H^4`$. When $`|X|\le|Z|`$, the denominator alone gives the lower bound. Otherwise, if the absolute value of the numerator is less than $`H^4/2`$, then $`1/2<8B(Z/X)^3<3/2`$, and the denominator again gives the lower bound. Thus the absolute difference between the height after one doubling and four times the original height is at most $`\log(144B^3)<300`$. Summing gives

```math
 \left|\widehat h(S)-\frac{h(t(2^rS))}{2\cdot4^r}\right|
 \le\frac{300}{6\cdot4^r}.
```

Take $`r=7`$ for the 17 points and their 136 pairwise sums. Using the identity

```math
 \widehat h\!\left(\sum v_i S_i\right)
 =\sum_i v_i(2v_i-\sum_k v_k)\widehat h(S_i)
 +\sum_{i<j}v_iv_j\widehat h(S_i+S_j),
```

we choose the upper or lower endpoint of each interval according to the sign of its coefficient. The script raw_height.py uses only reduced integer coordinates, rational numbers, and logarithm estimates with remainder bounds. A positive lower bound rules out the point at infinity.

| Vector | Canonical height interval | Strict upper bound from $`\log\lvert uz\rvert\le3\widehat h+150`$ | Relaxed bound $`L_0`$ used |
|---|---|---:|---:|
| A | $`(1452177076,1477786113)`$ | 4433358489 | 4450000000 |
| B | $`(3609296717,3697223972)`$ | 11091672065 | 11200000000 |

An [independent certificate using four doublings](HEIGHT_ALT.md) instead uses $`h_*=\log\max(|u|,B^{1/3}z^2)`$ and proves that the cancellation factor stabilizes after the fourth doubling. The script raw_height_alt.py requires only the standard library and gives the smaller strict upper bounds $`4404589115`$ and $`10990293576`$. Either method suffices.

## 4. A finite check of all relevant primes

We need to verify

```math
 p\nmid uz\qquad(11\le p\le10\ell+1=60000000011,\quad p\text{ prime}).
 \tag{4}
```

None of these primes divides $`6B`$. The auxiliary curve has smooth reduction at each of them, and reduction is a group homomorphism. The point reduces to infinity exactly when $`p\mid z`$, and the reduction has horizontal coordinate zero exactly when $`p\mid u`$. Thus it suffices to compute the point sum over each finite field. Equivalently, we check whether the reduction lies in the kernel of the 3-isogeny.

For $`11\le p\le100000`$, raw_support.py applies the affine chord-and-tangent law directly to all 9588 primes. For the second interval, wide_support.cpp uses a segmented sieve of Eratosthenes to enumerate every prime and checks the Jacobian coordinates $`X,Z`$. Take a common multiple $`Z_0=12180`$ of the weighted projective coordinates $`z_i`$ of the base points and change each base point to the integral coordinates $`(Z_0^2t_i,Z_0^3w_i)`$. At every prime in the second interval this change is an isomorphism of curves. It preserves the point at infinity and the condition that the horizontal coordinate vanishes.

The second interval uses radix $`2^{64}`$ and stores $`a`$ as $`a2^{64}\bmod p`$. After multiplying two such numbers to obtain $`x`$, find $`0\le c<2^{64}`$ such that $`x+cp`$ is divisible by $`2^{64}`$. Take the quotient and, if needed, subtract $`p`$ once. The input satisfies $`x<p2^{64}`$, so the intermediate sum is less than $`2p2^{64}<2^{103}`$ and unsigned 128-bit arithmetic suffices. Large coordinates are split into high and low 64-bit words, reduced separately, and then added. Before using the signed binary expansions, the program reconstructs the input coefficients from them as a check. The segment endpoints cover all odd integers in the interval, and the program also verifies the actual prime count.

An independent integer calculation maintains a count $`c(x)`$ for every $`\lfloor N/i\rfloor`$ and every positive integer up to $`\sqrt N`$, initialized to $`x-1`$. Process the primes $`p\le\sqrt N`$ in increasing order. For each prime, update the values for $`x\ge p^2`$ in decreasing order by

```math
 c(x)\leftarrow c(x)-c(\lfloor x/p\rfloor)+c(p-1).
```

This removes exactly those composite numbers whose least prime factor is $`p`$. The expected count is 2,524,028,563 primes in the second interval and 2,524,038,151 in both intervals together. This count checks coverage only. It cannot replace the point arithmetic at each prime.

A separate implementation, independent_support.cpp, reduces the original fractions for each point at every $`p>100000`$. It uses homogeneous plane coordinates $`(X:Y:Z)`$, ordinary binary expansions of the coefficients, and a different segmented prime sieve. All steps use ordinary residue classes, with a final check that

```math
Y^2Z=X^3+B Z^3\pmod p.
```

Specifically, take $`2^j<p<2^{j+1}`$ and $`r=\lceil 2^{64+j}/p\rceil`$. For $`0\le w<p^2`$, set $`q=\lfloor \lfloor w/2^j\rfloor r/2^{64}\rfloor`$. The inner floor decreases the unrounded quotient by less than $`2^j/p<1`$, and rounding the reciprocal upward increases it by less than $`2p/2^{64}`$. Hence $`-p<w-pq<2p`$. After detecting negative values by unsigned 64-bit wraparound, at most one addition or subtraction of $`p`$ suffices. Both algorithms use integer arithmetic for all decisions. Floating-point numbers enter only in the timing measurements.

## 5. Hypotheses of IUT I and IV

### Fields, torsion, and reduction

Set
```math
 E_0:\ Y^2=(BX^2-1)(BX-w),\qquad
 F=T(i,E_\lambda[15]),\quad E_F=E_\lambda\times_T F,\quad
 K=F(E_\lambda[\ell]).
```
The curve $`E_0`$ is a model over the rationals in the geometric isomorphism class of $`E_\lambda`$. Its 2-torsion field is $`T`$. Putting $`x=(1+\sqrt B X)/2`$ gives $`x(x-1)(x-\lambda)=(BX^2-1)(BX-w)/(8\sqrt B)`$. The two curves are isomorphic over $`T(\sqrt{8\sqrt B})`$. From (3) and the two specified poles we have $`J\in\mathbb Q-\{0,1728\}`$, and the field of moduli of the curve punctured at the origin is $`\mathbb Q`$. The nontrivial automorphism of $`T`$ sends $`\lambda`$ to $`1-\lambda`$, and the change of variables $`(x,y)\mapsto(1-x,iy)`$ gives an isomorphism between the two equations. Thus the fields $`F,K`$ are both normal over $`\mathbb Q`$. The degree of $`F`$ divides $`4\cdot48\cdot480`$ and is prime to $`\ell`$.

All of $`E_F[30]`$ is rational. Rationality of the full 3- and 5-torsion gives semistability everywhere, by [IUT IV, Proposition 1.8](https://www.kurims.kyoto-u.ac.jp/~motizuki/Inter-universal%20Teichmuller%20Theory%20IV.pdf#page=20). Every place where $`J`$ is integral has good reduction. We take all poles as bad places. Each has multiplicative reduction, and the full 3-torsion is already rational. In the nonsplit case Frobenius would act by $`-1`$ on the Tate quotient, so the reduction here is split at every pole. The presence in $`K`$ of the full $`2\ell`$-torsion ensures that in the corresponding completion of $`K`$ the Tate parameter has a $`2\ell`$-th root. Hence $`\lambda_{p,j}\in e^{-1}\mathbb Z`$.

For $`p\notin\{2,3,5,7,P,R\}`$, equation (3) gives
```math
 q_p=6v_p(|uz|).
```
If $`p\mid u`$, the numerator $`t^3+4B`$ is a unit. If $`p\mid z`$, that numerator has valuation $`3v_p(t)`$. In all remaining cases $`J`$ is integral. By (4), all poles lie at primes strictly greater than $`10\ell+1`$. At poles other than $`P,R`$ we have $`k_p=v_p(|uz|)\le L_0/\log(10\ell+1)<\ell`$, so $`\ell\nmid6k_p`$. The pole orders at $`P,R`$ are $`6v_P(z)+1,6v_R(z)+1`$, respectively, and are also prime to $`\ell`$. Passing to $`F`$ only multiplies the orders by ramification indices prime to $`\ell`$. This verifies the condition on the orders of the parameters in [IUT I, Definition 3.1(c)](https://www.kurims.kyoto-u.ac.jp/~motizuki/Inter-universal%20Teichmuller%20Theory%20I.pdf#page=62).

We follow the right-hand side of the defining equality in [IUT IV, Theorem 1.10, p. 22](https://www.kurims.kyoto-u.ac.jp/~motizuki/Inter-universal%20Teichmuller%20Theory%20IV.pdf#page=22) and the text immediately following it. We take $`F_{\rm tpd}=T`$ and $`F=T(i,E_\lambda[3\cdot5])`$, with $`E_\lambda`$ a single Legendre model. This also agrees with [condition (7) on pp. 28–29 of Yamashita’s June 2024 draft](https://www.kurims.kyoto-u.ac.jp/~gokun/DOCUMENTS/abc2024Jun25.pdf#page=28). If one adds the requirement that the actual 30-torsion field of some rational model, with $`i`$ adjoined, must also equal $`F`$, this example does not satisfy that additional requirement.

At $`P`$ the ramification index of $`T`$ is 2. The valuation of $`\lambda`$ is $`-q_P/2`$, so its integer-normalized valuation over $`T`$ is a negative odd integer. The local change of variables $`x\mapsto x/\lambda`$ exhibits the curve as a model with multiplicative reduction and parameter $`1/\lambda`$, followed by a ramified quadratic twist by $`\lambda`$. Thus the inertia group for $`F/T`$ has order $`2r`$, where $`r=15/\gcd(15,q_P)`$ is odd, and the absolute ramification index is $`4r`$. Every rational model is locally a twist of a curve with multiplicative reduction by a character of order at most two. The inertia image on its actual 30-torsion has order at most $`2r`$. Indeed, the inertia image on the 2-torsion has order at most 2, and that on the 15-torsion has order dividing $`2r`$. For tame inertia one takes the least common multiple of these two orders. We use the Legendre definition explicitly given in the text.

### The mod $`\ell`$ image

For A we have $`(t,w)\equiv(11,0)\bmod19`$. Over $`\mathbb F_{19}`$ the curve $`E_0`$ has 20 points, with trace 0. For B we have $`(t,w)\equiv(17,8)\bmod23`$, with 28 points and trace $`-4`$. Both Frobenius polynomials have discriminant $`-76`$, a nonsquare in $`\mathbb F_\ell`$. The script `raw_local.py` checks the point counts over the small fields and Euler’s criterion. Thus the mod $`\ell`$ representation over the rationals is irreducible. At $`P`$ the curve $`E_0`$ has potentially multiplicative reduction, and the valuation of the Tate parameter is prime to $`\ell`$. After an extension of degree at most two, the inertia image therefore contains a unipotent element of order $`\ell`$. Irreducibility gives a conjugate with a different fixed line. In a basis adapted to these two lines, the powers of the two unipotents give all upper and lower triangular elementary matrices. The image therefore contains $`\mathrm{SL}_2(\mathbb F_\ell)`$.

The extension $`M=F(\sqrt{8\sqrt B})`$ is normal over $`\mathbb Q`$ because $`\sqrt B`$ can only change sign and $`i\in F`$. The degree $`[M:\mathbb Q]`$ is still prime to $`\ell`$. The image upon restriction to $`M`$ is therefore a normal subgroup of index prime to $`\ell`$ and still contains every element of order $`\ell`$. The two curves are isomorphic over $`M`$, giving the required image for $`E_F`$ over $`F`$.

### The geometric core, local quotients, and cusps

Take $`X_F=E_F-\{0\}`$ and $`C_F=[X_F/\{\pm1\}]`$. By [Explicit Estimates, Proposition 2.1, p. 21](https://www.kurims.kyoto-u.ac.jp/~motizuki/Explicit%20estimates%20in%20IUTeich.pdf#page=21), a core can fail to exist only at the four values of $`J`$ given by $`488095744/125,\ 1556068/81,\ 1728,\ 0`$. None has a pole at $`P`$, so our curve has a core. By [Canonical Liftings, Proposition 2.7](https://www.kurims.kyoto-u.ac.jp/~motizuki/Canonical%20Liftings.pdf#page=14), when the core exists, the geometric quotient of the punctured curve by the sign involution is itself the core. By [Proposition 2.3(i) of the same paper](https://www.kurims.kyoto-u.ac.jp/~motizuki/Canonical%20Liftings.pdf#page=10), the conclusion holds over $`K`$. See also [the discussion after condition (II) on p. 25 of EtTh](https://www.kurims.kyoto-u.ac.jp/~motizuki/The%20Etale%20Theta%20Function%20and%20its%20Frobenioid-theoretic%20Manifestations.pdf#page=25). Each finite étale cover used here has the same localization category as the sign quotient.

There is also a direct check that when the core exists it is the sign quotient. Geometrically, the coarse curve of $`C_F`$ is the projective line, with three orbifold points of order two and one cusp. The negative of its orbifold Euler characteristic is $`1/2`$. For any further nontrivial finite étale quotient of orbifolds, the target would again have the projective line as its coarse curve and exactly one cusp. The negative of its Euler characteristic would be at most $`1/4`$. Summing the ramification contributions leaves only the signatures $`(2,4,\infty)`$ and $`(2,3,\infty)`$, of degrees 2 and 3, respectively. In degree two the cover has a nontrivial deck transformation. In degree three the map must be totally ramified at the cusp and the point of order three. In suitable coordinates the map of coarse curves is the cube map. The three order-two points form a single ordinary fiber, so again there is a nontrivial automorphism. Any such automorphism lifts to the elliptic double cover branched at four points, fixes the origin, and acts nontrivially on the sign quotient. This contradicts $`J\ne0,1728`$.

Over $`K`$ choose a nonzero linear functional $`f:E_\lambda[\ell]\to\mathbb F_\ell`$. Take the intermediate quotient of the multiplication-by-$`\ell`$ cover by $`\ker f`$. All points of the fiber over the origin are rational over $`K`$, so the cuspidal decomposition group has trivial image in this cyclic quotient. Choose the zero above the origin as the center of inversion, then take the sign quotient and mark the cusp by the class of $`\pm1`$. By [EtTh, Definition 2.1 and Proposition 2.2, pp. 33–34](https://www.kurims.kyoto-u.ac.jp/~motizuki/The%20Etale%20Theta%20Function%20and%20its%20Frobenioid-theoretic%20Manifestations.pdf#page=33), this yields the required type $`(1,\ell\text{-tors})^\pm`$.

At each bad place first choose a lift to $`F`$. By varying its lift to $`K`$, the action of $`\operatorname{Gal}(K/F)`$ lets us identify the local Tate quotient map with the functional chosen above, since $`\mathrm{SL}_2`$ acts transitively on nonzero functionals. The local quotient map has kernel $`\mu_\ell`$. The corresponding cover is $`\mathbb G_m/q^{\ell\mathbb Z}\to\mathbb G_m/q^\mathbb Z`$, with the cusp corresponding to $`\pm1`$ as required. Every bad place has odd residue characteristic. By $`i\in F`$ and the Weil pairing we have $`\mu_{12}\subset F`$.

Use the sign structure determined by the standard form in [EtTh, Theorem 1.10(iii) and Remark 1.10.1(ii), p. 28](https://www.kurims.kyoto-u.ac.jp/~motizuki/The%20Etale%20Theta%20Function%20and%20its%20Frobenioid-theoretic%20Manifestations.pdf#page=28). Upon projection to $`K_v^\times/(K_v^\times)^\ell`$ the two signs give the same class because $`\ell`$ is odd. At each such place use the local splitting compatible with the sign structure specified in [EtTh, Definition 2.5(i), p. 36](https://www.kurims.kyoto-u.ac.jp/~motizuki/The%20Etale%20Theta%20Function%20and%20its%20Frobenioid-theoretic%20Manifestations.pdf#page=36). At all other places choose arbitrary lifts. These choices are independent and provide the cover, section, and cusp of [IUT I, Definition 3.1(d)–(f)](https://www.kurims.kyoto-u.ac.jp/~motizuki/Inter-universal%20Teichmuller%20Theory%20I.pdf#page=62). For these initial data we then use distinctly labeled copies of the Hodge theaters and full links as in [IUT III, Definition 3.8](https://www.kurims.kyoto-u.ac.jp/~motizuki/Inter-universal%20Teichmuller%20Theory%20III.pdf#page=112). The numerical endpoints are independent of any additional choice of a single isomorphism.

Here we rely on the existence constructions in the original series. Organize the models of Examples 3.2–3.5 according to [IUT I, Definition 3.6](https://www.kurims.kyoto-u.ac.jp/~motizuki/Inter-universal%20Teichmuller%20Theory%20I.pdf#page=87). Construct the two types of bridges using Examples 4.3–4.4 and 6.2–6.3, with Definitions 5.5 and 6.11, respectively. Make choices from the nonempty sets supplied by [IUT I, Corollary 5.6(iii)](https://www.kurims.kyoto-u.ac.jp/~motizuki/Inter-universal%20Teichmuller%20Theory%20I.pdf#page=154) and [IUT I, Corollary 6.12(ii) and Remark 6.12.2(ii)](https://www.kurims.kyoto-u.ac.jp/~motizuki/Inter-universal%20Teichmuller%20Theory%20I.pdf#page=173), and glue. Take distinctly labeled copies indexed by $`\mathbb Z^2`$, following [IUT III, Remark 3.11.1(vii)–(viii)](https://www.kurims.kyoto-u.ac.jp/~motizuki/Inter-universal%20Teichmuller%20Theory%20III.pdf#page=164). [IUT III, Proposition 1.3](https://www.kurims.kyoto-u.ac.jp/~motizuki/Inter-universal%20Teichmuller%20Theory%20III.pdf#page=42) gives the vertical edges. The horizontal edges come from [IUT II, Corollary 4.10(iii)](https://www.kurims.kyoto-u.ac.jp/~motizuki/Inter-universal%20Teichmuller%20Theory%20II.pdf#page=160), IUT II, Definition 4.9(vi), and IUT III, Proposition 3.7(iii) and Definition 3.8(ii)–(iii). By [IUT III, Remark 1.4.1(i)](https://www.kurims.kyoto-u.ac.jp/~motizuki/Inter-universal%20Teichmuller%20Theory%20III.pdf#page=46), one need not impose commutativity of the squares. If the preliminary constructions themselves are in question, our conclusions are conditional on their validity. We have not independently proved every proposition in the underlying theory.


## 6. Local constants for the original fractional ideal

Throughout we retain the original $`b_p`$ of (1). Write $`C_p=d+a_p+b_p`$. If $`p`$ is a place of good reduction and is ramified, then
```math
W_{p,j}\le(n C_p+1)\log p.
```
Let $`N`$ denote the maximal unramified extension of the relevant $`\mathbb Q_p`$. All the finite data in the argument are defined over some finite unramified extension. This base change preserves the ramification index and the normalized exponent of the different. We may therefore compute over $`N`$.

### All poles and the remaining nonexceptional primes

Suppose $`p\mid uz`$ and $`p\nmid 2\cdot3\cdot5\cdot7PR`$. Then $`T`$ is unramified. Either one of $`\lambda`$ and $`1-\lambda`$ has a zero or both have poles of the same order. In the first case the model has multiplicative reduction. In the second it is a twist of such a model by a character of order at most two, by [IUT IV, Proposition 1.8(vi)](https://www.kurims.kyoto-u.ac.jp/~motizuki/Inter-universal%20Teichmuller%20Theory%20IV.pdf#page=20). Over $`N`$, units admit roots of every order prime to $`p`$. Hence adjoining a $`15\ell`$-th root of the Tate parameter gives ramification index $`15\ell/\gcd(15\ell,q_p)`$. Since $`3\mid q_p`$, even allowing for a possible quadratic twist we have $`e\le10\ell`$. At $`P,R`$ we must also account for ramification in $`T`$, giving the conservative bound $`e\le 2\cdot2\cdot15\ell=60\ell`$. By (4) and $`P>60\ell+1`$,
```math
 e\le p-2\quad\text{at every pole}.
 \tag{5}
```
Thus $`d=1-1/e,\ a_p=1/e,\ b_p=-1/e`$. At every other prime of good reduction outside $`2,3,5,7,\ell`$ the field $`T`$ is unramified, $`\lambda`$ and $`1-\lambda`$ are both units, and the curve already has good reduction in that odd residue characteristic. The $`15\ell`$-torsion is unramified, so we use zero as the upper bound at all these good places.

### At $`2`$

Since $`B/16\equiv5\bmod8`$, the field $`T`$ is unramified. The quantity $`s=t^3/(4B)`$ is a unit, so both $`\lambda,1-\lambda`$ are units. By (3), $`v_2(1+s)\ge2`$. Translating the Legendre equation to remove the quadratic term gives $`y^2=x^3+A x+C`$, where
```math
 A=-(1+s)/3,\qquad C=(2-s)(2\lambda-1)/27.
```
Thus $`v_2(A)\ge2`$, and $`C`$ is a unit congruent to 1 modulo 2. Choose $`\rho^3=2,\ c_0^2=C`$ and substitute $`x=\rho^2X,\ y=2Y+c_0`$ to obtain
```math
Y^2+c_0Y=X^3+(A/\rho^4)X.
```
The coefficients are integral and the special fiber is smooth. Since $`15\ell`$ is odd, $`KN\subset N(i,c_0,\rho)`$ and $`e\le12`$.

The normalized exponent of the different of $`N(i)/N`$ is 1. Put $`\varpi=i-1`$. Then $`(c_0-1)/\varpi`$ satisfies
```math
Z^2+(2/\varpi) Z+(1-C)/\varpi^2=0.
```
The coefficients are integral and the derivative at the root has normalized valuation $`1/2`$. Hence any further quadratic extension obtained this way has relative different of normalized exponent at most $`1/2`$. When the biquadratic part has degree 4, adjoining the tame cubic contributes $`1/6`$. When the degree is only 2, the tame cubic contributes $`1/3`$. By transitivity of the different, both cases give $`d\le5/3`$. Thus
```math
C_2\le5/3+2+4-1/12=91/12.
```

### At $`3`$

From $`v_3(w)=2,\ v_3(B)=3`$ we get $`v_3(w/\sqrt B)=1/2`$. Both $`\lambda,1-\lambda`$ are units, and $`v_3(1+\lambda)=1/2`$. The field $`TN`$ is a tame quadratic extension containing $`\mu_3`$, and the Legendre curve already has good reduction over it. The only ramification in $`KN/TN`$ comes from the 3-torsion.

Consider the 3-division polynomial
```math
 \psi(X)=3X^4-4(1+\lambda)X^3+6\lambda X^2-\lambda^2
```
Its Newton polygon gives the valuations of the abscissas of the four lines of 3-torsion. Three have valuation $`-1/6`$ and one has valuation $`-1/2`$. The ordinates for the first three have valuation $`-1/4`$, so $`12\mid e`$. Over $`TN`$ the Galois group preserves the unique line whose abscissa has valuation $`-1/2`$, and the determinant character is trivial by the Weil pairing. The stabilizer of a line in $`\mathrm{SL}_2(\mathbb F_3)`$ has order 6, so $`e\le2\cdot6=12`$.

To compute $`d`$, let $`x_1,\ldots,x_4`$ be the four roots and set $`z_0=x_1x_2+x_3x_4`$. Expanding in the elementary symmetric functions of the roots of $`\psi/3`$ gives
```math
 (3z_0-2\lambda)^3=-16\lambda^2(1-\lambda)^2=-t^6/B^2.
```
Consequently $`KN`$ contains $`\sqrt[3]{B/27}`$. For instance, take $`-B(3z_0-2\lambda)/(3t^2)`$. Since $`B/27\equiv2\bmod9`$, replacing the variable in $`X^3-B/27`$ by $`X-1`$ gives an Eisenstein polynomial whose derivative at the root has valuation 1. The normalized exponent of the different of this cubic intermediate field is therefore 1. The remaining extension is tame of degree four and contributes $`1/3-1/12`$. Thus
```math
 e=12,\qquad d=5/4,\qquad C_3=5/4+1+2-1/12=25/6 .
```


### At $`5,7,\ell`$

At 5 and $`\ell`$, the field $`T`$ is unramified, both $`\lambda,1-\lambda`$ are units, and the curve already has good reduction. We need only consider ramification from the $`p`$-torsion at the corresponding prime $`p`$. We have
```math
 p-1\mid e,\qquad e\le p^2-1,\qquad d<1+1/(p-1).
 \tag{6}
```
The first assertion follows from the Weil pairing. The second follows directly from the structure of $`\mathrm{GL}_2(\mathbb F_p)`$. When wild inertia has trivial image, the tame inertia image is cyclic, and its generator is diagonalizable over the quadratic extension of the prime field. When wild inertia has nontrivial image, that image has order $`p`$ and its unique fixed line is preserved by all of inertia. After factoring out the unipotent part, the diagonal image is cyclic of order at most $`p-1`$. For the third assertion apply [Fontaine 1985, corollary on p. 516](https://www.imo.universite-paris-saclay.fr/~fontaine/varabZ.pdf#page=2) with $`n=1`$. Over a finite unramified base containing $`T_v`$, the kernel of multiplication by $`p`$ on the model with good reduction is a finite flat group scheme, as required by the corollary. For $`n=1`$ see also [Theorem 1 of Section 2.1, p. 525 of the same paper](https://www.imo.universite-paris-saclay.fr/~fontaine/varabZ.pdf#page=11). The remaining layers are unramified and leave the normalized exponent of the different unchanged.

At $`\ell`$ the original bound gives $`b_\ell\le2`$, and we have $`a_\ell\le1/(\ell-2)+1/(\ell-1)`$. We may therefore take
```math
C_\ell\le3+3/(\ell-2).
```
At 5 the possibilities are $`e\in\{4,8,12,16,20,24\}`$. In each case one checks $`\lceil e/3\rceil/e-1/e\le1/3`$. Since $`b_5\le2-1/e`$, we may take $`C_5\le5/4+2+1/3=43/12`$. This coarse bound suffices for the main test without distinguishing ordinary from supersingular reduction.

At 7 we have $`v_7(B)=3,\ v_7(t)=1,\ v_7(w)\ge2`$, and both $`\lambda,1-\lambda`$ are units. The field $`T`$ is a tame quadratic extension over which the curve has good reduction, so $`e=2,d=1/2`$. We obtain $`a_7=1/2,b_7=-1/2`$ and $`C_7=1/2`$. In fact $`W_{7,j}=n\log(7)/2`$ at this place.

### The additional check for B gives $`C_5=2`$

We use this check only when further relaxing the rounding estimate at the bad places. By Section 3, $`\lambda\bmod25`$ is either $`2`$ or $`-1`$. Translating $`x`$ by 1 in the first case and leaving it unchanged in the second gives $`y^2=x^3-x`$ modulo 25 in both cases. Over an unramified extension at 5 choose $`i^2=-1`$ with $`i\equiv-2\bmod5`$ and set
```math
 x^2=-i/(2-i),\qquad y^2=x^3-x.
```
Both right-hand sides are units, and $`x^2\bmod5=3`$. We may therefore choose the roots in a finite unramified extension. The relation $`5x^4-2x^2+1=0`$ and the duplication formula give $`x(2S)=-x(S)`$. Thus $`2S=\pm[i]S`$, where $`[i](x,y)=(-x,iy)`$, and hence $`4S=-S`$. This point has order 5 and remains nonzero after reduction.

By smoothness we can lift the point modulo 25 to the curve $`E_\lambda`$, obtaining a point $`S'`$. Since the curves are isomorphic modulo 25, $`[5]S'`$ belongs to the kernel of reduction modulo 25. Over the unramified field the formal logarithm gives $`[5]E_1=E_2`$, where $`E_r`$ is the kernel of reduction modulo $`5^r`$. By a correction in $`E_1`$ we can adjust $`S'`$ to a point of order 5 defined over an unramified extension with nonzero reduction. This also proves that the reduction is ordinary. Inertia fixes this point and preserves the line of order 5 in the formal group. In a suitable basis it therefore acts through $`1`$ and the mod 5 cyclotomic character. Thus $`e=4,d=3/4`$ and $`a_5=1/2,b_5=3/4`$, giving $`C_5=2`$.

## 7. The global inequality

Write $`a=v_P(z),b=v_R(z)`$ and $`H_0=\sum_{p\ {\rm pole}}v_p(|uz|)\log p`$, with $`H_0\le L_0`$. At $`P`$ and $`R`$ the quantity $`u`$ is a unit. Using the pole orders in Section 5 and the explicit conversion of the notation of Corollary 3.12 on [p. 23 of IUT IV](https://www.kurims.kyoto-u.ac.jp/~motizuki/Inter-universal%20Teichmuller%20Theory%20IV.pdf#page=23), we obtain
```math
 Q_*=\sum_{p\ {\rm pole}} q_p\log p=6H_0+\log(PR),\qquad
 Q=-Q_*/(2\ell).
```
Set $`A'=(\ell+1)/4`$. In what follows a bar denotes the ordinary average over $`1\le j\le m`$. We have
```math
 \overline{j+1}=A'+1,\qquad
 \overline{j^2}=\ell(\ell+1)/12,\qquad
 \overline{\lambda_{p,j}}=A'q_p/6.
```
Summing the contributions of the $`-\lambda_{p,j}`$ terms, subtracting $`Q`$, and dividing by $`A'`$ gives $`-\beta Q_*/6`$, where
```math
 \beta=1-\frac{12}{\ell(\ell+1)},\qquad W=1+1/A'.
```

By (1) and (5), at every bad place we have
```math
 W_{p,j}/\log p=n(1-1/e)-\lfloor\lambda_{p,j}\rfloor
 \le n-\lambda_{p,j}+\{\lambda_{p,j}\}.
```
If $`p\nmid PR`$, then $`\lambda_{p,j}=3k_pj^2/\ell`$. Since $`\ell\equiv1\bmod4`$, choose $`r^2\equiv-1\bmod\ell`$. Multiplication by $`r`$ permutes $`\mathbb F_\ell^\times/\{\pm1\}`$. As $`3k_p`$ is prime to $`\ell`$, the fractional parts of each term and its image under this permutation sum to exactly 1. The mean of these fractional parts is therefore $`1/2`$. At $`P,R`$ we simply use the bound 1.

Put $`T_0=W+f/A'`$ and $`V_0=W+1/A'`$. Normally we take $`f=1/2`$. If we use the coarse bound $`(-\lambda_{p,j}+nd+1)\log p`$ on p. 28 uniformly even at the bad places, we take $`f=1`$. At every remaining pole $`v_p(|uz|)\ge1`$, so the sum of $`\log p`$ over the remaining distinct poles is at most $`H_0-a\log P-b\log R`$. Since $`T_0>\beta`$, we may also relax the term $`(T_0-\beta)H_0`$ in the sum to $`(T_0-\beta)L_0`$. This gives
```math
 \frac{\sum_{\rm bad}\overline W_p-Q}{A'}
 \le(T_0-\beta)L_0
 +(V_0-\beta/6-aT_0)\log P
 +(V_0-\beta/6-bT_0)\log R .
 \tag{7}
```
This accounts for the entire contribution of $`-Q`$. For the other places the upper bound is
```math
 \frac{\sum_{\rm good}\overline W_p}{A'}
 \le W\left(\log\pi+\sum_{p\in\{2,3,5,7,\ell\}}C_p\log p\right)
 +\frac{\log(210\ell)}{A'}.
 \tag{8}
```
After including the extra allowance of $`\tfrac12\log2`$, `raw_margin.py` gives the following upper bounds. Each entry is rounded upward, with the final column rounded upward independently.

| Input | $`f`$ | $`C_5`$ | Upper bound in (7) | Upper bound in (8) plus allowance | Upper bound on $`(U-Q)/A'+(\log 2)/2`$ |
|---|---:|---:|---:|---:|---:|
| A | $`1/2`$ | $`43/12`$ | −85.911952 | 85.610405 | −0.301547 |
| B | $`1/2`$ | $`43/12`$ | −88.188992 | 85.610405 | −2.578587 |
| B | $`1`$ | $`2`$ | −84.455658 | 83.062128 | −1.393531 |
| B | $`1/2`$ | $`2`$ | −88.188992 | 83.062128 | −5.126864 |

We evaluate logarithms using rational interval arithmetic. First rescale the argument by a power of 2 so that $`1\le x\le2`$ and set $`y=(x-1)/(x+1)`$. We use $`2\sum_{j=0}^{13} y^{2j+1}/(2j+1)`$, with a positive remainder bounded above by $`2y^{29}/(29(1-y^2))`$. For $`\pi`$ we use the upper bound $`355/113`$. Every negative coefficient multiplies the lower endpoint of the logarithm interval. The final proof uses none of the floating-point approximations employed in the height search.

## 8. Logical consequences

Both inputs passed the check in (4). For every row in the table above,
```math
 U+\tfrac12 A'\log2<Q .
```
Thus $`Q\le B_\Theta`$ and (2) cannot both hold. This **tests the chain of reasoning linking the two papers**. Even if one disputes a particular interpretation of “possible images,” the question remains how the same real number $`B_\Theta`$ could satisfy both endpoint bounds.

If one retains the lower bound from III, one must abandon at least one of the componentwise upper bounds in IV or the rule for combining them. If one instead retains this step of IV, the lower bound required by III fails for the same data. The conflict between the endpoints alone cannot isolate the error in either statement. If one reads p. 28 of IV more weakly, accepting only a looser final constant without accepting the use of the volume of the original fractional ideal to bound the holomorphic hull, an alternative derivation is still needed. Throughout, the argument uses volume on the integrally closed structure. It never uses the volume of the tensor lattice before taking the hull as an upper bound for the volume of the hull.


## 9. How to reproduce the checks

The [separate check of the field conditions](FIELDS.md) covers the actual torsion field of the rational model and the compositum of the two models’ fields. [Zhou’s explicit formulation](ZHOU.md) is tested with another, much smaller counterexample. The [discussion of scope](SCOPE.md) analyzes three different statements, gives an independent proof for the explicit set formulation, and treats the case $`f=1`$ for B separately. The note on [power maps and linear functionals](LINEAR.md) explains which difference to measure when relating these calculations to OpenAI’s local test.

Run the commands in the project directory using Python 3.10 or later with assertions enabled and a C++17 compiler supporting 128-bit integers. The short checks require no data downloads. There is no need to construct the integer $`uz`$ with its billions of digits. The scripts use only the 17 rational points and the vectors specified in this paper. The four-doubling method needs only the Python standard library. For the seven-doubling method, `gmpy2` is an optional accelerator.

~~~sh
mkdir -p .work
TMPDIR="$PWD/.work" c++ -O3 -Wall -Wextra -std=c++17 wide_support.cpp -o .work/wide_support
TMPDIR="$PWD/.work" c++ -O3 -Wall -Wextra -std=c++17 independent_support.cpp -o .work/independent_support
python3 -B raw_data.py
python3 -B raw_local.py
python3 -B raw_affine.py
python3 -B raw_height_alt.py
python3 -B raw_margin.py
python3 -B raw_controls.py
~~~

The script `raw_controls.py` includes four controls deliberately chosen to violate the criterion. Both C++ programs should detect the point at infinity at 11162713 and 33498635089, and a zero abscissa at 63774167 and 40775658349. Each type of control includes an input exceeding $`2^{32}`$. The script also independently repeats the calculation for primes up to 100000, using trial division for primality, scalar multiplication on individual points, and addition in reverse order. The small-prime checks should report 9588 for each input. To check the seven-doubling method as well, run `python3 -B raw_height.py`.

The full interval takes longer to check. To verify B alone, run

~~~sh
python3 -B raw_support.py B
python3 -B independent_support.py B
~~~

The first command includes an affine check over the small range. For the second implementation, `raw_controls.py` covers that range. To verify A, replace B with A in both commands. For the second interval, the two successful runs should end with the respective lines below, omitting the input label at the start of each line.

~~~text
PASS 100001 60000000011 2524028563
OK 100001 60000000011 2524028563
~~~

The programs should exit with status zero. A run passes only if it covers the entire interval, reports the correct count, and produces neither `HIT` nor `FOUND`. The full-range tests use the same binaries as the four controls. The two programs implement finite-field multiplication, point addition, point coordinates, scalar expansion, and interval sieving independently, but share the same input table. Independence here refers only to the computational methods. It implies neither external peer verification nor a machine-checked formal proof.


### Complete run records

Completion was confirmed on 26 December 2026, Paris time. The durations are the wall-clock times reported by the programs themselves. Runs performed in parallel overlap.

| Input | Method | Completion confirmed | Primes in $`[100001,60000000011]`$ | Seconds | Final status and exit code |
|---|---|---|---:|---:|---|
| A | wide_support | 06:48:38 | 2524028563 | 6671.14 | PASS, 0 |
| B | wide_support | 06:53:48 | 2524028563 | 6806.88 | PASS, 0 |
| A | independent_support | 07:42:22 | 2524028563 | 8429.58 | OK, 0 |
| B | independent_support | 07:43:19 | 2524028563 | 9171.12 | OK, 0 |

Including the 9588 primes in $`[11,100000]`$, each implementation checked 2524038151 primes per input. These checks address the support condition in Section 4. We did not determine the larger prime factors individually or extrapolate from a finite sample to arbitrary curves.


## Appendix. An elementary bound for the exponent of the different at good reduction

The following argument can replace our use of Fontaine’s inequality in (6) of Section 6. It applies only to the $`p`$-torsion of an elliptic curve with good reduction over an unramified base. Let $`H`$ be the corresponding splitting field and $`N`$ its maximal unramified subfield. Adjoining torsion of order prime to $`p`$ leaves the ramification data unchanged. If $`H/N`$ is tame, then $`d<1`$. In the wild case the wild inertia image in $`\mathrm{GL}_2(\mathbb F_p)`$ has order $`p`$. Choose a $`p`$-torsion point $`P`$ that it does not fix, and set $`L=N(P)`$. The orbit under wild inertia has size $`p`$, and wild inertia is normal. Thus $`p\mid[L:N]`$ and $`H/L`$ is tame.

The fields $`H,N`$ have the same residue field, so we can choose $`S\in E(N)`$ lifting the reduction of $`P`$. Let $`t`$ be a formal group parameter and put $`z=t(P-S)`$. Then $`L=N(z)`$ and
```math
 f(z)=0,\qquad f(T)=[p](T)-t(-pS)\in O_N[[T]] .
```
The point $`-pS`$ reduces to zero. The coefficient of the invariant differential of the formal group is a unit, and the multiplication-by-$`p`$ map pulls this differential back to $`p`$ times itself. Hence $`v_p(f'(z))=1`$. Since all conjugates of $`z`$ have positive valuation, all coefficients other than the leading coefficient of its minimal polynomial $`g`$ lie in the maximal ideal. Perform Weierstrass division by $`g`$ in the formal power series ring over the ring of integers. The remainder vanishes at $`z`$ and has degree less than that of $`g`$, so it is zero. It follows that $`v_p(g'(z))\le1`$. The normalized exponent of the different is at most this value, as one can check from the fact that the discriminant exponent can only decrease on passing from $`O_N[z]`$ to the full ring of integers. The tower formula for the different gives
```math
 d(H/N)\le 1+\frac{1}{[L:N]}-\frac{1}{[H:N]}
 \le 1+\frac1p-\frac1e <1+\frac1{p-1}.
```
The argument requires neither determining whether the curve is ordinary nor computing the actual coordinates of the $`p`$-torsion points.

### Effect of using looser final constants

For B with $`f=1`$, suppose that at 2, 3, 5 and $`\ell`$ we use only the second, looser constant $`\{d\log p+3+\log e\}`$ on p. 28 of IV, dropping the bound involving the rightmost fractional ideal at the beginning of that page. Substituting the upper bounds from Section 6 then gives approximately $`+7.65`$. This positive upper bound neither proves the lower bound nor yields the contradiction in this paper on its own. This comparison identifies which earlier step is essential to the argument.
