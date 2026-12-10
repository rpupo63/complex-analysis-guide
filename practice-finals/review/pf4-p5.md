pf4-p5: FIXED
- Cold solution (scratch chk14-pf4-p5/solution.md): (a) f = e^z + z^2; (b) u = Re F, |e^F| = e^u <= e^M, Liouville; (c) mean value property + IVT. All three agree with the -solutions.tex and the .md.
- Numerics (num.py): Laplacian of u = 0 and Re(e^z+z^2) - u = 0 at random points; f(0) = 1; MVP average 0 and sign change on |z| = 0.1, 0.5, 0.9 for a sample harmonic u with u(0) = 0; |w - M - 1| >= 1 when Re w <= M (alternative in "Why").
- Problem: claims true, hypotheses sufficient (C^2 matches the MVP item's hypothesis), hint correct and enough, points 6+8+6 = 20, short (about PF1 level or easier).
- Solution check: gluing of disk conjugates via open mapping is correct (difference has image in iR, connected disk); Liouville step correct; IVT step correct. Lecture numbers in -solutions.tex match items.json (harmonic conjugate L12, Liouville L12, mean value property L4).
- .md: all @labels exist (thm:cauchy-riemann 1.5.2, thm:mean-value-property 4.2.2, lem:harmonic-conjugate-on-a-disk 12.2.1, thm:open-mapping 12.7.1, thm:liouville 12.16.1, ex:harmonic-functions-of-logarithmic-growth 15.7.3); apx:A24 exists; label unique; placement n16 (Liouville, the last tool used); HTML only; \lt used; statement matches the .tex.
- Fix: .md "Same skill" line: "@ex:harmonic-functions-of-logarithmic-growth;" -> "@ex:harmonic-functions-of-logarithmic-growth (Lecture 15);" because that item is 15.7.3, a forward reference from 12.16.
- Compile of \prob{5} + Problem 5 solution alone: no errors, no overfull hbox.
- Note (no change): the "Related" line cites PM2 2(a), which is a Liouville growth problem, not a harmonic-function one; loosely related through Liouville only.
