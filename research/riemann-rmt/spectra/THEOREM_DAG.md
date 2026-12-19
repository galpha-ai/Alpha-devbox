# THEOREM_DAG — Project SPECTRA, status of every arrow (Fable, round 1, 4 December 2026)

Status vocabulary: PROVED (here or in this repository, with proof), PUBLISHED (standard literature), FORMALLY VERIFIED PER AUTHORS, AUTHOR-CLAIMED, CONDITIONAL (on a named hypothesis), OPEN, FALSE (counterexample given), BLOCKED (no object exists to test), NOT TESTED.

## A. The zero side (Target A)

| # | Arrow | Status | Evidence |
|---|---|---|---|
| A1 | AH (Lagarias–Rodgers Conj. 2.2) ⇒ F_T asymptotically 2-periodic against fixed test functions | PROVED, unconditional | `AH_BRAGG.md` Prop. 1 |
| A2 | RH ⇒ F_T(α) = T^{−2|α|}log T + |α| + o(1) on |α| ≤ 1 | PUBLISHED | Montgomery 1973 |
| A3 | AH + RH ⇒ lim ∫φF_T = 1 + ∫φ|α−2| (φ ≥ 0, supp ⊂ (1,3), φ(2)=1) | PROVED | `AH_BRAGG.md` Prop. 2 |
| A4 | limsup ∫_{2−δ}^{2+δ}F_T < 1 for some δ < 1 ⇒ ¬AH | PROVED under RH | contrapositive of A3 |
| A5 | sup_{|α−2|<δ}F_T ≤ C with 2δC < 1 ⇒ ¬AH | PROVED under RH | Cor. 3(c) |
| A6 | F_T(2) = o(log T) ⇒ ¬AH | FALSE | Bessel-zero modulated clocks: F_N(2) ≈ 0, band mass 1, gaps within 0.005 of ½ℤ (`ah_bragg_check.log`) |
| A7 | weak AH (almost all gaps) + RH ⇒ A3 | PROVED (sketch) | Rudnick–Sarnak majorant for clustering, `AH_BRAGG.md` §4(iii) |
| A8 | weak AH + RH ⇒ almost all zeros simple and q_k = AH pair correlation | PROVED | `GUE_VS_AH_TRANSFER.md` Prop. 4; Cor. 3(f) |
| A9 | band-limited n-point information of any order excludes the atom | FALSE | Lagarias–Rodgers, Tao; impostor fibre (every member has the atom) |
| A10 | discrete moments Σ|ζ'(ρ)|^{2k} (Gonek/HKO/Milinovich–Ng type) distinguish AH from GUE | FALSE in the finite model | Theorem T2: exact equality ACUE = CUE for k ≤ N (`acue_deriv_moments.log`) |
| A11 | positivity methods (Weil-form compression, rank–trace, inertia, GGÖS) give the upper bound needed in A5 | FALSE (structural) | they yield lower bounds for F only (`FABLE_ROUND1.md` K10) |
| A12 | depth/first-passage separates AH from GUE at scale N^{−2} vs N^{−8/3} | PROVED (finite model) | `NEW_RESULTS.md`, `GUE_VS_AH_TRANSFER.md` Thm 2 |

## B. The prime side (Targets A ↔ D)

| # | Arrow | Status | Evidence |
|---|---|---|---|
| B1 | ∫φF_T near α = 2 ↔ variance of ψ in intervals of length h ≍ T ≍ √X (positive functional of F + main terms) | PUBLISHED (mechanism); exact kernel NOT DERIVED | Montgomery 1973, Goldston–Montgomery 1987; W2 pending |
| B2 | ∫_X^{2X}(ψ(x+h)−ψ(x)−h)² dx ≪ hX log X at h ≍ √x (RH) ⇒ bounded band average of F near 2 ⇒ ¬AH | CONDITIONAL on B1's kernel; mechanism sound | `FABLE_ROUND1.md` §3 |
| B3 | Selberg's RH bound ≪ hX log²X | PUBLISHED | Selberg 1943 |
| B4 | any RH-conditional improvement of B3 by a logarithm at h ≍ √x | OPEN (none known to me) | literature search = experiment 3 |
| B5 | Bragg atom ⇒ nonprincipal Dirichlet-character bias of the prime covariance (CE3 inverse theorem) | FALSE | anomaly is h-smooth/principal (`FABLE_ROUND1.md` K3) |
| B6 | signed prime covariance ⇒ twist-invariant automorphic period (Hypothesis P) | BLOCKED (no candidate); at best as hard as Target B | K1, Lemma T3 |
| B7 | family mean square ⇒ bound on the principal member without exact invariance | FALSE | Lemma T3, constant-coefficient adversary |

## C. The two engines

| # | Arrow | Status | Evidence |
|---|---|---|---|
| C1 | Alpöge archive proves Mathlib's `RiemannHypothesis` and Dirichlet GRH | AUTHOR-CLAIMED; statically clean; NOT COMPILED | `SOURCE_AUDIT.md` §2–3 |
| C2 | Engine A's lemmas (theta-lift multiplicity, seesaw independence, integrality, slope) are reusable | AUTHOR-CLAIMED; NOT EXTRACTED | `SOURCE_AUDIT.md` §4 |
| C3 | cubic theta (3-fold cover of GL_2) and unitary theta lifts share a dual pair / seesaw | OPEN, default FAIL | `FABLE_ROUND1.md` §4 |
| C4 | OpenAI quasi-RH 7/8, 11/12; PrimeGaps186; two-point Chowla | NOT AUDITED HERE | proposal §0 |
| C5 | Alpöge–Furman: ≥ 2/3 simple on-line zeros via finite compression of Weil's form + rank–trace | PUBLISHED, FORMALLY VERIFIED PER AUTHORS | arXiv:2608.13637 abstract |
| C6 | Inoue μ < 0.50895 (RH) | PUBLISHED | arXiv:2604.05733 |
| C7 | tensor Stepanov certificate with m ≍ √X for a two-point object | NOT TESTED | needs C2 |
| C8 | Gram certificate margin −0.01535798 at φ = ½ | NOT VERIFIED | no source here; Schur-complement test stated (K9) |

## D. Finite-model facts from this repository used above

| # | Statement | Status |
|---|---|---|
| D1 | impostor fibre dimensions 0,0,2,10,80,403,1804,7295 (N = 3..10) | EXACT (modular rank + alternant sandwich) |
| D2 | three-point rigidity exact for N ≤ 8; fails at N = 9, 10 (certified mod two primes); unique alternating free direction, width 3.5·10⁻⁶ at N = 9 | EXACT / LP |
| D3 | N = 11 transfer pairs: equal gap laws, different survival (CE4 adversaries) | CERTIFIED (Astra; replayed) |
| D4 | ACUE = CUE on Σ_n|Λ'(λ_n)|^{2k}, k ≤ N | PROVED (T2) + checked N ≤ 9 |
| D5 | E_ACUE|p_{2N+m}|² = E|p_m|², atom mass E|p_{2N}|²/N² = 1 | EXACT (aliasing) |

## E. Gate summary

G0 exact definitions: **PASSED** (A1–A5; A6 shows the single-frequency form is wrong). G1 exact kernel: **PENDING** (W2). G2 period representation: **FAIL by default** (C3). G3 untwisting: **FAIL without an exact identity** (B6, B7). G4 analytic gain: **not reached**. G5 theorem: candidates = T1 (AH ⇒ Bragg, exact), T2 (protected discrete moments), the reformulation "AH-exclusion ⟺ Selberg minus one logarithm at √x" (conditional on the W2 kernel), and the no-go for positivity methods (A11).

## F. Addendum (4 December 2026)

| # | Arrow | Status | Evidence |
|---|---|---|---|
| A10′ | positive discrete moments Σ\|Λ'(λ_n)\|^{2k}, k ≥ 1, are AH-blind; the negative moment k = −1 is not ((N+1)/(2N) vs 1) | PROVED (finite model) | T2, T8; `ph_duality_check.log` |
| A11′ | positivity methods are the wrong tool for the Bragg route only; lower-bound routes L and M exist | CORRECTION of A11 | `ARITHMETIC_VOLUME_AND_AH.md` §5 |
| A13 | ACUE is invariant under complement; Λ_C Λ_{C^c} = z^{2N} − 1 | PROVED | T5 |
| A14 | E_ACUE\|Λ(z)\|^{2k} = E_CUE\|Λ(z)\|^{2k} for all z, k ≤ N (box theorem); all moment-type statistics are AH-blind | PROVED (finite model) | T6 |
| A15 | half-lattice support ⟹ h_j = 0 for N < j mod 2N < 2N (Möbius form factor vanishes on 1 < α < 2), stable under slow phase drift | PROVED (exact lattice); NUMERICAL (drift) | T7; `mobius_formfactor_modulated.log` |
| B8 | AH + RH ⟹ Var[ψ(x+h) − ψ(x)] ~ h log(x/h²) for h = x^θ, θ < 1/2; ≍ h log²x at h ≍ √x | HEURISTIC (T1 + Goldston–Montgomery correspondence); proof to be written | note §4.4 |
| B9 | AH + RH ⟹ Var[M(x+h) − M(x)] = o(h) for h = x^θ, θ < 1/2 | HEURISTIC (finite model exact) | note §4.3–4.4 |
| B10 | Var_μ ≥ c·h for some θ < 1/2 and some c > 0 ⟹ ¬AH | CONDITIONAL on B9 | note §5, route M |
| B11 | sieve model of Λ of level R gives Var ≥ h log(R/h); beating AH needs R > x/h | HEURISTIC | note §5, route L |
| C9 | F_q[t]: short-interval variance of Λ = family form factor at α = n/N > 1; → N as q → ∞ | PUBLISHED | Keating–Rudnick; Katz |
| C10 | F_q[t], q = 2, 3, 5, 7 fixed: plateau, no fold-back, no Bragg value; Möbius variance = diagonal | EXACTLY COMPUTED | `ffield_variance.log` |
| C11 | F_q[t], q large fixed: Var_μ/H = 1 − 1/q + o(1) for h + 1 < (β/p)n, so the half-lattice analogue fails on 1 < α < 1/(1 − β/p) | COROLLARY SKETCHED from Sawin–Shusterman Prop. 4.3; to be verified | note §6 |
| C1′ | Alpöge–Claude proof | MACHINE-CHECKED PER THIRD-PARTY REPORTS; not compiled here | `SOURCE_AUDIT.md` §7 |
