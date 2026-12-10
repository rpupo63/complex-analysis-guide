---
label: ex:pf2-no-holomorphic-interpolation
source: Practice final 2, Problem 3
title: values at $1/n$ that no holomorphic function takes
placement: k1
order: 40
---
(a) Show that there is no holomorphic $f$ on $D(0,1)$ with $f(1/n)=(-1)^n/n$ for every $n\ge2$. (b) Show that there is no holomorphic $f$ on $D(0,1)$ with $f(1/n)=e^{-n}$ for every $n\ge2$.
<details class="sol"><summary>Hint</summary>
(Official hint for (b).) If $f$ is not identically zero and $f(0)=0$, then $f(z)=z^kg(z)$ with $k\ge1$, $g$ holomorphic and $g(0)\ne0$. Then look at $g(1/n)$ as $n\to\infty$.
</details>
<details class="sol"><summary>Solution</summary>
<p><b>How to recognise it.</b> Values prescribed on a sequence that accumulates inside the domain: the identity theorem pins $f$ down from a subsequence, or the order of the zero at the limit point gives a growth rate that the data contradict.</p>
<p><b>(a)</b> Suppose $f$ exists. On the even terms, $f(\frac1{2k})=\frac1{2k}$, so $f$ and $z$ agree on a set accumulating at $0\in D(0,1)$. By @thm:identity-theorem-l10, $f(z)=z$. Then $f(\frac13)=\frac13$, but the data say $f(\frac13)=-\frac13$.</p>
<p><b>(b)</b> Suppose $f$ exists. By continuity $f(0)=\lim f(1/n)=0$. $f$ is not identically zero, since $f(1/n)\ne0$. So $0$ is a zero of some finite order $k\ge1$ (step 1 of the proof of @thm:isolated-zeros: the Taylor coefficients $a_n$ at $0$ are not all $0$; @def:order-of-a-zero). By @thm:power-series on each disk $|z|\le r\lt1$, the Taylor series at $0$ converges to $f$ on all of $D(0,1)$, so $f(z)=z^kg(z)$ with $g(z)=\sum_{n\ge0}a_{n+k}z^n$ holomorphic on $D(0,1)$ and $g(0)=a_k\ne0$. But
\[ g(1/n)=n^kf(1/n)=n^ke^{-n}\to0, \]
so $g(0)=0$ by continuity. Contradiction.</p>
<p><b>Why.</b> A zero of finite order $k$ makes $|f(z)|$ about $|g(0)||z|^k$ near $0$: a power of $|z|$. The data $e^{-n}$ go to $0$ faster than any power of $1/n$.</p>
<p><b>Common mistakes.</b> In (a), using all $n$ at once (the data are not the values of one obvious function). In (b), forgetting to show $f\not\equiv0$ before writing $f=z^kg$.</p>
<p><b>Same skill.</b> @ex:holomorphic-on-the-disk-but-not; Practice midterms 1 and 2, Problem 2(b).</p>
</details>
