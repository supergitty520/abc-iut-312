# 复无穷位的径向投影和对数体积

## 1　一条可直接核对的错误

[IUT III 注记 1.2.2(ii)，第 36 页](https://www.kurims.kyoto-u.ac.jp/~motizuki/Inter-universal%20Teichmuller%20Theory%20III.pdf#page=36) 取复无穷位 $`k=\mathbb C`$、$`O_k^\times=S^1`$、$`\exp_k`$ 为普通指数。[同文注记 3.9.4(vi)，第 125–126 页](https://www.kurims.kyoto-u.ac.jp/~motizuki/Inter-universal%20Teichmuller%20Theory%20III.pdf#page=126) 取 $`|k|=k/O_k^\times`$，并明确把 $`\log_k(O_k^\times)`$ 定义为 $`\exp_k^{-1}(O_k^\times)`$。声称将自然投影限于此集得到一个同胚。按上述定义，该映射就是
```math
 i\mathbb R\longrightarrow\mathbb R_{\ge0},\qquad it\longmapsto |t|.
```
它把 $`i`$ 和 $`-i`$ 送到同一点，因而不是同胚。即使不指定映射，两空间也不同胚，删去半直线的端点与删去直线的一点所得空间的连通性不同。

这个问题涉及原文紧接着使用的测度。令 $`0<b<\pi`$，取 $`S=i[-b,b]`$。指数在 $`S`$ 上单射，弧长等于 $`2b`$，径向投影的长度却是 $`b`$。两者对数差 $`\log 2`$，$`b`$ 再小也一样。不能直接把 $`S\mapsto\operatorname{length}(|S|)`$ 当成虚轴上通常的可加测度。例如 $`i[1,2]`$ 和 $`-i[1,2]`$ 不交，却有相同投影。

## 2　原来引用的命题为什么仍成立

[《Topics in Absolute Anabelian Geometry III》命题 5.7(ii)(a)、(c)，第 138 页](https://www.kurims.kyoto-u.ac.jp/~motizuki/Topics%20in%20Absolute%20Anabelian%20Geometry%20III.pdf#page=138) 要求径向投影和指数**都**在被比较的集合上单射。其可加性条件也指投影不交。上面的 $`S`$ 不满足第一项，所以不是对这条较早命题的反例。

[IUT III 注记 3.9.4(i)，第 120–121 页](https://www.kurims.kyoto-u.ac.jp/~motizuki/Inter-universal%20Teichmuller%20Theory%20III.pdf#page=120) 的 $`\mathrm{Rss}(M)`$ 是按积分值对非负简单函数取商。任意紧的正测度子集 $`A`$ 经延零嵌入，都诱导 $`\mathrm{Rss}(A)\simeq\mathrm{Rss}(M)`$，因为任意非负积分值可由 $`\lambda\mathbf1_A`$ 实现。由此可以直接修复到该商上的比较。

在虚轴上先用通常的长度测度。固定 $`0<a<b<\pi`$，取 $`I=i[a,b]`$。从 $`I`$ 到 $`[a,b]`$ 的径向投影及从 $`I`$ 到 $`\exp(I)`$ 的指数都是保长度的同胚。分别将三个紧集包含进虚轴、半径空间、单位圆，应用上一段的延零同构，即得三者的 $`\mathrm{Rss}`$ 在相同积分值下的典范同构。选负半轴或另一段满足条件的弧段产生的映射相同，因为所有箭头都保持积分，积分在商上是单射。这也避免了任意选定一侧为唯一正向的困难。另一种等价表述是仅以这些共同单射的小片构造同构，根本不定义将虚轴上的一切集合送到半径空间的同胚。

## 3　对推论 3.12 的实际影响

第 126 页按原文所写的具体同胚及经它拉回的测度不成立。上述修正可以保留[第 145 页注记 3.9.6](https://www.kurims.kyoto-u.ac.jp/~motizuki/Inter-universal%20Teichmuller%20Theory%20III.pdf#page=145) 所用的小区域体积换算，也可以保留实化半单化上的积分值恒等。不能据此在最终公式中擅自加减 $`\log 2`$。更不能据此声称已经否定推论 3.12。

修正还揭示了同构所保留的信息量。对数体积在 $`\mathrm{Rss}`$ 上不变，只给实数与同一实数之间的比较。它不把一条独立给定的刚化线上的特定数值自动送进另一个包的体积区间。与此相关的原文见 [III 第 138–144 页 (Ob9)、(sQ3)–(sQ5)](https://www.kurims.kyoto-u.ac.jp/~motizuki/Inter-universal%20Teichmuller%20Theory%20III.pdf#page=138) 及[作者后续说明 §3.10 (Stp7)–(Stp8)](https://www.kurims.kyoto-u.ac.jp/~motizuki/Essential%20Logical%20Structure%20of%20Inter-universal%20Teichmuller%20Theory.pdf#page=153)。
