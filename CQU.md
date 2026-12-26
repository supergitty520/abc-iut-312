# IUT III 第 141 页 (cQ3) 的固定目标与单位作用

这里区分带结构对象自身的自同构，和忘掉一部分结构后在其几何纤维上的作用。前者有一个具体障碍，甚至在有限非分歧二次扩张上已能看见。后者可以构造，但下面的计算表明它对全局实次数没有分辨力。两者都涉及原文中的局部范畴。本文没有假定作者一定意指前者。

## 1　问题在原证明中的位置

- [III 第 135–137 页 (Ob7)](https://www.kurims.kyoto-u.ac.jp/~motizuki/Inter-universal%20Teichmuller%20Theory%20III.pdf#page=135) 要保留 Galois 群、单位和 Kummer 结构。[第 145 页](https://www.kurims.kyoto-u.ac.jp/~motizuki/Inter-universal%20Teichmuller%20Theory%20III.pdf#page=145) 说明 Galois 群在单位上的忠实作用很重要。
- [第 141–142 页 (cQ3)](https://www.kurims.kyoto-u.ac.jp/~motizuki/Inter-universal%20Teichmuller%20Theory%20III.pdf#page=141) 先讨论局部 Frobenioid，再规定 (⊼lc1)、(⊼lc2)。以下用 $`\mathcal C_H`$ 记第二个范畴。$`H`$ 是给定包所确定的行列式对象，含作者所取的正张量幂。对象是一对 $`(X,[f])`$，其中 $`f:X\to H`$ 是线性箭头，$`[f]=\operatorname{Aut}(H) f`$。态射要求与结构多态射相容。作者随即讨论在此范畴取适当的拉回态射以得到相互兼容的忠实作用。
- [第 143–144 页](https://www.kurims.kyoto-u.ac.jp/~motizuki/Inter-universal%20Teichmuller%20Theory%20III.pdf#page=143) 用 (cQ3)、(cQ4) 解释闭环。作者要求在遗忘单位而取体积的 (sQ5) 之前做这一步。[第 183–184 页 (xi-d)–(xi-f)](https://www.kurims.kyoto-u.ac.jp/~motizuki/Inter-universal%20Teichmuller%20Theory%20III.pdf#page=183) 则由可比和能同时执行的构造走向指定体积的成员关系。辨别第 141 页的作用到底在哪里很重要。

## 2　固定目标定理

取任一有限好位。底域 $`K=K_v`$ 为有限扩张 $`K/\mathbb Q_p`$。先取 $`H`$ 的底为 $`\operatorname{Spec}K`$，覆盖 $`i:\operatorname{Spec}L\to\operatorname{Spec}K`$。写 $`U(L)`$ 为当地模型中盖底恒等的单位群，按加法记，$`B(L)`$ 为相应有理函数群。模型来自 [IUT II 定义 4.9(i)、(iv)、(vi)、(viii)](https://www.kurims.kyoto-u.ac.jp/~motizuki/Inter-universal%20Teichmuller%20Theory%20II.pdf#page=154)、[FrdI 定理 5.2(i)、(ii)](https://www.kurims.kyoto-u.ac.jp/~motizuki/The%20Geometry%20of%20Frobenioids%20I.pdf#page=100) 及 [FrdII 例 1.1](https://www.kurims.kyoto-u.ac.jp/~motizuki/The%20Geometry%20of%20Frobenioids%20II.pdf#page=7)。线性箭头的 Frobenius 次数为 1。若底映射为 $`i`$、有理函数坐标为 $`u_f\in B(L)`$，则
```math
 u_{b\circ f}=u_f+i^* b,\qquad u_{f\circ a}=u_f+a
```
对任意 $`b\in U(K), a\in U(L)`$ 成立。前后复合均不改变零除子。这里没有把 $`U(L)`$ 和指定的单位整格混同，具体见第 3 节。

**命题 A。** 对每个 $`(X,[f])`$ 都有
```math
 \operatorname{Aut}_{\mathcal C_H,\mathrm{base=id}}(X,[f])=i^*U(K)\subseteq U(L).
 \tag{1}
```
这一子群被带结构对象的全部自同构中心化。即使在所有拉回的系统上取极限，也得不到具有自然非平凡 Galois 作用的单位群。

**证明。** 保持结构即 $`f\circ a=b\circ f`$ 对某个 $`b\in U(K)`$ 成立。若把相容性写成轨道相等，条件相同。上述公式给出 $`a=i^*b`$，反向也成立。$`i^*`$ 在单位上单射。在底上有非平凡自同构 $`\sigma`$ 时，共轭在垂直单位上按 $`\sigma^*`$ 或其逆作用，来自 $`K`$ 的单位逐点不动。故中心化。这个计算只用线性和有理函数坐标的相消性，不管 $`X`$ 和 $`H`$ 的理想深度。限制到更小的允许对象集不能增加这些自同构。

还有一个等价描述。选定每个结构箭头的一支。若 $`r:(X,[f_X])\to(Y,[f_Y])`$ 盖 $`j:L\leftarrow M`$（即在谱上从 $`L`$ 到 $`M`$），则 $`f_Y r=b f_X`$。故它线性，且
```math
 D_X=D_r+j^*D_Y,\qquad u_r=u_{f_X}-j^*u_{f_Y}+i^*b . \tag{2}
```
其中 $`D_X=\operatorname{Div}(f_X)`$。反过来，若第一式给出的 $`D_r`$ 非负，第二式对每个 $`b\in U(K)`$ 都给出相容的态射，由模型的除子关系直接核对。复合时参数 $`b`$ 相加。特别在给定对象的拉回塔上，结构箭头可用初始一支复合拉回态射来选，转移映射的参数为零。不同层的垂直自同构按恒等映射连接。在普适覆盖的拉回系统上，无论用有限层单位的直极限，或用相容自同构，所保留的垂直部分都是常群 $`U(K)`$。在该塔的 pro-态射公式 $`\varprojlim_i\varinjlim_j\mathrm{Hom}(X_j,X_i)`$ 中，式 (2) 的单位参数也是常值的独立因子。证毕。

即使最初 $`H`$ 的底必须取某个有限覆盖 $`K_0/K`$，也只需把上述计算限制到在目标底上为恒等的部分。普通自同构在目标底上的作用通过有限群。当自同构 $`a`$ 在 $`X`$ 的底上为恒等时，上方 $`b`$ 必在目标底上为恒等，因为底箭头为满射。于是 $`i^*U(K_0)`$ 的共轭作用至多经这一有限群分解，而真正的单位模在任何开子群上都非平凡。

## 3　为何与原单位作用不相容

在 [II 例 1.8(iv)，第 38–39 页](https://www.kurims.kyoto-u.ac.jp/~motizuki/Inter-universal%20Teichmuller%20Theory%20II.pdf#page=38) 与 [定义 4.9(i)，第 153–154 页](https://www.kurims.kyoto-u.ac.jp/~motizuki/Inter-universal%20Teichmuller%20Theory%20II.pdf#page=153)，取普适覆盖 $`A`$，单位模为
```math
 U_\infty=\mathcal O_{\bar K}^{\times}/\mu(\bar K)
 \simeq(\bar K,+).
```
同构用 $`p`$ 进对数。核为扭子，无穷层的满性由先对 $`p^n x`$ 取指数再取 $`p^n`$ 次根得到。Galois 作用是自然作用。特别要区分 $`U_\infty^{G_L}\simeq L`$ 和 Kummer 结构中指定的整格 $`I^\kappa_{G_L}=\mathrm{im}(\mathcal O_L^\times)\simeq\log\mathcal O_L^\times`$。无需断言有限层一定是整格。无论采用所有不变量，还是对属于整格的单位进行测试，(1) 都只保留从底拉来的部分。

取非分歧二次扩张 $`L/K`$，$`\sigma`$ 为非平凡自同构。取 $`z\in\mathcal O_L`$ 使 $`\sigma z\ne z`$，令 $`u=\exp(2pz)`$。此处指数收敛，$`\log u=2pz`$。于是
```math
 [u]\in I^\kappa_{G_L},\qquad \sigma[u]\ne[u],
 \qquad [u]\notin i^*U(K).
```
对最简单的对象，取 $`X=i^*H`$ 和结构箭头为拉回箭头。乘 $`u`$ 在普通局部 Frobenioid 中是合法的垂直自同构，却不保持 $`[f]`$。这说明失败不依赖任何特殊坏位或初始数据选择。

更强地，即使尝试另选一个忠实的单位作用，若要求它在 $`\mathcal C_H`$ 内、盖底恒等且与 $`G_K`$ 等变，则 (1) 迫使所有 $`[\sigma u/u]`$ 作用平凡。故不存在这样的作用。甚至不显式要求单位盖恒等时，$`U_\infty`$ 是可除阿贝尔群，它到有限群及 profinite 群的同态都是平凡的，故在普适覆盖底的自同构群上仍只能平凡作用。不能用两个互不相关的抽象群单射取代 [第 145 页](https://www.kurims.kyoto-u.ac.jp/~motizuki/Inter-universal%20Teichmuller%20Theory%20III.pdf#page=145) 所需的单位模。

## 4　外部解释与修补的范围

对普通局部范畴，先将整个箭头的两端拉回同一个几何点。此时原目标 $`H`$ 也被 $`H_{\bar K}`$ 替代，两个对象上都乘 $`u`$，线性箭头当然与之交换。Galois 群在纤维以及这些标量上按通常方式作用。若取所有几何点组成的纤维，Galois 群还可置换点。因而在**忘掉固定目标结构后的纤维**上可以有自然的外部作用。对每一有限层把结构箭头改用 $`\operatorname{Aut}(H_L)`$ 的整个轨道，也可以恢复较大的垂直群。这个新轨道在二次例中确实变大。不能据此将上述 $`u`$ 宣称为固定目标范畴中原结构的自同构。

原文说取拉回后有作用，未给出作用的承载函子及商的精确定义。若按带结构对象的内部作用来理解，第 2、3 节给出了直接反证。若指忘却后的外部作用，反证不适用。后一解释还需检查怎样由作用和胶合得到第 184 页指定的实次数。关于这一点，见 DESCENT.md 第 6 节。上述结果单独不证明推论 3.12 的数值结论错误。


## 5　不改变目标，怎样获得外部作用

上述外部解释甚至不要求在原来的 $`\mathcal C_H`$ 中改定义。以下给出两种实现。

一、取底范畴的普适覆盖 $`A`$。在模型坐标中，对 $`X`$ 的底 $`X_0`$ 及有理函数的几何茎 $`B_\infty`$，取集合
```math
 \Omega(X,[f])=
 \coprod_{b\in\mathrm{Hom}(A,X_0)}B_\infty .
```
线性箭头 $`r`$ 盖 $`j`$，令它送 $`(b,t)`$ 到 $`(jb,t+b^*u_r)`$。由 FrdI 定理 5.2(i) 的复合公式可知这是函子。$`G_K`$ 在几何点和系数上同步作用，$`U_\infty`$ 在系数上平移。全半直积均忠实作用，因为平移作用忠实且 $`G_K`$ 在 $`U_\infty`$ 上忠实。每一支线性箭头都与之相容。这也适用于 [第 141 页](https://www.kurims.kyoto-u.ac.jp/~motizuki/Inter-universal%20Teichmuller%20Theory%20III.pdf#page=141) 的全部结构箭头。它给出一个严格定义的、相当强的外部解释。函子忘记了 $`[f]`$，不能从这条事实倒推 (1) 中存在更多自同构。

二、用带结构范畴本身的箭头，也可在一族源上获得完整作用。对有限底 $`T`$ 令 $`H_T`$ 为 $`H`$ 的普通拉回。对任一 $`X`$ 有自然双射
```math
 \coprod_{[a:H_T\to H]}
 \operatorname{Hom}_{\mathcal C_H}\big((H_T,[a]),(X,[f])\big)
 \ \simeq\ \operatorname{Hom}_{\mathcal C,\mathrm{lin}}(H_T,X).
 \tag{3}
```
因为右边的每条箭头 $`z`$ 恰决定一个 $`[a]=[fz]`$。给定 $`u\in U(T)`$，预复合 $`z\mapsto zu`$ 将第 $`[a]`$ 份送到第 $`[au]`$ 份。此处 $`u:(H_T,[au])\to(H_T,[a])`$ 确实是 $`\mathcal C_H`$ 的同构。沿有限塔作拉回，由相同公式得到普适覆盖上的作用。仅在 $`X=H`$、$`[f]=[\mathrm{id}]`$ 时，取拉回箭头及其全部单位倍数就能检验忠实性。对一般目标也可先任取一个盖给定底映射的线性箭头，存在性由有理函数中任意大的有效零除子保证。公式 (3) 的重点是允许改变源上的结构。若只取一份，所得稳定子仍为式 (1)。

因此，“只要把作用改为外部就无法与箭头相容”同样错误。对 [FrdI 命题 2.2(ii)](https://www.kurims.kyoto-u.ac.jp/~motizuki/The%20Geometry%20of%20Frobenioids%20I.pdf#page=45) 中的单位函子，换底及在几何点取值是很自然的。原文不明确要求作用一定为固定带结构对象的自同构，故本文保留上述善意读法。


## 6　所有 pro-对象的障碍与可以修复的定义

**命题 B。** 在固定目标的 $`\mathcal C_H`$ 内，即使允许任取 pro-对象 $`P`$，仍不能在 $`\operatorname{Aut}(P)`$ 中实现上述相容的忠实作用。

**证明。** 仍先设 $`H`$ 在终底。给 $`X`$ 配上集合 $`T(X)=[f_X]`$。由式 (1) 的消去计算或底范畴和局部范畴的满态射性，这是 $`U(K)`$ 的挠集，即自由传递的 $`U(K)`$ 集。对每个相容态射 $`r:X\to Y`$，预复合给出等变双射 $`T(Y)\to T(X)`$。一个态射由底映射和这个双射唯一确定，见式 (2)。对余滤系统 $`P=(X_i)`$，取 $`T(P)=\varinjlim_i T(X_i)`$，仍是挠集，因转移全为双射。上述联合忠实性传到 pro-态射。具体地，取任一目标层，在共同的更深源层上使两支底箭头相等；在该层挠集上两支诱导映射也相等，故两支态射相等。于是
```math
 \operatorname{Aut}(P)\hookrightarrow
 \operatorname{Aut}_{\mathrm{pro}\text{-}\mathcal D}(\operatorname{Base}P)
 \times U(K).
```
右边第一因子为 profinite 群。底为有限传递 $`G_K`$ 集的逆系统，逆极限非空且传递，后者由同时送一个点到另一点的群元素集合的紧致性得出。故逆极限为 $`G_K/J`$，$`J`$ 为闭子群，等变自同构群按相反群约定为 $`N_{G_K}(J)/J`$。连续到有限集合的映射在某有限层分解，故上述逆极限计算对 pro-范畴适用。$`U_\infty`$ 在第一因子上作用必平凡，第二因子交换，故 $`G_K`$ 在其像上共轭平凡。

更具体地，这种表示必杀掉所有归一迹为零的元素。对 $`(\bar K,+)`$ 取 $`G_K`$ 余不变量，恰得 $`K`$。映射为 $`x\mapsto\operatorname{Tr}_{L/K}x/[L:K]`$，其中 $`x\in L`$，与所取有限扩张无关。对含 $`x`$ 的有限正规层作群平均，任一迹零元素均是 $`\sigma y-y`$ 的有限和。若 $`H`$ 在非终底，改用 $`\operatorname{Aut}(H)`$ 挠集。该群按目标底的作用仅比垂直单位多一个有限商。$`U_\infty`$ 仍落在垂直单位内，$`G_K`$ 的某个有限指数子群在其上作用平凡。此子群含非恒等元素，真单位模作用忠实，仍得矛盾。证毕。

**可选的改定义。** 固定 $`H`$ 在终底，按底 $`T`$ 使用 $`H_T`$，以 $`U(T)`$ 的全部后复合轨道为结构。对底映射 $`b:T\to S`$，相容条件用拉回到 $`T`$ 后的箭头来写，即 $`[f_T]=[(b^*f_S)r]_{U(T)}`$，这里先将 $`r`$ 作笛卡尔分解。记所得范畴为 $`\mathcal C_H^\#`$。取 $`Q_L=(H_L,[\mathrm{id}])`$，则
```math
 \mathrm{Hom}_{\mathcal C_H^\#}(Q_M,Q_L)
  =\mathrm{Emb}_K(L,M)\times U(M).
```
原固定目标范畴中相应的式子为 $`\mathrm{Emb}_K(L,M)\times U(K)`$。按 pro-态射公式先对 $`M`$ 取直极限再对 $`L`$ 取逆极限，新塔的自同构群为 $`U_\infty\rtimes G_K`$（视约定可取反群），具有正确的非平凡作用。由原范畴到新范畴的自然函子在终底不变，忠实但不满。普通变基后仍按**原来**的 $`U(K)`$ 判断相容也无济于事，因为 $`U(L)\to U(M)`$ 单射，较大层上来自 $`U(K)`$ 的元素在 $`L`$ 层已经来自 $`U(K)`$。这些结果一起说明，固定目标下的内部问题可以准确隔离，且存在能保留单位模的外部解释和修订版本。两者均未改变全局实化次数没有被局部同构控制的事实。


### 6.1　只用拉回箭头的外部解释

固定终底对象 $`(X,[f])`$。选笛卡尔箭头 $`p_T:X_T\to X`$，取所有带结构源的并
```math
 E_T(X)=\coprod_{[a]}\mathrm{Hom}^{\rm pb}_{\mathcal C_H,T\to1}
 ((X_T,[a]),(X,[f])) .
```
每支为 $`p_Tu`$，$`u\in U(T)`$，对应 $`[a]=[fp_Tu]`$。换一个笛卡尔提升，可经唯一的笛卡尔同构传送。对任何终底线性 $`g:X\to Y`$，有 $`gp_T^X u=p_T^Y u\,g_T`$，其中 $`g_T`$ 在两侧标号相应改变后仍是带结构箭头。对覆盖塔取直极限，得到与各终底线性箭头相容的自然 Galois 作用及几何单位平移。这一构造用到了 $`\mathcal C_H`$ 到普通局部范畴的具体遗忘实现，与第 5 节的 (3) 一致。因 [III 第 141 页](https://www.kurims.kyoto-u.ac.jp/~motizuki/Inter-universal%20Teichmuller%20Theory%20III.pdf#page=141) 两次都提到取拉回，读成对一族拉回箭头的作用具有原文依据。不能仅从内部自同构的反例断言作者在此处犯了不可修补的错误。


## 7　有限好位上的范畴等价

在第 2 节有限好位的同一模型中，设终底上 $`H`$ 的除子坐标是 $`\beta`$。记 $`\mathcal D`$ 为底范畴，$`\Phi`$ 为有效除子幺半群。考虑对象 $`(T,D)`$，其中 $`D\in\Phi(T)`$。定义一条到 $`(S,E)`$ 的箭头为一支底映射 $`j:T\to S`$ 和不等式 $`D\ge j^*E`$（后者只有真假，没有额外选择）。记这个范畴为 $`\mathcal P`$，用 $`B U(K)`$ 表示只有一个对象、箭头群为 $`U(K)`$ 的范畴。则
```math
 \mathcal C_H\simeq \mathcal P\times B U(K).
 \tag{5}
```
事实上可取标准代表
```math
 X=(T,i_T^*\beta-D),\qquad f=(1,i_T,D,0).
```
由式 (2)，底映射 $`j`$ 和单位参数 $`b\in U(K)`$ 给出唯一箭头，零除子为 $`D-j^*E`$，有理函数坐标为 $`i_T^* b`$。复合只是合成底映射并相加单位参数。对任一对象取其结构箭头的一支，用式 (2) 取同底、同零除子、参数为零，就得到与标准代表的同构。由此完全忠实且本质满。若采用把所有 $`\Phi(T)`$ 用归一赋值识别为同一有序幺半群 $`\Phi`$、拉回为恒等的模型，还可写 $`\mathcal P=\mathcal D\times\operatorname{Ord}(\Phi)^{\rm op}`$。未作这种识别时使用拉回不等式的版本。

这个分解说明了一个限制。若把整套固定目标范畴的垂直单位解释为自同构，任一层读出的仍是 $`U(K)`$。要取到扩张域的单位模，必须使用第 6.1 节所讨论的几何实现，或换用允许变化目标的结构。
