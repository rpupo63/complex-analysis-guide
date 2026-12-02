---
id: z9
slide: Slide 11
title: "Proof of Bloch's theorem, step 1: a good disk"
---

::: lemma {#lem:bloch-good-disk name="a good disk"}
Let $f$ be as in @thm:bloch. There is a disk $D(z_0,\rho)\subseteq D$ with $|f'|\le2|f'(z_0)|$ on it and $\rho|f'(z_0)|\ge\frac12$.
:::
::: proof
Let $\class{ntn-Mr}{M}:=\max_{|z|\le1}|f'|\lt\infty$, $w_0:=0$ and $\rho_0:=\frac12$. As long as some $w\in D(w_k,\rho_k)$ has $|f'(w)|\gt2|f'(w_k)|$, let $w_{k+1}:=w$ and $\rho_{k+1}:=\rho_k/2$. By induction on $k$:
<ul>
<li><em>The disks stay in $D$:</em> $D(w_k,2\rho_k)\subseteq D$. True for $k=0$; and $D(w_{k+1},2\rho_{k+1})=D(w_{k+1},\rho_k)\subseteq D(w_k,2\rho_k)$, as $|w_{k+1}-w_k|\lt\rho_k$.</li>
<li><em>The product does not decrease:</em> $\rho_k|f'(w_k)|\ge\frac12$ and $|f'(w_k)|\ge2^k$. True for $k=0$, as $f'(0)=1$; and $\rho_{k+1}|f'(w_{k+1})|\gt\frac{\rho_k}2\cdot2|f'(w_k)|$, $|f'(w_{k+1})|\gt2|f'(w_k)|\ge2^{k+1}$.</li>
</ul>
As $2^k\le|f'(w_k)|\le\class{ntn-Mr}{M}$, the construction stops at some $k$. Then $z_0:=w_k$ and $\rho:=\rho_k$ have both properties: no point of $D(z_0,\rho)$ has $|f'|\gt2|f'(z_0)|$, and $D(z_0,\rho)\subseteq D(z_0,2\rho)\subseteq D$.
:::
