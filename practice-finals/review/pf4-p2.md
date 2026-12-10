pf4-p2: FIXED
- Solved cold (Rouché on the circle |z-λ|=1 after locating zeros via |λ-z|=e^{-Re z}); answers agree with the -solutions.tex and the .md.
- Numerics (mpmath, λ = 1.0001, 1.01, 1.5, 2, 3, 7, 20): argument-principle count on |z-λ|=1 gives 1; count on the right half-disk of radius 60 (indented off the imaginary axis) gives 1; findroot zero is real and in (λ-1, λ); max|e^{-z}| on the circle = e^{1-λ} < 1; h(λ-1) > 0 > h(λ).
- Problem is right: all claims true, hypotheses sufficient, hints correct, points 6+8+6=20, about 15-20 minutes (lighter than teacher's PF1 P2).
- Citations: @thm:rouche = 11.10.1 in content/L11 (tex says Lecture 11, correct); argument principle in L07 (tex "L7", correct); @ex:counting-solutions-with-rouche exists; apx:A24 (IVT) exists; placement m10 = Rouché section, supplies the last tool; label unique; HTML only, \lt/\gt used.
- Fix: .md statement (b) "exactly one zero in $D(\lambda,1)$." -> "..., counted with multiplicity." to match the .tex statement.
- Isolated compile of \prob{2} + Problem 2 solution: no errors, no overfull hbox.
