# Working memory for the Riemann / RMT research programme

This file is the durable memory for work under `research/riemann-rmt/`. It is loaded automatically when files in this
directory are read. Keep it short. Add dated entries; do not delete earlier ones without the user's say-so.

## How Bill (Qingyun Sun) wants mathematics done (recorded 4 December 2026, at his request)

Bill is a mathematician trained as a theoretical physicist. He understands a result when he can deform it in his head,
not when he has checked its logic. Therefore, for every mathematical task in this programme:

1. **Concept first.** Before any hard derivation, state which concept you expect to be able to prove: the object, the
   invariant or conservation law, the picture (what moves, what is conserved, what collapses), and the regime or toy
   world in which it is exact. Say it in physicist's language and give a small dictionary to the standard mathematics.
2. **Then grind.** Only after the concept is fixed, do the technical proof or the computation. Prefer an exact finite
   world (cyclic lattice, F_q[t], small N enumeration) in which the concept can be tested before attacking the real one.
3. **Explain as mechanism.** Report results as: the mechanism in a few sentences, what it predicts that was not put in,
   the perturbation that breaks it, and what is still missing. Keep explicit status labels: proved, exactly computed,
   numerically observed, heuristic, author-claimed, open.
4. **Language.** Write to him in Chinese with the natural English technical terms kept in English. Repository documents
   for other readers stay in English unless he asks otherwise.
5. Honesty rules of the programme still apply: no famous conjecture is claimed; every "new" statement says whether it
   may be folklore; counterexamples and no-go results are deliverables.

## Standing facts worth not re-deriving

- AH (Lagarias–Rodgers Conj. 2.2) in physics terms: zeros = free fermions on a half-filled lattice. Bragg peak of the
  form factor at alpha = 2, umklapp fold-back 2 - alpha on (1,2), exact particle–hole symmetry, U^{2N} = 1 (revival).
- Everything provable about zeros corresponds to Dirichlet polynomials of length <= T (finite model: weight <= N,
  or more generally symbols of degree <= N on the 2N-point grid). AH and GUE first differ beyond that length.
