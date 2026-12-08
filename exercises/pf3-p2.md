---
label: ex:pf3-rouche-on-an-annulus
source: Practice final 3, Problem 2
title: Rouché on an annulus
placement: m10
order: 50
---
Let $p(z)=z^5+15z+1$. (a) Show that $p$ has exactly four zeros, counted with multiplicity, in the annulus $\{3/2\lt|z|\lt2\}$. (b) Show that the remaining zero is real and lies in $(-1/15,0)$. (c) Show that $p$ has exactly one real zero, so the four zeros in the annulus form two pairs of complex conjugates.
<details class="sol"><summary>Hint</summary>
On $|z|=2$ the term $z^5$ is the largest; on $|z|=3/2$ the term $15z$ is. For (c), look at $p'$ on $\mathbb R$.
</details>
<details class="sol"><summary>Solution</summary>
<p><b>How to recognise it.</b> "Exactly $k$ zeros" in an annulus $r_1\lt|z|\lt r_2$: count in $D(0,r_2)$, subtract the count in $D(0,r_1)$, and check there are none on $|z|=r_1$. On each circle, compare the sizes of the terms ($|z^5|=r^5$, $|15z|=15r$, $1$) and keep the largest.</p>
<p><b>(a)</b> On $|z|=2$, take $f=z^5$, $g=p$ in @thm:rouche: $|f-g|=|15z+1|\le31\lt32=|f|$. So $p$ has $5$ zeros in $D(0,2)$, like $z^5$ (@def:zero-of-order-m). On $|z|=3/2$, take $f=15z$: $|f-g|=|z^5+1|\le\frac{243}{32}+1\lt9\lt\frac{45}2=|f|$. So $p$ has $1$ zero in $D(0,3/2)$. A zero on $|z|=3/2$ would give $|f-g|=|f|$ there, against the strict inequality; so there is none. Hence $5-1=4$ zeros in the annulus.</p>
<p><b>(b)</b> $p(0)=1\gt0$ and $p(-1/15)=-15^{-5}\lt0$. By the [intermediate value theorem](apx:A24) $p$ has a real zero $x_0\in(-1/15,0)\subset D(0,3/2)$. By (a) there is only one zero in $D(0,3/2)$, so it is $x_0$.</p>
<p><b>(c)</b> $p'(x)=5x^4+15\gt0$ on $\mathbb R$, so $p$ is strictly increasing there and $x_0$ is its only real zero. The coefficients are real, so $\overline{p(z)}=p(\bar z)$ and non-real zeros come in pairs $z,\bar z$. The four zeros in the annulus are non-real, so they form two such pairs.</p>
<p><b>Common mistakes.</b> Using $\le$ instead of $\lt$ in Rouché. Bounding $|15z+1|$ from above by $15|z|-1$ (use $|a+b|\le|a|+|b|$). Subtracting counts without ruling out zeros on the inner circle. In (b), finding a real zero but not saying why it is <em>the</em> zero in $D(0,3/2)$.</p>
<p><b>Same skill.</b> @ex:counting-solutions-with-rouche; Practice midterm 3, Problem 3; Practice final 1, Problem 2.</p>
</details>
