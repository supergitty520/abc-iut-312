# Applying OpenAI’s finite obstruction theorem to the original degrees

**English** · [简体中文](OBSTRUCTION.zh-CN.md) · [English index](README.md) · [Research report](REPORT.md) · [Reproduction guide](REPRODUCING.md)

We separate an impossibility result obtained by applying OpenAI’s theorem, a finite interpolation result in the opposite direction, and the reasoning still needed to connect either result to Corollary 3.12. We use [Theorem 2.1 in OpenAI’s *The abc conjecture*](https://github.com/openai/math/blob/main/preprints/The-abc-conjecture-December-11-2026/build/main.tex#L724-L850). See also [the verification information collected at MIT](https://math.mit.edu/~drew/abc/). Our use of the theorem is independent of its eventual application to abc.

## 1. Arbitrarily long lists from a single curve

Fix input B from [the main arithmetic test](RAW.md). Let $`D_J>1`$ be the positive denominator of the rational number $`J`$ in lowest terms. Take all its poles as bad places and write
```math
 m_i=(\ell_i-1)/2,\qquad b_i=\sum_{j=1}^{m_i} j^2=\ell_i(\ell_i^2-1)/24.
```
Choose any strictly increasing unbounded sequence of admissible auxiliary primes $`\ell_i`$. In the argument concerning the image in [FAMILY.md, Section 2](FAMILY.md), one can dispense with the upper endpoint for $`\ell_i`$ by excluding only finitely many primes. Specifically, exclude the primes below $`3800000000`$, the bad primes of the equation and primes dividing denominators, $`2,3,5,7,P,R`$, the primes dividing any nonzero pole order, and any remaining primes that fail the prescribed coordinate conditions for good reduction. At each remaining $`\ell_i`$ the curve has good reduction, the common factor used as a witness is smaller than $`\ell_i`$, and there is still a nontrivial unipotent element at $`P`$. For the initial data we adopt the Legendre interpretation in [FIELDS.md](FIELDS.md). This step requires no assumption that $`e\le p-2`$ at every bad place, and it does not extend the negative margins in [the main arithmetic test](RAW.md) to unbounded $`\ell_i`$. Even setting aside the dispute over the initial data entirely, the theorem below holds for any fixed positive integer $`D_J>1`$ and any such sequence of exponents.

The original degrees in [ACTION.md, Section 1](ACTION.md) are
```math
 Q_i=-\frac{\log D_J}{2\ell_i},\qquad
 \eta_i=\frac{b_i}{m_i}Q_i.
```
Multiplying by $`-2\ell_i m_i`$ and then exponentiating gives two positive integers. We use separate row blocks for the two and set
```math
 H_i=b_i\log D_J,\quad
 S_{i,1}=D_J^{m_i T}\binom10,\qquad S_{i,2}=D_J^{b_i T}\binom01.
 \tag{1}
```
The holomorphic hull volume compared in the original text is $`B_{\Theta,i}`$. Here $`\eta_i`$ accounts only for the original multiplication. Equation (1) specifies the encoding chosen in this note. It preserves the two signed degrees exactly while deliberately discarding the regions, the correlations among local labels, and the order of the hull operations.

## 2. Impossibility of uniform certificates in fixed dimension

Fix $`s\ge2,\ T_0\ge1,\ C_*\ge1,\ \rho>0`$. Suppose each input has an integer coordinate vector $`z_i`$ of dimension $`f`$, with a fixed upper bound $`F`$ on $`f`$, and suppose
```math
\log\max(1,\|z_i\|_\infty)=o(H_i).
```
For instance, taking $`\ell_i`$ and the values at $`\ell_i`$ of finitely many fixed polynomials with integer coefficients as the coordinates meets this condition. Map each integer to a Witt vector of length $`s`$ by the canonical map from the integers. Write $`P_p=p^{s-1}`$ and set $`J_0=\lfloor\rho TP_p\rfloor`$. Here $`p`$ is a test prime and may be much larger than every auxiliary prime on the list.

**Claim.** The following simultaneous requirement is impossible. For every finite sublist of this infinite sequence and every sufficiently large multiple $`T`$ of $`T_0`$, there must be arbitrarily large test primes $`p\equiv1\bmod4`$ such that, for the same $`p`$, every target $`i_*`$ on the list admits a row $`G`$ of scalar polynomials of weighted degree at most $`C_*TP_p`$ satisfying
```math
 G(S_{i,1}-S_{i,2})\equiv0\quad\text{at all }z_i,\qquad
 GS_{i_*,1}\equiv1\quad\text{at }z_{i_*}.
 \tag{2}
```
These congruences are equalities of formal jets in the increments through weighted degree $`J_0`$ after translation by Witt addition. Different targets may use different rows $`G`$. Equivalently, there is a finite sublist for which, for arbitrarily large admissible $`T`$, every sufficiently large $`p\equiv1\bmod4`$ fails for at least one target. The threshold for $`p`$ may depend on the sublist and on $`T`$.

**Proof.** Take $`K=\mathbb Q(i)`$. Both columns are nonzero integral columns with disjoint supports. We have $`r=2,d=1,b_0=2`$ and take $`A_0=2`$. At infinity the maximum logarithm is $`TH_i`$ and the minimum is $`m_iT\log D_J`$. At the finite places the normalized sum of the minima is $`-b_iT\log D_J`$. Thus the global sum of the minima is
```math
 -(b_i-m_i)T\log D_J\le-\tfrac12TH_i .
```
We can therefore fix $`\zeta=1/2`$. Take $`k`$ sufficiently large as required by the theorem, and then take the parameters $`N,H_{\min},\Lambda`$ given for $`F,A_0`$. By the growth condition on the inputs and the unboundedness of $`H_i`$, we can recursively select $`N`$ rows with $`H_1\ge H_{\min}`$, $`H_{i+1}\ge\Lambda H_i`$, and $`\|z_i\|_\infty\le\exp(2H_i/k)`$. Conditions (i) and (ii) of the theorem hold, so (iii) fails. Here $`G`$ and the two columns are considered over the prime field. For $`K=\mathbb Q(i)`$, the primes admitting an unramified place of degree one are precisely those with $`p\equiv1\bmod4`$. We draw no conclusion for inert primes. Alternatively, one may replace $`K`$ by the totally imaginary compositum of the respective number fields of the entries on this sublist, requiring instead an unramified place of degree one over the test prime in that field. The length, starting height, and separation in the theorem are independent of this field. This proves the claim.


## 3. An explicit low-dimensional solution for any given finite list

For any $`N\ge2`$ set $`f=\lceil\log_2N\rceil`$ and assign a distinct binary vector to each row. Use only coordinate zero of each Witt vector. For any $`p\nmid D_J`$, in $`\mathbb F_p[X_1,\ldots,X_f]`$ put
```math
 t_j=X_j^2-X_j,\quad I=(t_1,\ldots,t_f)=\bigcap_{x\in\{0,1\}^f}\mathfrak m_x .
```
The last equality follows by division in each variable and uniqueness of a multilinear polynomial given its values on the cube. The maximal ideals are pairwise comaximal, so
$`I^{J_0+1}=\bigcap_x\mathfrak m_x^{J_0+1}`$.
By the Chinese remainder theorem we may prescribe arbitrary ordinary jets of order $`J_0`$ at all vertices. Reduction by $`X_j^2=t_j+X_j`$ shows that the quotient is spanned by $`X^\epsilon t^a`$ with $`\epsilon_j\in\{0,1\}`$ and $`|a|\le J_0`$. Every collection of jets therefore has a representative of degree at most $`2J_0+f`$.

At the target prescribe the constant row as the jet,
```math
 (D_J^{-m_{i_*}T},\,D_J^{-b_{i_*}T}),
```
and take zero jets everywhere else. Witt addition in coordinate zero is ordinary addition and that coordinate has weight 1, so (2) holds exactly. If $`C_*>2\rho`$, the allowed degree suffices for all sufficiently large $`TP_p`$. The same construction works for any probes with full column rank in separate blocks, using their respective left inverses at the target and avoiding primes at which the ranks drop.

This dimension is minimal among binary encodings. If two rows have the same code, take the first as the target. The constant terms alone at the two points force $`D_J^{(b_i-m_i)T}=D_J^{(b_{i'}-m_{i'})T}\bmod p`$. The two sides are distinct positive integers, so for fixed $`T`$ only finitely many $`p`$ are possible. In particular, an encoding of a single curve that is independent of the auxiliary prime can fail as soon as a second label is introduced.

If only coordinate zero is allowed and $`\rho=1`$, two distinct labels also require degree at least $`2J_0+1`$. Fix $`T`$ and exclude finitely many bad primes. Apply $`G`$ to the column difference of the second row and restrict to the affine line from the first label to the second. The jet at the first point is a nonzero constant and the jet at the second point is zero. Normalizing gives
```math
 g=1\bmod X^{J_0+1},\qquad g=0\bmod (1-X)^{J_0+1}.
```
After division by $`(1-X)^{J_0+1}`$, the coefficient of degree $`J_0`$ is $`\binom{2J_0}{J_0}=\binom{2T}T\bmod p\ne0`$, since $`J_0=Tp^{s-1},p>2T`$. Witt carries enter the higher coordinates, so this line restriction argument does not carry over directly to polynomials using them.

## 4. The worst-case dimension bound obtained directly from the original theorem

Use the quantitative choices in [lines 834–850 of the source](https://github.com/openai/math/blob/main/preprints/The-abc-conjecture-December-11-2026/build/main.tex#L834-L850). Fix the initial parameters, a sufficiently large constant $`B_0`$ (denoted by $`B`$ in the source), and then $`k`$. Let $`Q_0`$ be the smallest power of 2 at least $`\max(2,F)`$, and put $`n=Q_0^2`$. Then
```math
N_F=\lceil\exp(1000nB_0)\rceil\le\lceil\exp(4000B_0F^2)\rceil .
```
For sufficiently large $`N`$, take $`F=\lfloor\sqrt{\log N/(4000 B_0)}\rfloor`$. First fix the corresponding $`H_{\min}`$ and $`\Lambda`$, then choose $`N`$ sufficiently well-separated auxiliary parameters. The first $`N_F`$ rows rule out every integer encoding of dimension $`f\le F`$ satisfying $`\|z_i\|_\infty\le\exp(2H_i/k)`$. The conclusion holds even if the encoding is chosen after seeing the list. For these worst-case lists the original theorem directly gives a lower bound of $`\Omega(\sqrt{\log N})`$ for general encodings with small integer coordinates. Section 3 gives an upper bound of $`O(\log N)`$ when $`C_*>2\rho`$.

## 5. What remains to connect these results to Corollary 3.12

The original corollary concerns a volume inequality for one set of initial data after all indeterminacies and the holomorphic hull operation. The text neither requires jets across parameters for an encoding such as (1) nor claims $`B_\Theta=\eta`$. Section 2 therefore rules out a particular strengthened form of uniform comparison. It leaves open other encodings, constructions whose dimension increases with the length of the list, and approaches using a single point. Conversely, Section 3 shows why a certificate on a finite list does not establish that it arises from the local Kummer arrows, let alone prove the lower bound for an individual input. Test primes in OpenAI’s theorem, auxiliary primes in IUT, and bad primes of the curve have three distinct roles here.


## 6. A logarithmic lower bound from weaker matrix hypotheses in the polarization lemma

This section gives our own argument using the remaining steps of OpenAI’s proof. It improves on the choice of list length obtained directly from the original text. We keep the original constant $`c`$ at $`10^{-4}`$ and change the number of matrix rows to $`n=10^4F`$. We treat only $`A_0=2`$, as needed for (1). The line numbers below refer to the downloaded TeX source **including blank lines**.

**Replacement lemma.** For $`1\le f\le F`$, there exists an $`n\times f`$ matrix $`A`$ with entries in $`\{1,-1\}`$ such that for every submatrix $`A_S`$ consisting of at most $`cn`$ rows,
```math
 A^\top A\succeq (2/5)n\,\mathrm{id},\qquad
 A_S^\top A_S\preceq (n/20)\,\mathrm{id} .\tag{3}
```
Choose the signs independently with equal probabilities. For a fixed unit vector $`v`$, set $`Y_i=a_iv`$, where $`a_i`$ is row $`i`$. The second and fourth moments are $`1`$ and $`3-2\sum_j v_j^4\le3`$, respectively. Introducing an independent standard normal variable $`g`$, we obtain
```math
 \mathbb E e^{Y_i^2/4}
 =\mathbb E_{g,Y_i}e^{gY_i/\sqrt 2}
 \le\mathbb E_g e^{g^2/4}=\sqrt2 .
```
The inequality uses $`\cosh t\le e^{t^2/2}`$. Also, $`e^{-x}\le1-x+x^2/2`$ for $`x\ge0`$, giving
$`\mathbb E e^{-Y_i^2/12}\le1-1/12+3/288\le e^{-7/96}`$. Independence and Markov’s inequality yield
```math
\begin{aligned}
 \Pr(\|Av\|^2>2n)&\le e^{(\log2-1)n/2},\\
 \Pr(\|Av\|^2<3n/4)&\le e^{-n/96},\\
 \Pr(\|A_Sv\|^2>n/30)&\le e^{-n/120}2^{cn/2}\quad(|S|=cn).
\end{aligned}
```
The unit sphere has a $`1/8`$-net of size at most $`17^f`$, as one sees by taking a maximal separated set and comparing the volumes of balls of radius $`1/16`$. A union bound over all net points and all row sets gives a failure probability at most
```math
17^f\left(e^{(\log2-1)n/2}+e^{-n/96}
 +(e/c)^{cn}e^{-n/120}2^{cn/2}\right)<1.
```
For the last step substitute $`f\le F`$ and $`n=10^4 F`$. Each of the three terms, including the factor $`17^f`$, is less than $`e^{-60F}`$. Passing from the net to the entire sphere gives
```math
 \|A\|\le\frac87\sqrt{2n},\qquad
 \sigma_{\min}(A)\ge\sqrt{3n/4}-\frac17\sqrt{2n}>\sqrt{2n/5},\qquad
 \|A_S\|^2\le\frac{64n}{49\cdot30}< n/20 .
```
Smaller row sets can only decrease the last quantity. This proves (3).

**Substitution in the polarization argument.** The [original equivariant polarization lemma](https://github.com/openai/math/blob/main/preprints/The-abc-conjecture-December-11-2026/build/main.tex#L1902-L1964) requires that the second moment of the direction matrix be a multiple of the identity and that the fourth moment be bounded above. Replacing these conditions by (3) gives no reason to retain the original deletion conclusion for arbitrary $`\ell^2`$ weights. Only the following two properties are needed.

1. [Independence in the lower digits](https://github.com/openai/math/blob/main/preprints/The-abc-conjecture-December-11-2026/build/main.tex#L2166-L2207) requires only that full column rank survive deletion of at most $`cn`$ rows. The Gram matrix of the remaining rows is bounded below by $`7n/20`$ times the identity, which gives the result over the reals. There are only finitely many choices of row sets. After excluding finitely many primes, the result holds simultaneously for all those sets over the prime field.
2. In the [commutator for the highest digit](https://github.com/openai/math/blob/main/preprints/The-abc-conjecture-December-11-2026/build/main.tex#L2211-L2304), take $`0\le d_i< q`$ with $`\sum d_i\le cnq`$. For any $`v`$, the quantity $`\sum_i(d_i/q)(a_iv)^2`$ is at most the sum of the largest $`cn`$ terms $`(a_iv)^2`$ because the coefficients lie in $`[0,1]`$ and sum to at most $`cn`$. By (3) this sum is at most $`n\|v\|^2/20`$. For the remaining row set $`I`$ it follows that
```math
 \sum_{i\in I}(q-1-2d_i)a_i^\top a_i
 \succeq n\left(\frac7{20}(q-1)-\frac{2q}{20}\right)\mathrm{id}\succ0\qquad(q\ge2).
```
The Laplacian of the Koszul complex is thus positive definite in positive exterior degrees throughout the required range. The original arguments for successive freeness, reduction of finitely many determinants modulo primes, tensor products, and lifting back from specialization apply unchanged. The elementary extension using $`A^\top/n`$ at the outset serves only to illustrate the problem. The actual construction is independent of this left inverse.

The [decoding parameters](https://github.com/openai/math/blob/main/preprints/The-abc-conjecture-December-11-2026/build/main.tex#L2523-L2545) still use the same constant $`c`$, and the sign matrix still gives $`|y_{ij}|\le f\|z_i\|_\infty`$ over the integers. In the [assembly proposition](https://github.com/openai/math/blob/main/preprints/The-abc-conjecture-December-11-2026/build/main.tex#L3234-L3314), divisibility by $`Q_0^2`$ is used to choose the sign matrix. We replace this step with the existence result above, and $`n\ge\log 2`$ still holds. The incompatibility proposition holds for every $`n\ge1`$. The same new choice of $`n`$ suffices in the [conclusion of the theorem](https://github.com/openai/math/blob/main/preprints/The-abc-conjecture-December-11-2026/build/main.tex#L4886-L4899). This leaves the original appendix on effective abc unchanged and supplies no new constants for it.

**Result.** In Section 4 replace $`N_F`$ by $`\lceil\exp(10^7B_0F)\rceil`$ and take $`F=\lfloor\log N/(10^7B_0)\rfloor`$. This proves that the worst sufficiently well-separated lists require $`f=\Omega(\log N)`$. When $`C_*>2\rho`$, combining this with Section 3 gives $`\Theta(\log N)`$. Allowing arbitrary small integer coordinates does not change this order of growth. The large constants and separation requirements make the lower bound unsuitable for the two concrete finite prime intervals considered in Section 1. The bound concerns the size of a feasible encoding for (1). It gives no estimate for the magnitude of the original corollary’s volume comparison.


## 7. Using the first two Witt coordinates

[Sections 7–9 of WITT_INTERPOLATION.md](WITT_INTERPOLATION.md) extend the existence range of Section 3 to $`C_*>\sqrt{2}\rho`$ and prove the necessary condition $`C_*\ge\sqrt2\rho`$ for polynomials using only these two coordinates. Thus the worst-case encoding dimension $`\Theta(\log N)`$ from Section 6 also holds in this larger range. The lower bound allows all coordinates, while the upper bound requires only two. When $`s=2`$, these two coordinates constitute the entire Witt vector. For $`s>2`$, it remains open whether additional coordinates can reduce the optimal degree further.

A simple impossibility range valid for all lengths is $`C_*\le\rho`$. In this case the target conditions in (2) already force the jets of both components of $`G`$ at that point to be constant. Translation by Witt addition does not increase weighted degree, so the prescribed jet order covers the entire translated polynomial. Translating back shows that $`G`$ itself is constant. As soon as a second label is present, the contradiction between constant terms in Section 3 proves impossibility. Here we exclude finitely many bad primes, fixing $`T`$ before letting the test prime become arbitrarily large.
