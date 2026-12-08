---
label: ex:pf3-entire-functions-omitting-a-half-plane-or-a-ray
source: Practice final 3, Problem 3
title: entire functions omitting a half-plane or a ray
placement: n16
order: 50
---
(a) Let $f$ be entire with $\operatorname{Re}f(z)\le3$ for all $z$. Show that $f$ is constant. (b) Let $f$ be entire with $f(z)\notin[0,\infty)$ for every $z$. Show that $f$ is constant.
<details class="sol"><summary>Hint</summary>
(a) Look at $e^f$. (b) On $\Omega=\mathbb C\setminus[0,\infty)$ the function $s(w)=i\sqrt{-w}$ (principal root) is holomorphic, $s(w)^2=w$ and $\operatorname{Im}s(w)\gt0$. Look at $1/\bigl(s(f(z))+i\bigr)$.
</details>
<details class="sol"><summary>Solution</summary>
<p><b>How to recognise it.</b> "Entire, and the values avoid a large set, so constant": Liouville (@thm:liouville), applied to a function built from $f$ that turns "avoids a set" into "bounded". Builders: $e^{\pm f}$ for a half-plane, $1/(f-c)$ for a disk, a conformal map first for a slit.</p>
<p><b>(a)</b> $e^f$ is entire and $|e^f|=e^{\operatorname{Re}f}\le e^3$, so it is constant by @thm:liouville. Then $f'e^f=0$, and $e^f\ne0$, so $f'\equiv0$ and $f$ is constant. (Alternative: $|f-4|\ge\operatorname{Re}(4-f)\ge1$, so $1/(f-4)$ is entire with modulus at most $1$.)</p>
<p><b>(b)</b> The [principal square root](apx:C8) $\sqrt\zeta=\exp(\frac12\operatorname{Log}\zeta)$ is holomorphic on $\mathbb C\setminus(-\infty,0]$ with $\operatorname{Re}\sqrt\zeta\gt0$ (its argument lies in $(-\frac\pi2,\frac\pi2)$). For $w\in\Omega$, $-w\notin(-\infty,0]$, so $s(w)=i\sqrt{-w}$ is holomorphic on $\Omega$, $s(w)^2=-(-w)=w$, and $\operatorname{Im}s(w)=\operatorname{Re}\sqrt{-w}\gt0$. Then $S=s\circ f$ is entire with $\operatorname{Im}S\gt0$, so $|S+i|\ge\operatorname{Im}(S+i)\gt1$. Thus $h=1/(S+i)$ is entire with $|h|\lt1$, constant by @thm:liouville. So $S$ is constant and $f=S^2$ is constant.</p>
<p><b>Why.</b> The square root halves angles, so it opens the slit plane into a half-plane; $w\mapsto1/(w+i)$ then sends the upper half-plane into the unit disk. It is @ex:image-of-an-entire-function-is-dense with one conformal map in front.</p>
<p><b>Common mistakes.</b> Writing $\sqrt{f}$ without a branch that is holomorphic on the values of $f$. Going from "$e^f$ constant" to "$f$ constant" without $f'e^f=0$ ($e^f$ constant only puts $f$ in $c+2\pi i\mathbb Z$). Applying Liouville to $f$ itself, which need not be bounded.</p>
<p><b>Same skill.</b> @ex:image-of-an-entire-function-is-dense; Practice final 1, Problem 3. The strongest version is Picard's little theorem (Lecture 18).</p>
</details>
