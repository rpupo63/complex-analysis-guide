# Handoff — guide — 2026-12-13T20:23:28Z

- Goal: continue from prior work
- Branch: `master`
- Host: `beto`
- Tool: `claude`
- Session: `03fd0c36-d52a-44c5-8c12-101189ec21c0`
- Updated: 2026-12-13T20:23:28Z

## Done
- Checkpoint written (parse/fallback path)

## Next
1. Read this handoff and continue

## Key files
- (see recent context)

## Decisions
- (none captured)

## Recent context
### Last user prompts
- explain the subtlety in the residue theorem and the derivative method to find the residue that im missing out on here that is making this unclear to me. start by explaining the resideu theorem and go on to explain my misconception
- wait so how would i indetify the result here? Do i need to do the laurent expansion for the test? That seems cumbersome. How do i spot this and the special derivative rule
- oh i see so a simple pole does not need to be differentiated?
- what about a pole of order 3? Differentiate twice?
- for the denominator, why do we do the conversion from 1+z^2 to R^2-1? COuldnt it just be straight to R^2 in the denominator or even R^2+1?
- for the denominator, why do we do the conversion from 1+z^2 to R^2-1? COuldnt it just be straight to R^2 in the denominator or even R^2+1?

### Last assistant conclusions
- No. On a test you almost never write out the Laurent series. Section 3 of my last answer used it only to explain why the derivative rule works. In practice you follow a short routine. # Exam routine for residues ## Step 1. Factor the denominator completely The order of a pole is the power of its factor. You need to see that factor written out: (1+z²)² = (z−i)²(z+i)² So i is a pole of order 2, prov
- Yes. For a simple pole you don't differentiate at all. You just evaluate. ## Why The general rule takes m − 1 derivatives. With m = 1 that is zero derivatives, so Res_a f = h(a), where h(z) = (z−a)·f(z). The same Taylor argument as before shows why. If f = h/(z−a), then f(z) = h(a)/(z−a) + h′(a) + ½h″(a)(z−a) + … The 1/(z−a) coefficient is h(a) itself. The derivative h′(a) appears in the constant 
- Because you need a **lower** bound on |1+z²|, and among those three, R² − 1 is the only one that is actually true on the whole arc. ## Why the bound must go downward The ML-estimate needs an **upper bound on |f|** along the arc C_R. The factor 1+z² is in the denominator, so |f(z)| = |e^{2iz}| / |1+z²|² ≤ 1 / (something ≤ |1+z²|)². A smaller denominator gives a bigger fraction. So to bound |f| from
