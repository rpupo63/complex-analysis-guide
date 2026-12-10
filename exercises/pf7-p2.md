---
label: ex:pf7-increasing-coefficients-and-hurwitz
source: Practice final 7, Problem 2
title: increasing coefficients, and zeros pushed to the circle
placement: m10
order: 57
---
<p>Zeros are counted with multiplicity. (a) Let $n\ge1$, $0\lt a_0\lt a_1\lt\dots\lt a_n$ real, and $P(z)=a_0+a_1z+\dots+a_nz^n$. Show that every zero of $P$ lies in $D(0,1)$. (b) Let $p_n(z)=1+2z+3z^2+\dots+(n+1)z^n$. Show that $p_n(z)\to\frac1{(1-z)^2}$ uniformly on $\{|z|\le r\}$ for each $0\lt r\lt1$, and deduce that for each such $r$ there is $N$ with: for $n\ge N$, all zeros of $p_n$ lie in $\{r\lt|z|\lt1\}$. (c) Show that for $n\ge3$ every zero of $p_n$ satisfies $1-\frac{2\ln n}n\lt|z|\lt1$.</p>
<details class="sol"><summary>Hint</summary>
(a) $(1-z)P(z)=a_0+\sum_{k=1}^n(a_k-a_{k-1})z^k-a_nz^{n+1}$; for $|z|\ge1$ compare the last term with the rest. When is the triangle inequality an equality? (b) Bound the tail of $\sum(k+1)z^k$, and bound $|1-z|^{-2}$ from below. (c) $(1-z)^2p_n(z)=1-(n+2)z^{n+1}+(n+1)z^{n+2}$ and $1-x\le e^{-x}$.
</details>
<details class="sol"><summary>Solution</summary>
<p><b>How to recognise it.</b> Monotone coefficients: multiply by $1-z$ (Eneström–Kakeya). Partial sums of a series whose limit has no zeros: Hurwitz (@ex:hurwitzs-theorem), here made explicit by a lower bound for the limit.</p>
<p><b>(a)</b> Put $b_0=a_0$, $b_k=a_k-a_{k-1}\gt0$; then $\sum_{k=0}^nb_k=a_n$ and $(1-z)P(z)=\sum_{k=0}^nb_kz^k-a_nz^{n+1}$. For $|z|\ge1$,
\[ \Bigl|\sum_{k=0}^nb_kz^k\Bigr|\le\sum_{k=0}^nb_k|z|^k\le a_n|z|^n\le a_n|z|^{n+1}. \]
If $|z|\gt1$ the last step is strict, so $(1-z)P(z)\ne0$. If $|z|=1$ and $P(z)=0$, the triangle inequality is an equality, so $b_0,b_1z,\dots,b_nz^n$ are positive multiples of $b_0\gt0$; as $n\ge1$, $z\gt0$, so $z=1$. But $P(1)=\sum a_k\gt0$. So all zeros lie in $D(0,1)$.</p>
<p><b>(b)</b> Differentiating the geometric series term by term ([A.19](apx:A19)), $g(z):=\frac1{(1-z)^2}=\sum_{k\ge0}(k+1)z^k$ for $|z|\lt1$. For $|z|\le r$, $|g(z)-p_n(z)|\le\varepsilon_n:=\sum_{k\gt n}(k+1)r^k$, the tail of a convergent series, so $\varepsilon_n\to0$: the convergence is uniform ([M-test](apx:A21)). On $|z|\le r$, $|g(z)|\ge\mu:=(1+r)^{-2}$. Take $N$ with $\varepsilon_n\lt\mu$ for $n\ge N$; then $|p_n(z)|\ge\mu-\varepsilon_n\gt0$ on $\{|z|\le r\}$. By (a) (coefficients $1\lt2\lt\dots\lt n+1$) the zeros lie in $D(0,1)$, hence in $\{r\lt|z|\lt1\}$. Equivalently, $|g-p_n|\lt|g|$ on $|z|=r$, and @thm:rouche says $p_n$ has as many zeros in $D(0,r)$ as $g$: none.</p>
<p><b>(c)</b> Two telescoping steps give $(1-z)p_n=\sum_{k=0}^nz^k-(n+1)z^{n+1}$ and $(1-z)^2p_n=1-(n+2)z^{n+1}+(n+1)z^{n+2}$. Let $\delta=\frac{2\ln n}n\in(0,\frac2e]$ and $r=1-\delta$. Then $r\le e^{-\delta}$, so $r^{n+1}\lt r^n\le e^{-2\ln n}=n^{-2}$. For $|z|\le r$,
\[ |(n+2)z^{n+1}-(n+1)z^{n+2}|\le(2n+3)r^{n+1}\lt\frac{2n+3}{n^2}\le1\qquad(n\ge3), \]
as $n^2-2n-3=(n-3)(n+1)\ge0$. So $(1-z)^2p_n(z)\ne0$ there, and with (a) every zero has $1-\frac{2\ln n}n\lt|z|\lt1$.</p>
<p><b>Common mistakes.</b> Forgetting the case $|z|=1$ in (a), or not explaining why equality forces $z=1$ (the fake zero of $1-z$). Proving only pointwise convergence in (b), or a lower bound for $|g|$ at one point instead of on the whole closed disk. Claiming Hurwitz gives zero-freeness on all of $D(0,1)$: the convergence is uniform only on $|z|\le r\lt1$.</p>
<p><b>Same skill.</b> @ex:zeros-of-partial-sums-of-the; @ex:hurwitzs-theorem; @ex:pf1-all-zeros-of-a-monic-polynomial; Qual January 2018, Problem 4.</p>
</details>
