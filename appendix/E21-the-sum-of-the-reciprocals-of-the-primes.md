---
id: E21
title: The sum of the reciprocals of the primes
status:
- cited
---
<div class="env"><span class="hd">Theorem (Euler 1737).</span> $\sum_p\frac1p=\infty$, the sum over all primes.</div>
<p>One proof: for every $N$, $\prod_{p\le N}\big(1-\frac1p\big)^{-1}\ge\sum_{n\le N}\frac1n\ge\log N$, by unique factorization and expanding each factor as a geometric series. Taking logarithms and using $-\log(1-x)\le x+x^2$ for $0\lt x\le\frac12$ gives $\sum_{p\le N}\frac1p\ge\log\log N-\sum_p\frac1{p^2}\to\infty$. In Lecture 17 this shows that the powers $x^p$, $p$ prime, are dense in $C[0,1]$ together with $1$ (@eg:muntz-examples).</p>
<p class="ext">Further reading: <a href="https://en.wikipedia.org/wiki/Divergence_of_the_sum_of_the_reciprocals_of_the_primes" target="_blank" rel="noopener">Divergence of the sum of the reciprocals of the primes</a></p>
