pf2-p5: OK
- Cold solution (scratch chk14-pf2-p5/solution.md): (a) Delta(u^2) = 2u Delta u + 2|grad u|^2 = 2|grad u|^2, so grad u = 0 and u is constant on the connected disk; (b) Im f^2 = 2uv is harmonic. Matches the guide solution.
- Numerics (sympy, check.py): product-rule identity for Delta(u^2) verified symbolically; Delta(uv) = 0 to ~1e-16 at random points of D for f = z^3 e^z, sin z + z^5, 1/(z-2); u = x^2 - y^2 gives Delta(u^2) = 8(x^2+y^2) != 0 as expected.
- Statement in exercises/pf2-p5.md matches the PDF (page 1, Problem 5) in meaning; official hints quoted correctly. The PDF's reminder of the C^2 definition of harmonic is omitted; harmless.
- Labels exist in build/items.json: thm:power-series (6.4.1), thm:cauchy-riemann (1.5.2), lem:harmonic-conjugate-on-a-disk (12.2.1), ex:pf4-three-facts-about-harmonic-functions (12.16.15); all earlier than or in L12, so no forward references. apx:A2, A3, C4 exist and say what is used (Schwarz, MVT/gradient bound on convex sets, connectedness).
- Front matter: label unique (1 file), source given, placement n2 exists (L12 §2, harmonic functions as real parts), order 40 -> item 12.2.3. HTML only, no **, no bare < or > in math.
- Teacher's statement: no problems found.
