pf5-p3: OK
- Cold solution (scratch chk-pf5-p3/mysol.md) agrees with the written solution: (a) removable singularity of g at 0, g = w^m k, growth bound + Cauchy estimate gives degree <= m; (b) value c with maximal preimage count, open mapping on disjoint disks, then (a), degree via a non-critical value; (c) N=1.
- Statement: all claims true; hypotheses sufficient (f nonconstant follows from the preimage bound; max k exists since counts are in {0..N}); hints correct and enough; points 7+10+3=20; length suitable for ~24 min.
- Numerics (python3): z^3-3z has 3 distinct preimages of non-critical values 0, 1+i and 2 preimages of critical value 2; Cauchy-estimate a_4 of z^3-3z+1 -> 0 (1e-18..1e-20) as radius grows; g(w)/w^3 -> 1 for g=1/f(1/w), zero of order 3.
- Solution .tex: lecture citations checked against items.json (removable L9, power series / Cauchy estimate L6, identity L10, open mapping / FTA / growth Liouville L12). Skill comment line present.
- Guide .md: label unique; source correct; placement n16 (Liouville, L12) supplies FTA and growth remark, the last tools; order 55 unique in n16; all @labels exist; apx:C5 exists; HTML only, \lt/\gt used. Statement matches .tex in meaning (hint for (a) slightly shorter, fine).
- Compile of statement + solution: no errors, no overfull hbox.
- No fixes.
