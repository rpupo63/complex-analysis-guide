pf3-p5: OK
- Solved cold (scratch `chk14-pf3-p5/`). (a) $|f'(0)|\le1-|a|^2$ via Schwarz on $\varphi_a\circ f$; (b) unique $f(z)=(1+2z)/(2+z)=\varphi_{1/2}(-z)$; (c) $|f'(1/2)|\le4/3$, equality iff $f=c\,\varphi_{1/2}$, $|c|=1$. These match the .tex solution and the .md solution.
- Numerics (`num.py`): $\varphi_a'$ formula and $\varphi_a\circ\varphi_a=\mathrm{id}$ at random points; (a) ratio $|f'(0)|/(1-|f(0)|^2)\le0.9957$ over 2000 random Blaschke-type self-maps; (b) $f(0)=0.5$, $f'(0)=0.75$, $|f|=1$ on the circle, $f=\varphi_{1/2}(-z)$; (c) $|f'(1/2)|=4/3$ for $c\in\{1,i,e^{0.7i}\}$, max $1.33317$ over random self-maps with $f(1/2)=0$.
- Problem: claims true, hypotheses enough, hint correct, points 8+6+6=20, length fits ~24 min (similar to PF1 P5).
- .tex solution: chain-rule points correct ($\varphi_a'(a)$ in (a), $\varphi_a'(0)$ in (c)); Schwarz lemma cited as Lecture 12 = items.json `content/L12`.
- .md: labels `def:automorphism-varphi-a`, `lem:is-an-automorphism-of-with`, `thm:schwarz-lemma` (includes equality case used in (b),(c)), `ex:moving-the-zero-to-the-centre` all exist; label `ex:pf3-schwarz-pick-at-a-point` unique; placement `n14` (Schwarz lemma, L12) supplies the last tool; no `**`, no raw `<`/`>` in math; statement matches the .tex.
- Standalone compile of `\prob{5}` + `\section*{Problem 5}`: pdflatex no errors, no overfull hbox.
- No fixes.
