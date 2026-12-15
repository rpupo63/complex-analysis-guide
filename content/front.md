<header>
  <div class="eyebrow">A textbook companion · Lectures 1–18</div>
  <h1>Holomorphic Functions</h1>
  <p class="lede">A textbook built from the slides of a course in complex analysis. Part I asks whether a harmonic function is determined by, and can be found from, its boundary values, and answers with finite elements. Part II develops Cauchy's integral theory. Part III uses it to compute integrals and Fourier transforms and to prove the sampling theorem. Part IV studies entire functions through their zeros, ending with the Gamma function. Part V studies conformal maps and closes the circle: the solution of Part I's Dirichlet problem produces the Riemann map. Part VI asks what injectivity, density and omitted values force: Bieberbach and Koebe, Müntz, and Picard.</p>
<p>The main text follows the slides one by one, with every step justified. Background the slides take for granted is collected in a lettered appendix.</p>
</header>

<h3 id="howto">How to read this guide</h3>
<p>Every numbered item is labelled by its logical status. A definition names something and cannot be wrong. A derived result is proved from earlier items. An assumption limits which situations the argument covers.</p>
<div class="legend">
  <div><span class="tag d">Defined</span> A name or convention we choose.</div>
  <div><span class="tag r">Derived</span> Proved here from earlier items.</div>
  <div><span class="tag a">Assumed</span> A hypothesis on $\Omega$, the grid, or $g$.</div>
  <div><span class="tag c">Cited</span> A standard result, used without proof; details in the appendix.</div>
</div>
<p>Three kinds of reference help you move around.</p>
<ul>
<li><b>Lecture notation.</b> Symbols the lecture defines, such as $\class{ntn-Vg}{V^g_\eps}$, $\class{ntn-Ue}{U_\eps}$, $\class{ntn-a}{a}(u,w)$ or $m_n$, are tinted inside formulas. Hover over one to see what it means. Click it (or, on a touch screen, tap it and use the link in the box) to go to its definition.</li>
<li><b>Numbered results.</b> Mentions of numbered items, such as @prop:v-g-eps-is-affine-not or @sec:s12, are links. Hovering shows the statement; clicking takes you there.</li>
<li><b>Background.</b> A dotted link with a small box, such as [Cauchy–Schwarz](apx:A12), goes to the appendix.</li>
</ul>
<p>Each lecture opens with an overview box. The first row is the motivation: the question this lecture answers, with a link to what came before. Then come its goal, its main results, what it uses, and where it is used later.</p>
<p>Each main result is read in three steps. A motivation note says why it is needed. The statement and the proof say what it is and how it is proved. A note labelled "In plain words" says what it means, in a few short sentences. The proof stays complete. The plain note does not replace it.</p>
<p>Exercises, where the slides have them, come with worked solutions that stay folded until you open them.</p>
<p>After any jump, the <b>Back</b> button in the corner returns you to where you clicked, one step at a time. Each appendix entry lists every place that cites it, and the outside references (Wikipedia and similar) are kept there.</p>

<h3 id="roadmap">How the course fits together</h3>
<p>The course was taught as a sequence of self-contained lectures. Read as a book, it falls into six parts.</p>
<div class="tbl"><table class="roadmap">
<thead><tr><th>Part</th><th>Question</th><th>Answer</th></tr></thead>
<tbody>
{{roadmap-rows}}
</tbody></table></div>

<p><b>Threads across the parts.</b> The parts were taught separately, but they lean on each other:</p>
<ul>
<li><em>Two views of one theory.</em> The real and imaginary parts of a holomorphic function are harmonic (@prop:if-satisfy-the-cauchy-riemann, @cor:holomorphic-functions-are-smooth), and the mean value property of Part I (@thm:mean-value-property) is Cauchy's formula of Part II (@thm:cauchys-integral-formula) at the centre of the circle.</li>
<li><em>Part I's tools reused in Part IV.</em> Jensen's formula is the mean value property applied to $\log|f|$, the potential of point charges at the zeros (@sec:j3, @lem:the-mean-of-a-logarithmic-potential, [logarithmic potential](apx:E6)); the maximum modulus lemma is Lecture 4's maximum principle (@lem:maximum-modulus, @cor:maximum-principle).</li>
<li><em>Uniform limits.</em> Harmonic (@cor:uniform-limits) and holomorphic (@thm:uniform-limits) functions survive uniform limits for the same reason: an integral formula with no derivatives in it.</li>
<li><em>Promises kept.</em> Lecture 1 announced the identity theorem and isolated zeros (@thm:identity-theorem, @cor:isolated-zeros): they are proved as @thm:identity-theorem-l10 and @thm:isolated-zeros. Standing @asm:from-now-on-holomorphic-functions (smooth parts) is proved as @cor:holomorphic-functions-are-smooth. The Gaussian integral used in @sec:f18 and @sec:h3 is @cor:the-value-at-frac12-and-the; the Basel sum used in @lem:on-the-real-axis follows from Euler's product ([E.18](apx:E18)).</li>
<li><em>The circle closes.</em> Part I solved the Dirichlet problem on unions of squares (@thm:the-dirichlet-problem-on-a-union). Part V uses that solution, with boundary values $\log|z-z_0|$, to build the conformal map onto the disk (@thm:riemann-mapping-theorem); conversely, a conformal map moves Dirichlet problems to the disk (@cor:transporting-harmonic-functions). The harmonic conjugate of @lem:harmonic-conjugate-on-a-disk is Lecture 1's stream function.</li>
<li><em>Counting zeros.</em> The argument principle (@thm:argument-principle) leads to Rouché's theorem (@thm:rouche); Jensen's formula (@thm:jensens-formula) leads to Hadamard's theorem (@thm:hadamard).</li>
</ul>

<p><b>Recurring techniques.</b> A handful of moves do most of the work. Recognising them makes new proofs much shorter to read.</p>
<div class="tbl"><table>
<thead><tr><th>Technique</th><th>Examples</th></tr></thead>
<tbody>
<tr><td>Open and closed in a connected set: show the good set is nonempty, open and closed</td><td>@thm:strong-maximum-principle, @thm:isolated-zeros, @thm:identity-theorem-l10</td></tr>
<tr><td>The first nonzero Taylor coefficient dominates near the point</td><td>@thm:isolated-zeros, @lem:logarithmic-derivative, @prop:factorization-in-a-disk, @thm:identity-theorem-l10</td></tr>
<tr><td>Move the contour: Cauchy's theorem on the region between two curves</td><td>@lem:moving-the-circle, @prop:the-gaussian-is-its-own-transform, @thm:strips-and-decay, @thm:paley-wiener-a-simple-form</td></tr>
<tr><td>Estimate the added piece by length times maximum ([ML estimate](apx:A25))</td><td>@thm:power-series, @prop:counting-by-residues, @prop:x, @prop:for</td></tr>
<tr><td>Add a margin, prove a strict statement, let the margin go to $0$</td><td>@lem:comparison, @thm:cauchys-integral-formula, @thm:residue-theorem, @thm:step-4-boundary-values</td></tr>
<tr><td>Positivity: a one-sided bound, or energy, controls everything</td><td>@thm:uniqueness, @prop:step-2-its-energy-tends-to, @lem:lemma-b, @lem:no-zeros</td></tr>
<tr><td>Choose the radius to balance growth against decay</td><td>@cor:cauchys-estimate, @thm:upper-bound, @cor:counting-zeros, @thm:zeros-versus-order</td></tr>
</tbody></table></div>

<h3 id="problems">Homework, practice midterms and practice finals</h3>
<p>Every problem from the four homework sets, the three practice midterms and the two practice finals appears as an exercise, placed in the section that supplies the last tool it needs. Each has a hidden hint (the official hint where the sheet gives one) and a full solution. The practice midterms share a pattern: Problem 1 is a trigonometric integral by residues (Lecture 8), Problem 2 is growth bounds and the identity theorem (Lectures 6 and 10), Problem 3 is Rouché (Lecture 11), and Problem 4 is conformal maps and the Schwarz lemma (Lecture 12).</p>
<p>The practice finals (five problems, two hours) range over the whole course: a real integral by a contour (Lecture 8), Rouché (Lecture 11), Liouville and Cauchy's estimate (Lectures 6 and 12), maximum modulus or conformal maps (Lectures 9 and 12), and the Schwarz lemma or harmonic functions (Lecture 12). The course gives no answers for practice finals 1 and 2; the solutions here are written for this guide. Practice finals 3 to 7 are extra practice in the same pattern, not from the course. Finals 5 to 7 were chosen so that, with finals 1 to 4, they cover the problem types of past NYU Complex Variables qualifying exams that this course teaches. Each solution says how to recognise the problem, gives an exam write-up, and lists common mistakes. Printable copies: <a href="https://github.com/rpupo63/complex-analysis-guide/tree/master/practice-finals">practice-finals/</a>.</p>
{{problems-table}}
<h3 id="final">Final exam checklist</h3>
<p>What to know for the final, in rough order of weight. The weights come from the teacher's practice finals 1 and 2 (shown in brackets) and the qual counts in <a href="https://github.com/rpupo63/complex-analysis-guide/blob/master/practice-finals/COVERAGE.md">COVERAGE.md</a>. No official topic list exists. If the teacher gives one in class, it overrides this one.</p>
<p><b>Contour integrals and residues.</b></p>
<ul>
<li>Cauchy's integral formula, also for derivatives: @thm:cauchys-integral-formula.</li>
<li>The residue theorem (@thm:residue-theorem) on half-disks, rectangles and other contours (@prop:other-contours). Use it to evaluate real integrals [PF1 P1: @ex:pf1-cosine-over-one-plus-x-squared; PF2 P1: @ex:pf2-a-rectangle-contour].</li>
<li>The [ML estimate](apx:A25), to show that the arc or side integrals tend to $0$. On the upper half-plane, $|e^{iz}|\le1$.</li>
</ul>
<p><b>Zeros.</b></p>
<ul>
<li>Rouché's theorem (@thm:rouche) and the argument principle (@thm:argument-principle): count zeros in a disk or annulus [PF1 P2: @ex:pf1-all-zeros-of-a-monic-polynomial].</li>
<li>The identity theorem (@thm:identity-theorem-l10) and isolated zeros (@thm:isolated-zeros). Factor $f=z^kg$ with $g(0)\ne0$ [PF2 P3: @ex:pf2-no-holomorphic-interpolation].</li>
</ul>
<p><b>Growth and bounds.</b></p>
<ul>
<li>Cauchy's estimate (@cor:cauchys-estimate), $|f^{(n)}(a)|\le n!\,M/r^n$, then choose the best $r$ [PF2 P2: @ex:pf2-cauchy-estimate-and-choosing-the-radius].</li>
<li>Liouville's theorem (@thm:liouville). If $f$ is entire and misses a disk around $w_0$, then $1/(f-w_0)$ is bounded [PF1 P3: @ex:pf1-values-come-close-to-everything].</li>
<li>Maximum modulus (@lem:maximum-modulus, @lem:maximum-modulus-on-a-bounded-region). Use the trick $q(w)=w^np(1/w)$ [PF1 P4: @ex:pf1-polynomial-bounded-on-the-circle]. It rests on the mean value property (@thm:mean-value-property).</li>
<li>The Schwarz lemma (@thm:schwarz-lemma) [PF1 P5: @ex:pf1-iterating-a-self-map-of-the-disk]. Its Schwarz–Pick form is not stated in the lectures: if $f:\mathbb D\to\mathbb D$ is holomorphic, then
\[ \left|\frac{f(z)-f(w)}{1-\overline{f(w)}f(z)}\right|\le\left|\frac{z-w}{1-\bar wz}\right|,\qquad |f'(z)|\le\frac{1-|f(z)|^2}{1-|z|^2}. \]
To prove it, apply @thm:schwarz-lemma to $\varphi_{f(w)}\circ f\circ\varphi_{w}$, using that $\varphi_a$ (@def:automorphism-varphi-a) swaps $a$ and $0$.</li>
</ul>
<p><b>Series and elementary functions.</b></p>
<ul>
<li>Taylor expansion: @thm:power-series, @cor:taylor-remainder, [power series](apx:A19).</li>
<li>The binomial series, which is not in the lectures. For every complex $\alpha$ and $|z|\lt1$, with the principal branch ([C.8](apx:C8)),
\[ (1+z)^\alpha=\sum_{n\ge0}\binom{\alpha}{n}z^n,\qquad \binom{\alpha}{n}=\frac{\alpha(\alpha-1)\cdots(\alpha-n+1)}{n!}. \]
For $\alpha=m$ a positive integer the sum stops at $n=m$ and holds for every $z$.</li>
<li>$e^z$, $\cos$ and $\sin$ in terms of each other, which are not collected in the lectures:
\[ e^{iz}=\cos z+i\sin z,\qquad \cos z=\frac{e^{iz}+e^{-iz}}{2},\qquad \sin z=\frac{e^{iz}-e^{-iz}}{2i}, \]
\[ \cos(iy)=\cosh y,\qquad \sin(iy)=i\sinh y,\qquad |e^{z}|=e^{\operatorname{Re}z},\qquad |\sin(x+iy)|^2=\sin^2x+\sinh^2y. \]</li>
</ul>
<p><b>Conformal maps.</b></p>
<ul>
<li>Möbius maps $z\mapsto(az+b)/(cz+d)$ with $ad-bc\ne0$. They map circles and lines to circles and lines (@sec:q5). Three points fix one map.</li>
<li>The automorphisms of the disk $e^{i\theta}\varphi_a$ (@thm:automorphisms-of-the-disk) and of the half-plane (@prop:automorphisms-of-h).</li>
<li>The Cayley map from $\mathbb H$ to $\mathbb D$, $z\mapsto(z-i)/(z+i)$ (@prop:cayley-map).</li>
<li>The Joukowski map $J(z)=\frac12(z+1/z)$ (@prop:joukowski-map) [PF2 P4: @ex:pf2-joukowski-circles-and-injectivity].</li>
<li>Strategy: compose simple maps. Use Möbius maps to move two boundary points to $0$ and $\infty$, powers $z^\alpha$ to open a sector or lens, $\log$ and $\exp$ to go between sectors and strips, and Cayley at the end. Worked examples: @sec:n11 and @sec:n12.</li>
</ul>
<p><b>Harmonic functions.</b></p>
<ul>
<li>Cauchy–Riemann (@thm:cauchy-riemann), harmonic conjugates (@lem:harmonic-conjugate-on-a-disk), and harmonic functions composed with holomorphic maps (@thm:harmonic-composed-with-holomorphic) [PF2 P5: @ex:pf2-products-and-squares-of-harmonic-functions].</li>
</ul>
<p><b>Lower priority.</b> Know the statement of the Schwarz reflection principle (@thm:schwarz-reflection). It has appeared on several quals but not on the teacher's practice finals.</p>
<p><b>Likely not on the final.</b> Borel–Carathéodory, Phragmén–Lindelöf, Koebe's one-quarter theorem, the theorems of Bloch and Picard, Müntz's theorem, the prime number theorem, the Weierstrass $\wp$ function and monodromy.</p>
<h3 id="contents">Contents</h3>
{{toc}}<p class="toc-unit">Reference</p>
<ol class="toc">
  <li><span class="n">Roadmap</span><a href="#roadmap">How the course fits together</a></li>
  <li><span class="n">Problems</span><a href="#problems">Homework, practice midterms and practice finals</a></li>
  <li><span class="n">Final</span><a href="#final">Final exam checklist</a></li>
  <li><span class="n">Index</span><a href="#index">Index of the main text</a></li>
  <li><span class="n">Notation</span><a href="#notation">Index of notation</a></li>
  <li><span class="n">App. A</span><a href="#apxA">Calculus and analysis</a></li>
  <li><span class="n">App. B</span><a href="#apxB">Linear algebra</a></li>
  <li><span class="n">App. C</span><a href="#apxC">Sets and topology</a></li>
  <li><span class="n">App. D</span><a href="#apxD">Function spaces</a></li>
  <li><span class="n">App. E</span><a href="#apxE">Context and previews</a></li>
</ol>

