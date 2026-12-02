---
id: u6
slide: Slides 7–8
title: Proof of the area theorem
---

::: proof {title="Proof of the area theorem."}
Let $F\in\Sigma$ (@def:class-sigma) and $0\lt r\lt1$.
<ol>
<li><em>The curve.</em> As $F$ is injective, $C_r:=F(\{|z|=r\})$, parametrized by $w=F(re^{i\vartheta})$, $0\le\vartheta\le2\pi$, is a simple closed $C^1$ curve. Let $E_r$ be the bounded region it encloses ([Jordan curve theorem](apx:C9), cited).</li>
<li><em>Applying the lemma.</em> On $C_r$, $w=F(z)$ and $dw=F'(z)\,dz$ with $z$ on $|z|=r$. So @lem:area-as-a-contour-integral gives
\[ \operatorname{area}(E_r)=\pm\frac1{2i}\oint_{|z|=r}\overline{F(z)}\,F'(z)\,dz, \]
with $+$ if $C_r$ runs counterclockwise and $-$ if it runs clockwise.</li>
<li><em>The integral.</em> Write $F(z)=\sum_{n\ge-1}c_nz^n$ with $c_{-1}:=1$. On $z=re^{i\vartheta}$, $dz=iz\,d\vartheta$, so
\[ \overline{F(z)}\,F'(z)\,dz=i\sum_{m,n\ge-1}n\,\bar c_mc_n\,r^{m+n}e^{i(n-m)\vartheta}\,d\vartheta. \]
The series for $F$ and $F'$ converge absolutely and uniformly on $|z|=r$ ([A.19](apx:A19)), so the double series may be integrated term by term ([A.21](apx:A21)). Since $\int_0^{2\pi}e^{i(n-m)\vartheta}d\vartheta=0$ for $m\ne n$, only $m=n$ survives:
\[ \frac1{2i}\oint_{|z|=r}\overline{F(z)}\,F'(z)\,dz=\pi\sum_{n\ge-1}n|c_n|^2r^{2n}=-\pi A(r),\qquad A(r):=r^{-2}-\sum_{n\ge1}n|c_n|^2r^{2n}. \]
(The term $n=0$ vanishes, and the term $n=-1$ is $-r^{-2}$.)</li>
<li><em>The sign.</em> So $\pi|A(r)|=\operatorname{area}(E_r)\gt0$. The function $A$ is continuous on $(0,1)$ and never $0$, and $A(r)\to+\infty$ as $r\to0$. By the [intermediate value theorem](apx:A24), $A(r)\gt0$ for every $r\in(0,1)$.</li>
<li><em>Conclusion.</em> $A(r)\gt0$ says $\sum_{n\ge1}n|c_n|^2r^{2n+2}\lt1$. So for every $N$, $\sum_{n=1}^Nn|c_n|^2r^{2n+2}\lt1$. Let $r\to1$, then $N\to\infty$: $\sum_{n\ge1}n|c_n|^2\le1$.</li>
</ol>
:::

<p>The sign in step 4 also says that $C_r$ runs clockwise: inverting near the pole reverses orientation, as for $1/z$.</p>
