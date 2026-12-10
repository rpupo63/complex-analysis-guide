---
label: ex:pf7-product-with-zeros-at-powers-of-two
source: Practice final 7, Problem 3
title: a product with zeros at the powers of 2
placement: k4
order: 57
---
Let $f(z)=\prod_{n\ge1}\bigl(1-\frac{z}{2^n}\bigr)$ and, for $h$ entire, $M_h(r):=\max_{|z|=r}|h(z)|$. (a) Show that the product converges uniformly on every closed disk to an entire function with $f(0)=1$, whose zeros are exactly $2,4,8,\dots$, all simple. (b) Show that $\log M_f(r)\le\frac{(\log r)^2}{2\log2}+\frac{\log r}2+2$ for $r\ge2$, and deduce that $f$ has order $0$. (c) Let $g$ be entire with $g(0)=1$ and $g(2^n)=0$ for all $n\ge1$. Using Jensen's formula, show $\log M_g(R)\ge\sum_{2^n\lt R}\log\frac R{2^n}\ge\frac{(\log R)^2}{2\log2}-\frac{\log R}2$ for $R\ge1$, and conclude $\log M_f(r)/(\log r)^2\to\frac1{2\log2}$.
<details class="sol"><summary>Hint</summary>
(a) @lem:products with $u_n=-z/2^n$. (b) Let $2^N\le r\lt2^{N+1}$. For $n\le N$ use $1+r/2^n\le2r/2^n$; for $n\gt N$ use $\log(1+x)\le x$. (c) @thm:jensens-formula; drop the zeros that are not powers of $2$.
</details>
<details class="sol"><summary>Solution</summary>
<p><b>How to recognise it.</b> A product $\prod(1-z/a_n)$ with $\sum1/|a_n|\lt\infty$ needs only the product lemma. An upper bound for $M_f$ comes factor by factor. A lower bound from the zeros alone is Jensen's formula: each zero inside the circle pushes the circle average of $\log|g|$ up.</p>
<p><b>(a)</b> On $|z|\le\rho$, $|u_n|\le\rho/2^n$, which is summable. By @lem:products the partial products converge uniformly on every closed disk to an entire $f$, which vanishes exactly where a factor vanishes, i.e. at $z=2^m$. Only the factor $n=m$ vanishes there, simply, so the zero is simple. Each partial product is $1$ at $0$, so $f(0)=1$.</p>
<p><b>(b)</b> For $|z|=r$, the triangle inequality on each partial product gives $|f(z)|\le\prod_n(1+r/2^n)=f(-r)$. Let $t=\log_2 r\ge1$ and $N=\lfloor t\rfloor$. For $n\le N$, $r/2^n\ge1$, so
\[ \sum_{n\le N}\log\Bigl(1+\frac r{2^n}\Bigr)\le\sum_{n=1}^N\bigl(\log r-(n-1)\log2\bigr)=\log2\Bigl(Nt-\frac{N(N-1)}2\Bigr)\le\log2\Bigl(\frac{t^2}2+\frac t2\Bigr), \]
because $x\mapsto xt-x(x-1)/2$ increases for $x\le t+\frac12$ and $N\le t$. For $n\gt N$, $\sum_{n\gt N}\log(1+r/2^n)\le\sum_{n\gt N}r/2^n=r/2^N\lt2$. Adding gives the bound, since $\log2\cdot\frac{t^2}2=\frac{(\log r)^2}{2\log2}$. For each $\lambda\gt0$ the right side is $\le r^\lambda$ for large $r$, so by @def:order the order is $\le\lambda$; hence it is $0$.</p>
<p><b>(c)</b> If $g\ne0$ on $|z|=R$, @thm:jensens-formula gives $\frac1{2\pi}\int_0^{2\pi}\log|g(Re^{i\theta})|\,d\theta=\sum_{|a_j|\lt R}\log\frac R{|a_j|}$. Every term is positive, so keep only the zeros $2^n\lt R$; the left side is $\le\log M_g(R)$. This gives $\log M_g(R)\ge S(R):=\sum_{2^n\lt R}\log\frac R{2^n}$. Only finitely many zeros lie in $|z|\le R$ (@thm:isolated-zeros). So for any $R$ take radii $R'\uparrow R$ avoiding them, and use $M_g(R)\ge M_g(R')$ (@lem:maximum-modulus) and $S(R')\to S(R)$. With $t=\log_2R$ and $K=\#\{n\ge1:2^n\lt R\}$, we have $t-1\le K\le t$ and
\[ S(R)=\log2\Bigl(Kt-\frac{K(K+1)}2\Bigr). \]
This is concave in $K$, and equal to $\log2\cdot\frac{t^2-t}2$ at both $K=t-1$ and $K=t$. So $S(R)\ge\frac{(\log R)^2}{2\log2}-\frac{\log R}2$. Apply this to $g=f$ and compare with (b): $\log M_f(r)/(\log r)^2$ is squeezed between $\frac1{2\log2}-\frac1{2\log r}$ and $\frac1{2\log2}+\frac1{2\log r}+\frac2{(\log r)^2}$, so it tends to $\frac1{2\log2}$.</p>
<p><b>Why.</b> The bound of @cor:counting-zeros with $r=R/2$ charges every zero in $|z|\le R/2$ only $\log 2$. For zeros this sparse it gives just $M_g(R)\ge R/4$. Jensen's formula charges the zero $2^n$ the full $\log(R/2^n)$, which recovers the exact constant. So $f$ grows as slowly as any entire function with these zeros, to leading order.</p>
<p><b>Common mistakes.</b> Using $\log(1+x)\le x$ for every $n$ in (b): it gives only $\log M_f(r)\le r$. Writing Jensen's formula without handling zeros on $|z|=R$. Dropping zeros from Jensen's formula without noting that each term is positive.</p>
<p><b>Same skill.</b> @ex:zeros-at-the-integers-force-slow; @ex:the-blaschke-condition; @ex:blaschke-products; @thm:zeros-versus-order.</p>
</details>
