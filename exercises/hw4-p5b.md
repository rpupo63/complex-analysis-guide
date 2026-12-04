---
label: ex:polynomial-solutions-of-f2-plus-g2
source: Homework 4, Problem 5(b)
title: polynomial solutions of $f^2+g^2=1$
placement: k6
order: 2
---
In @ex:cosine-and-sine-parametrize-the-circle, show that if $f$ and $g$ are polynomials, then both are constant.
<details class="sol"><summary>Hint</summary>
$F:=f+ig$ is a polynomial with no zeros, so $\log|F|$ grows only like $\log r$. Use the growth part of @lem:no-zeros with $k=0$.
</details>
<details class="sol"><summary>Solution</summary>
<ol>
<li><em>$F$ has no zeros.</em> $F:=f+ig$ is a polynomial, and $F(f-ig)=1$, so $F$ is entire with no zeros. By @lem:no-zeros, $F=e^G$ with $G$ entire.</li>
<li><em>Slow growth.</em> Write $F(z)=\sum_{k=0}^da_kz^k$ and $C:=\sum_k|a_k|\gt0$. For $|z|=r\ge1$, $|F(z)|\le\sum_k|a_k|r^k\le Cr^d$, so $\class{ntn-Ar}{A}(r)\le\log C+d\log r$. Take $r_j:=j$ and $\varepsilon_j:=(|\log C|+d\log j)/j$. Then $\class{ntn-Ar}{A}(r_j)\le\varepsilon_jr_j$, and $\varepsilon_j\to0$ because $\frac{\log j}j\to0$.</li>
<li><em>$F$ is constant.</em> The second part of @lem:no-zeros, with $k=0$, says that $G$ is a polynomial of degree $\le0$, i.e. a constant. So $F=e^G=c$ with $c\ne0$.</li>
<li><em>$f$ and $g$ are constant.</em> $f-ig=1/F=1/c$, so $f=\frac{c+1/c}2$ and $g=\frac{c-1/c}{2i}$ are constant.</li>
</ol>
<p>In the language of (a): $h=-iG$ is constant. Step 3 can also be replaced by the fundamental theorem of algebra (@cor:fundamental-theorem-of-algebra, Lecture 12): a polynomial with no zeros is constant.</p>
</details>
