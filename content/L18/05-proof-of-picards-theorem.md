---
id: z5
slide: Slide 6
title: "Proof of Picard's theorem"
---

::: proof {title="Proof of Picard's little theorem."}
Let $f$ be entire and omit $0$ and $1$ (the equivalent form of @thm:picard-little). We use @cor:bloch-at-every-scale and two lemmas proved in the next sections.
<ol>
<li><em>The shape of $f$.</em> $f$ has no zeros, so $f=e^G$ with $G$ entire (@cor:logarithms-and-square-roots). Let $F:=G/(2\pi i)$, so $f=e^{2\pi iF}$. As $f\ne1$ and $e^{2\pi iw}=1$ exactly for $w\in\mathbb Z$, $F$ takes no integer value.</li>
<li><em>The shape of $F$.</em> In particular $F$ omits $0$ and $1$, so $F=\cosh^2H$ with $H$ entire (@lem:picard-cosh-squared).</li>
<li><em>What $H$ omits.</em> On the set $\Gamma$ of @lem:picard-grid, $\cosh^2$ takes positive integer values (part 1 of that lemma). As $F=\cosh^2H$ takes no integer value, $H$ omits $\Gamma$.</li>
<li><em>No disk of radius $4$.</em> Every disk of radius $4$ meets $\Gamma$ (@lem:picard-grid, part 2). So $H(\mathbb C)$ contains no disk of radius $4$.</li>
<li><em>Conclusion.</em> By @cor:bloch-at-every-scale with $r=4$, $H$ is constant. So are $F=\cosh^2H$ and $f=e^{2\pi iF}$.</li>
</ol>
Bloch's theorem enters only through @cor:bloch-at-every-scale.
:::
