pf2-p4: OK
- Solved cold from the PDF statement (page 1 of practice-final-2.pdf): (a) z=re^{it} gives J=A cos t + iB sin t, onto the ellipse; (b) the factorisation and |zz'|>1 give injectivity. Matches the guide solution.
- Numerics (python3/numpy, scratch chk14-pf2-p4/check.py): ellipse equation residual <4e-14 for r=1.01,1.5,3,10; random ellipse points hit by J(re^{it}) (err ~1e-15); hint identity holds at 1000 random pairs (err 3e-15); for 1000 random c, J(w)=c has at most one root with |w|>1.
- Teacher statement: correct as stated; no DOUBT.
- .md: front matter OK (label unique, source, placement n12 = section of @prop:joukowski-map, order 40); HTML only, \gt used; statement matches PDF in meaning (drops "where x and y are real", implicit in x+iy notation).
- Labels: @prop:joukowski-map (12.12.1, n12) and @ex:pf4-a-dirichlet-problem-by-conformal-map exist in build/items.json. The "with the factor 1/2" remark correctly adapts the proposition (z+1/z onto C\[-2,2]) to C\[-1,1].
- "Same skill: Practice midterms 1-3, Problem 4(a)" checked: those are conformal-map problems; reasonable.
- No fixes.
