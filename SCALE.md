# From a full set of isomorphisms to a fixed degree — testing the inference on page 184 of IUT III

**English** · [简体中文](SCALE.zh-CN.md) · [English index](README.md) · [Research report](REPORT.md) · [Reproduction guide](REPRODUCING.md)

We apply the scaling test of [Section 4 of DESCENT.md](DESCENT.md) to a prime-strip as defined in the original text, then combine it with the same arithmetic inputs as in [the numerical consistency test](RAW.md). By “fixed degree” we mean that we keep the same real coordinate supplied by the arithmetic structure. We show that a particular formal implication fails. We do not identify the algorithm constructed below for this test with the Kummer composite specified on [page 161 of IUT III](https://www.kurims.kyoto-u.ac.jp/~motizuki/Inter-universal%20Teichmuller%20Theory%20III.pdf#page=161).

## 1. The claim and the inference under examination

Let $`A`$ be an $`\mathcal F^{\Vdash\blacktriangleright\times\mu}`$-prime-strip, let $`C`$ be its global realified category, and let $`Q<0`$ be the degree of its pilot object on the given Picard real line. Consider the following three conditions.

1. Fix the input $`A`$, the structure determining its arithmetic degree, and an existing gluing $`g:T\longrightarrow A`$. The collection of isomorphisms between two objects may be taken to be the full set of such isomorphisms.
2. A construction can be carried out with any isomorphic copy of an intermediate object. It can still be carried out when the input value is fixed at $`Q`$. The output is related to the input by a full poly-isomorphism, meaning the full set of isomorphisms between them.
3. The outputs are compared on the same Picard real line. Their values form a downward-closed set $`S=(-\infty,b]`$.

**These three conditions alone do not imply $`Q\in S`$.** In fact, for any $`c>1`$ one can take $`b=cQ`$. Even if we also require an original negative marking $`c_0 Q`$ to belong to $`S`$, it suffices to have $`c_0\ge c`$. Below we construct the isomorphisms, the full sets of isomorphisms, and the fixed gluing explicitly. Section 4 gives a further example using actual local fields, tensors, regions, hulls, and determinants. Any additional requirement still needs a separate check, in particular the requirement that the output arise from the precise evaluation specified in the original text.

The motivation for this test comes from the temporary suppression of the concrete construction of Θ in [IUT III, p. 182, (xi-b) and (xi-c)](https://www.kurims.kyoto-u.ac.jp/~motizuki/Inter-universal%20Teichmuller%20Theory%20III.pdf#page=182), the comparison on the same real line on page 183, and the passage on [page 184, (xi-e) and (xi-f)](https://www.kurims.kyoto-u.ac.jp/~motizuki/Inter-universal%20Teichmuller%20Theory%20III.pdf#page=184) from the ability to perform the construction for a fixed input to the assertion that the output range covers the input. If “compatibility” is defined to mean that the same real number satisfies both constraints, then conditions 1–3 above are weaker than that definition. In that case one still needs an independent proof that passage to the quotient preserves the same real number.

## 2. Isomorphisms of prime-strips

Following [IUT I, Definition 5.2(iv)](https://www.kurims.kyoto-u.ac.jp/~motizuki/Inter-universal%20Teichmuller%20Theory%20I.pdf#page=134) and [IUT II, Definition 4.9(viii)](https://www.kurims.kyoto-u.ac.jp/~motizuki/Inter-universal%20Teichmuller%20Theory%20II.pdf#page=158), write the data as

```math
A=(C,\operatorname{Prime}(C)\simeq\mathbb V,(L_v)_v,(\rho_v)_v).
```

Here $`\rho_v`$ is an isomorphism of topological monoids from the ray at $`v`$ in the global real divisor space to the local realified divisor ray. For $`t>0`$, put

```math
D_t A=(C,\operatorname{Prime}(C)\simeq\mathbb V,(L_v)_v,(\rho_v/t)_v).
```

Use the same $`t`$ at **every** place, including finite places of good reduction. Keep the original global category and each local object $`L_v`$ unchanged. In particular, the local fundamental groups, splittings, unit modules, and corresponding Kummer structures are preserved.

In the realified model of [The Geometry of Frobenioids I, Theorem 5.2(i) and Proposition 5.3](https://www.kurims.kyoto-u.ac.jp/~motizuki/The%20Geometry%20of%20Frobenioids%20I.pdf#page=100), define

```math
H_t(X,\alpha)=(X,t\alpha),\qquad
 H_t(n,f,D,u)=(n,f,tD,tu).
```

Here $`n`$ is the Frobenius degree, $`f`$ is the base morphism, $`D`$ is the effective divisor of zeros, and $`u`$ belongs to the real linear span of the principal divisors. Scaling by $`t`$ preserves the arrow condition $`n\alpha+D=f^*\beta+u`$ and the composition formula exactly. Since the span is real linear, $`tu`$ is admissible. The inverse is $`H_{1/t}`$. The prime labels are unchanged. Since $`(\rho_v/t)H_t=\rho_v`$, we obtain an isomorphism of the data

```math
h_{t,A}=(H_t,\mathrm{id}_{L_v}): A\overset{\sim}{\longrightarrow}D_t A.
```

This also establishes the standard form condition required by Definition 5.2(iv)(f). For a general presentation, one can transport the data to the model, carry out the construction, and transport the result back. For any isomorphism $`u:A\to A'`$, set $`D_t u=h_{t,A'}u h_{t,A}^{-1}`$. This defines a functor and a natural isomorphism. Composition induces bijections between the corresponding full sets of isomorphisms. We need not assume that arbitrary isomorphisms commute strictly with scaling in the chosen presentation of the category.

The original local generators at bad places are unchanged. Sending them back to the global object via the inverses of the new maps $`\rho_v`$ multiplies each by $`t`$. Thus the marking in the same degree coordinate of the same $`C`$ becomes $`tQ`$. One can check this directly in [IUT III, Remark 2.4.2(iii)–(vi)](https://www.kurims.kyoto-u.ac.jp/~motizuki/Inter-universal%20Teichmuller%20Theory%20III.pdf#page=89). All local ratios $`r_v^\blacktriangleright`$ remain unchanged, and $`\eta`$ becomes $`t\eta`$. That remark specifically discusses the comparison of distinct negative markings on the same ordered Picard group. If we also push the degree coordinate itself forward along the isomorphism, the new function is $`\deg/t`$ and the resulting value remains $`Q`$. Both ways of comparing the values are explicit here.

[IUT II, Corollary 4.10(v), pp. 160–161](https://www.kurims.kyoto-u.ac.jp/~motizuki/Inter-universal%20Teichmuller%20Theory%20II.pdf#page=160) gives compatibility with positive real orbits for the links considered there. The positive real action is precisely multiplication of the arithmetic degree. [The Geometry of Frobenioids I, Theorem 6.4(ii)–(iv)](https://www.kurims.kyoto-u.ac.jp/~motizuki/The%20Geometry%20of%20Frobenioids%20I.pdf#page=114) distinguishes equivalences at the level of realification, those induced by perfection, and those induced by the arithmetic category before realification. The allowed factors are, respectively, arbitrary positive real numbers, at most positive rational numbers, and only 1.

## 3. A fixed gluing and a family of outputs

Fix $`g`$ and let $`t`$ range over all $`t\ge c`$. Put

```math
r_t=h_{t,A}g=D_t(g)h_{t,T}.
```

For every $`t`$ we have $`h_{t,A}^{-1}r_t=g`$. The same formula gives equivariance for all representatives and can be applied simultaneously to intermediate objects and existing arrows. Fix a theater $`E`$ that supplies a rigidification and write $`A(E)`$ for its q-side. For any input $`X`$ equipped with a full poly-isomorphism to $`A(E)`$, we may take $`D_t A(E)`$ as output and retain all isomorphisms from $`X`$ to that output. Restricting the input to $`X=A(E)`$ still gives the same output. This operation uses only the q-side of the given theater and the isomorphism of data above. The original $`g`$ and all local structures remain fixed throughout. The constructions on the two sides form a commutative diagram under the given isomorphisms. We are testing the formal requirements of restricting the input and respecting isomorphisms. Compare the fourth group of triangles in [the author’s April 2026 lecture notes, pp. 9–11](https://www.kurims.kyoto-u.ac.jp/~motizuki/Formalization%20of%20IUT%20(2026-04).pdf#page=10).

The set of output markings on the fixed real line is $`\{tQ:t\ge c\}=(-\infty,cQ]`$. It does not contain $`Q`$. In this construction we never treat $`H_t`$ as an automorphism of the same $`A`$ with every $`\rho_v`$ fixed. If we additionally require transport back along the isomorphism and then take the value of **the marking transported back**, we of course recover $`Q`$. We must then show that this value belongs to the downward-closed interval obtained by taking the hull of the original region and then its determinant. That is precisely the original problem.

## 4. Realizing the output interval in actual local tensor spaces

Use either input from [the numerical consistency test](RAW.md) with $`\ell=6000000001`$. For this explicit test we **specify a new rule** for the admissible images and ask whether it satisfies the qualitative conditions above. At a finite place take $`M_{p,j}=I_p^{\otimes(j+1)}`$, where $`I_p=(2p)^{-1}\log_p O_{K_v}^{\times}`$. At a bad place take $`\theta_{p,j}`$ to be $`\widehat q^{j^2}`$, where $`\widehat q`$ is a $`2\ell`$-th root of the Tate parameter. At a good place take $`\theta=1`$. Set

```math
P_{p,j}=\bigcup_{g M_{p,j}=M_{p,j}}g\left(\theta_{p,j} M_{p,j}\right),
```

where multiplication takes place in one specified tensor factor and $`g`$ ranges over all lattice-preserving linear automorphisms. We may also include the results of permuting labels, multiplying by roots of unity, and choosing different tensor factors. At good places $`P=M`$. Since $`O_{K_v}\subseteq I_p`$, the set at each place contains the ordinary tensor product of rings of integers multiplied by $`\theta`$ before introducing any indeterminacies. At a bad place $`I_p=\mathfrak m^{1-e}`$ is a fractional ideal, so

```math
P_{p,j}=p^{\lfloor\lambda_{p,j}\rfloor}M_{p,j}.
```

Indeed, after dividing out the power of $`p`$ on the right, the lattice generating the union on the left lies in $`M`$ and contains a primitive vector. The lattice-preserving group acts transitively on primitive vectors, and the original sublattice is closed under multiplication by $`\mathbb Z_p`$. At infinity take the ball of radius $`\pi^{j+1}`$ for the tensor product inner product. These initial regions are all compact and are the standard integral lattices at all but finitely many places. Following [Sections 2–3 of SCOPE.md](SCOPE.md), take the union, form the hull, and then take the weighted determinant. Write $`b`$ for the degree after dividing out the common positive power. By [equation (1) of HULL_ORDER.md](HULL_ORDER.md) and Section 7 of RAW.md,

```math
 c_0Q\ \le b\ \le U+A'\log(2)/2\ <Q<0,\qquad
 c_0=\overline{j^2}=\ell(\ell+1)/12.
```

The lower bound uses only the componentwise hulls of the original ordinary integral tensors at each place. They have degree $`-\lambda_{p,j}\log p`$ at bad places and degree 0 at good places. At infinity the hull contains at least the componentwise hull of the unit ball. The upper bound uses the estimate for the full lattice-preserving group and retains the extra allowance at infinity. The same inequalities hold if we first perform further operations in fixed coordinates as listed in the [common upper bound theorem](SCOPE.md), provided that we retain the original input and still take the hull just once at the end.

Leave all finite places unchanged and multiply the radii of all archimedean hulls by $`\exp(-x)`$, with $`x\ge0`$. Under the normalization in [IUT III, Proposition 3.9](https://www.kurims.kyoto-u.ac.jp/~motizuki/Inter-universal%20Teichmuller%20Theory%20III.pdf#page=115), the new degree is exactly $`b-x`$. These are actual subhulls, the largest still being the hull at $`x=0`$. Their determinants have structure arrows to the determinant of the largest hull and lie in the standard connected component of Section 3 of DESCENT.md. In the same global category $`C`$, equal degrees imply isomorphism. We can therefore pair each determinant with the marking in Section 3 for $`t=(b-x)/Q`$. If the denominators of the weights have been cleared, compare equal positive powers. The range of $`t`$ is precisely $`[b/Q,\infty)`$, with $`b/Q>1`$. **Even the output degrees of all the actual subhulls together fail to cover $`Q`$ in this example.** Only the largest hull is required to contain all the original inputs.

The same formulas apply in rigidified copies of the theater. Changing the lattice-preserving representatives leaves the union unchanged. The pairing here uses global Picard classes. We make no claim that the coefficients of the original divisors agree place by place. Nor do we extend the choice of local arithmetic rings to an identity that would remain well defined on arbitrary vectors after forgetting the arithmetic structure. This example allows the full lattice-preserving group but makes specific choices about the insertion of the multiplier and the order of taking hulls. It does not rule out outputs of the original algorithm outside this range.

## 5. Objections and a precise criterion

**The original algorithm has a specific source.** [Pages 160–161 of IUT III](https://www.kurims.kyoto-u.ac.jp/~motizuki/Inter-universal%20Teichmuller%20Theory%20III.pdf#page=160) require IPL to arise from the composition of the precise inverse arrows, Kummer maps, and evaluation maps in the diagram of Remark 3.10.2. [Pages 141–144](https://www.kurims.kyoto-u.ac.jp/~motizuki/Inter-universal%20Teichmuller%20Theory%20III.pdf#page=141) require the loop to close in the sense of the formal quotient after the prescribed steps of taking hulls, making vertical corrections, and so on. The isomorphisms in Section 2 exhibit the full freedom to scale in the relevant category. Section 4 gives comparable negative values in the specified order of operations. Neither argument shows that the specified composite effects this scaling or that the local sets above exhaust all possible log-Kummer images. The conjugation in Section 3 preserves existing diagrams. We do not treat the additional scaling as an unmarked Kummer arrow in the original diagram. [Pages 164–166](https://www.kurims.kyoto-u.ac.jp/~motizuki/Inter-universal%20Teichmuller%20Theory%20III.pdf#page=164) and [page 185, (xi-h)](https://www.kurims.kyoto-u.ac.jp/~motizuki/Inter-universal%20Teichmuller%20Theory%20III.pdf#page=185) specifically warn against replacing the original first power of the Θ-function by an arbitrary higher power.

**One finite place of good reduction suffices.** For a comparison isomorphism $`\psi:A\to A'`$, take the local primitive element $`1_v`$ at any finite place of good reduction and set

```math
d_v(A)=\deg(\rho_v^{-1}(1_v))>0.
```

An isomorphism of the local divisor monoid $`\mathbb N`$ fixes $`1`$. By the uniqueness of the scaling factor in Section 2, the ratios

```math
c(\psi)=d_v(A')/d_v(A)
```

are therefore the same at all these places and equal the ratio of the two pilot markings. It suffices to find a single actual output for which this degree does not increase at one good place, so that $`c(\psi)\le1`$. We then have $`Q\le c(\psi)Q\le b`$. Preserving any one of these degrees exactly forces $`c(\psi)=1`$. The original structure does have a standard normalization, as shown in [IUT I, Example 3.5(i)](https://www.kurims.kyoto-u.ac.jp/~motizuki/Inter-universal%20Teichmuller%20Theory%20I.pdf#page=84). If the comparison isomorphism lifts to an equivalence of the arithmetic categories before realification that commutes with the original realification, Theorem 6.4(iv) likewise gives a factor of 1. The question is whether this condition can hold for the specified composite when degrees are read in the fixed coordinate. Every reconstruction in Section 4 violates this condition.

**The same input and the same unknown value.** [IUT III, pp. 188–191, (citw), (fitw), (etoy), and (ftoy)](https://www.kurims.kyoto-u.ac.jp/~motizuki/Inter-universal%20Teichmuller%20Theory%20III.pdf#page=188) discusses how two statements with different markings are transferred to the same real line. On the strong reading of the text, if the same variable $`z`$ satisfies both $`z=Q`$ and $`z\in S`$, the conclusion follows immediately. In the construction above we can fix the same $`X`$ and have both $`f(X)=Q`$ and $`r_t(X)\in S`$. Both values are degrees on the same real line, but we still need a reason to identify the two values with a single variable. The same distinction between fixed gluing and coverage is needed in [the author’s subsequent discussion, pp. 152–155 and 159–160](https://www.kurims.kyoto-u.ac.jp/~motizuki/Essential%20Logical%20Structure%20of%20Inter-universal%20Teichmuller%20Theory.pdf#page=152). If, after taking the formal quotient, one can still map the same q-marking into the actual downward-closed interval of outputs, the problem is solved. If one can identify only two candidates already in that interval, one must still show that the q-marking itself has such a representative.
