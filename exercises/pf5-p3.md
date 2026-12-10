---
label: ex:pf5-values-taken-boundedly-often
source: Practice final 5, Problem 3
title: entire functions taking each value boundedly often
placement: n16
order: 55
---
<p>(a) Let $f$ be entire, and suppose there are $c\in\mathbb C$ and $r,R\gt0$ with $|f(z)-c|\ge r$ for all $|z|\ge R$. Show that $f$ is a polynomial.</p>
<p>(b) Let $N\ge1$ and let $f$ be entire such that the equation $f(z)=w$ has at most $N$ distinct solutions $z$, for every $w\in\mathbb C$. Show that $f$ is a polynomial of degree at most $N$.</p>
<p>(c) Deduce that every injective entire function is $f(z)=az+b$ with $a\ne0$.</p>
<details class="sol"><summary>Hint</summary>
(a) $g(w)=1/(f(1/w)-c)$ is bounded near $w=0$. (b) Choose $c$ with the largest number $k$ of preimages $z_1,\dots,z_k$; apply the open mapping theorem on small disjoint disks about them, then use (a). For the degree, a polynomial has only finitely many values $p(\zeta)$ with $p'(\zeta)=0$.
</details>
<details class="sol"><summary>Solution</summary>
<p><b>How to recognise it.</b> A condition on $f$ near $\infty$, or on how often values are taken, and the conclusion "polynomial". Get a bound $|f(z)|\le A+B|z|^m$ and use the growth form of Liouville. The substitution $w=1/z$ moves $\infty$ to $0$.</p>
<p><b>(a)</b> For $0\lt|w|\lt1/R$, $|f(1/w)-c|\ge r$, so $g(w)=1/(f(1/w)-c)$ is holomorphic there with $|g|\le1/r$. By @lem:removable-singularities it extends holomorphically to $|w|\lt1/R$. As $g(w)\ne0$ for $w\ne0$, $g\not\equiv0$, so its Taylor coefficients at $0$ are not all zero (@thm:power-series), and $g(w)=w^mk(w)$ with $m\ge0$, $k$ holomorphic, $k(0)\ne0$ (@def:zero-of-order-m when $m\ge1$). Choose $\rho\in(0,1/R)$ with $|k|\ge|k(0)|/2$ on $|w|\le\rho$. For $|z|\ge1/\rho$, with $w=1/z$,
\[ |f(z)-c|=\frac{1}{|w|^m|k(w)|}\le\frac{2}{|k(0)|}\,|z|^m. \]
On the [compact](apx:C5) disk $|z|\le1/\rho$, $|f|$ is bounded. So $|f(z)|\le A+B|z|^m$ on $\mathbb C$, and @cor:cauchys-estimate gives $a_n=0$ for $n\gt m$ (@rem:growth-bounds-the-same-proof). So $f$ is a polynomial.</p>
<p><b>(b)</b> $f$ is not constant: a constant value would have infinitely many preimages. Let $n(w)\in\{0,\dots,N\}$ count the preimages of $w$, let $k=\max n(w)\ge1$, attained at $c$, with preimages $z_1,\dots,z_k$. Take $\delta\gt0$ with the disks $D_j=D(z_j,\delta)$ pairwise disjoint. $f$ is not constant on $D_j$ (@thm:identity-theorem-l10), so $f(D_j)$ is open (@thm:open-mapping) and contains $c$. Hence some $D(c,r)$ lies in every $f(D_j)$. If $z\notin\bigcup D_j$ and $|f(z)-c|\lt r$, then $w=f(z)$ has one preimage in each disjoint $D_j$ and also $z$: $n(w)\ge k+1$, a contradiction. So $|f(z)-c|\ge r$ for $|z|\ge\max|z_j|+\delta$, and $f$ is a polynomial of some degree $d\ge1$ by (a).</p>
<p>$f'$ has at most $d-1$ zeros, so there are finitely many critical values $f(\zeta)$, $f'(\zeta)=0$. Pick $w$ not among them. By @cor:fundamental-theorem-of-algebra, $f-w=a\prod_{i=1}^d(z-\alpha_i)$. A repeated root $\alpha$ would give $f(z)-w=(z-\alpha)^2q(z)$, hence $f'(\alpha)=0$ and $f(\alpha)=w$, so $w$ would be critical. So $w$ has $d$ distinct preimages, and $d\le N$.</p>
<p><b>(c)</b> Injective means $N=1$ in (b): $f$ is a non-constant polynomial of degree at most $1$, so $f(z)=az+b$ with $a\ne0$.</p>
<p><b>Common mistakes.</b> In (a), ignoring the case $g(0)\ne0$ or not saying why the order of the zero is finite. Bounding $|f|$ only for large $|z|$ before using Cauchy's estimate. In (b), using an arbitrary $c$ instead of one with the most preimages, or forgetting that the disks must be disjoint. Claiming $d\le N$ without choosing a $w$ whose preimages are distinct.</p>
<p><b>Same skill.</b> @ex:entire-functions-tending-to-infinity; @ex:injective-entire-functions; @ex:pf4-growth-and-double-periodicity; Practice final 1, Problem 3.</p>
</details>
