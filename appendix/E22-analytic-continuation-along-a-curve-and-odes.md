---
id: E22
title: Analytic continuation along a curve, and ODEs (placeholder for the lecture of 2 December 2026)
status:
- preview
---
<p class="ext"><b>Placeholder.</b> This entry summarizes the lecture of 2 December 2026 (presumably Lecture 19) before its slides are posted. Replace it with a full lecture when the slides appear in the teacher's repo.</p>
<p><b>Continuation along a curve.</b> @def:continuation extends $f$ from $U$ to one larger open set. To follow $f$ along a curve $\gamma:[0,1]\to\mathbb C$, cover the curve by a chain of open disks $D_0,D_1,\dots,D_n$: choose $0=t_0\lt t_1\lt\dots\lt t_{n+1}=1$ with $\gamma([t_k,t_{k+1}])\subseteq D_k$, so that consecutive disks intersect (both contain $\gamma(t_{k+1})$). A <em>continuation of $f_0$ along $\gamma$</em> is a list of functions $f_k$ holomorphic on $D_k$ with $f_k=f_{k+1}$ on $D_k\cap D_{k+1}$.</p>
<ul>
<li><em>Uniqueness.</em> The intersection of two disks is convex, hence connected. So $f_{k+1}$ is determined by its values near one point of $D_k\cap D_{k+1}$ (@prop:gluing-and-uniqueness, part 2), and by induction $f_0$ determines every $f_k$.</li>
<li><em>The chain does not matter</em> (cited): two chains of disks along the same curve give the same final germ near $\gamma(1)$.</li>
<li><em>The curve can matter.</em> Continuing $\sqrt z$ from $1$ once around the unit circle returns $-\sqrt z$. The <em>monodromy theorem</em> (cited) says that if continuation is possible along every curve in a simply connected open set $\Omega$ (@def:simply-connected), the result depends only on the endpoint, and the pieces glue to one holomorphic function on $\Omega$ (@prop:gluing-and-uniqueness, part 1).</li>
</ul>
<p><b>Use in ordinary differential equations.</b> Consider the linear equation
\[ y''+p(z)\,y'+q(z)\,y=0, \]
with $p,q$ holomorphic on an open set $\Omega$.</p>
<ul>
<li><em>Local solutions</em> (Cauchy's theorem for linear ODEs, cited). On every disk $D(z_0,r)\subseteq\Omega$ there is exactly one holomorphic solution with prescribed $y(z_0)$ and $y'(z_0)$. It is a power series centred at $z_0$, and its radius of convergence is at least $r$: the solution lives on the whole disk on which the coefficients are holomorphic. Compare @thm:power-series.</li>
<li><em>Continuation along curves.</em> Start with a solution $y_0$ on $D_0$ and follow a chain of disks in $\Omega$ along $\gamma$. On $D_{k+1}$, take the solution whose value and derivative match $y_k$ at one point of $D_k\cap D_{k+1}$. Both functions solve the same initial value problem there, so they agree near that point, hence on the connected intersection. So every solution continues along every curve in $\Omega$: a linear equation has no singularities other than those of its coefficients.</li>
<li><em>Global solutions.</em> If $\Omega$ is simply connected, the monodromy theorem turns these continuations into a solution holomorphic on all of $\Omega$. If not, going around a singular point of $p$ or $q$ may change the solution. Example: $y'=\frac{y}{2z}$ on $\mathbb C\setminus\{0\}$ has the local solution $\sqrt z$, which becomes $-\sqrt z$ after one turn around $0$.</li>
<li><em>Nonlinear equations differ.</em> $y'=y^2$, $y(0)=1$ has the solution $\frac1{1-z}$, whose pole at $1$ is not visible in the equation: continuation can stop at points that depend on the initial data.</li>
</ul>
<p class="ext">Further reading: <a href="https://en.wikipedia.org/wiki/Analytic_continuation" target="_blank" rel="noopener">Analytic continuation</a> · <a href="https://en.wikipedia.org/wiki/Monodromy_theorem" target="_blank" rel="noopener">Monodromy theorem</a> · <a href="https://en.wikipedia.org/wiki/Frobenius_method" target="_blank" rel="noopener">Frobenius method</a></p>
