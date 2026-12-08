---
label: ex:pf1-values-come-close-to-everything
source: Practice final 1, Problem 3
title: the values of an entire function come close to every point
placement: n16
order: 40
---
Let $f$ be a non-constant entire function. Show that for every $w_0\in\mathbb C$ and $r\gt0$ there is $z\in\mathbb C$ with $|f(z)-w_0|\lt r$.
<details class="sol"><summary>Hint</summary>
(Official hint.) If not, then $1/(f-w_0)$ is a bounded entire function.
</details>
<details class="sol"><summary>Solution</summary>
<p><b>How to recognise it.</b> "The values avoid a disk, so $f$ is constant": Liouville applied to $1/(f-w_0)$.</p>
<p><b>Solution.</b> Suppose $|f(z)-w_0|\ge r$ for all $z$. Then $f-w_0$ has no zeros, so $h=1/(f-w_0)$ is entire, and $|h|\le1/r$. By @thm:liouville, $h$ is constant, so $f=w_0+1/h$ is constant: a contradiction.</p>
<p><b>Common mistakes.</b> Not saying why $h$ is entire (it is: $f-w_0$ never vanishes).</p>
<p><b>Same skill.</b> This is the first half of @ex:image-of-an-entire-function-is-dense (Homework 3, Problem 5). For other omitted sets, see @ex:pf3-entire-functions-omitting-a-half-plane-or-a-ray.</p>
</details>
