# SOURCE_AUDIT — Project SPECTRA, workstream W0 (Fable)

*4 December 2026. Status vocabulary: **published** (peer-visible, standard), **formally verified per authors**, **author-claimed**, **statically clean / not compiled**, **conditional**, **open**, **false**, **not audited here**.*

## 0. What was and was not done

Done here: the Alpöge announcement was read in full; the Lean archive (14 parts, 239 MB, 1.4 GB unpacked) was downloaded twice (hashes identical on both dates), reassembled, listed, extracted and statically audited with the reproducible script `alpoge_lean_audit.sh` (log: `alpoge_lean_audit.log`). The Lagarias–Rodgers, Alpöge–Furman and Inoue abstracts were fetched from arXiv and the Lagarias–Rodgers definition of AH was located in the paper.

Not done here: **no Lean compilation**. Two attempts to obtain a Lean toolchain (the elan installer, then the official v4.33.1 release tarball) were refused by this sandbox's auto-mode classifier. Compilation is the only decisive test of the claim and must be run elsewhere (§3). The OpenAI quasi-RH manuscripts and repositories were **not audited here** (left to Astra/Codex per the proposal).

## 1. Alpöge, "Remark" (https://alpo.ge/remark.pdf)

- 4 pages, pdfTeX, created 20 Nov 2026 12:52 UTC; sha256 `3fc97784…feb8d`.
- Content: a personal announcement that the author, "working with Claude", has a proof of RH, that the method extends to GRH for Dirichlet L-functions, and that the argument is formalised in Lean "without assumptions". Only Lean is presented; the author declines to post a human-readable proof ("I decided to only present Lean") and reports an auto-generated document of 250,000+ pages.
- Mathematical content: none that can be checked. A 20-item timeline of ideas (Stepanov determinant; "qN = Mk + R" sign-only argument for Weil/Deligne; iterated theta lifts U(X_0) → … → U(X_m) with m ≍ √X "mimicking multiplicity"; seesaw / Bessel period independent of Hecke characters; Chowla–Selberg, Weyl, Siegel mass; Bost slope inequality; Iwasawa tower chosen via Behrend; relative trace formula via the sixfold cover of GL_5; a weakening of Vandiver). The author states that parts of his own descriptions "might make zero sense" and that he lacks mastery of higher-rank automorphic forms.
- Status: **author-claimed**. Nothing here is usable as a lemma.

## 2. The Lean archive (https://alpo.ge/lean.tar.gz.part01–14)

**Shape.** 175,187 `.lean` files, 17.37 million lines; project name `tree`; toolchain `leanprover/lean4:v4.33.1`; sole dependency Mathlib at upstream revision `0df444a360eaa60ab8c11dca51a86af692955474` (github.com/leanprover-community/mathlib4, not a fork); `maxHeartbeats = 4000000`, `--tstack=400000`. Libraries: BuildAid (5), CompanionTheory (2,024), Development (141,514), Formalism (18,252), GroundTheory (8,507), Lemmata (167), PositivityTheory (446), ReciprocityTheory (3,844), Supplements (3), Main. Declaration counts: 784,092 `theorem`, 34,663 `lemma`, 212,817 `def`, 8,286 `structure`, 7,820 `instance`. The transitive import closure of `Main` is the whole project (175,187 files, 17.5 M lines) plus 344 Mathlib modules (many files `import Mathlib`).

**Statement.** `src/Statements.lean` (imports only Mathlib) and `src/Main.lean`:

```
theorem riemannHypothesis : RiemannHypothesis := rhOfAll
theorem riemannZeta_eq_zero_re : RiemannZetaZerosOnLine := rhOfAll
theorem LFunction_ne_zero_of_half_lt_re : DirichletLNonvanishingRightOfHalf := allChi
theorem LFunction_eq_zero_re : DirichletLZerosOnLine := claimAll.2.1
theorem LFunction_eq_zero_re_of_isPrimitive : PrimitiveDirichletLZerosOnLine := critAll
```

`RiemannHypothesis` is Mathlib's own definition; the other four are stated in `Statements.lean` with Mathlib's `riemannZeta` and `DirichletCharacter.LFunction`. No root-level redefinition of `riemannZeta`, `RiemannHypothesis` or `completedRiemannZeta` exists in the project (the one grep hit, `riemannZeta₁_ne_zero_of_one_le_re`, is a lemma name, not a definition). So the theorem claimed is the genuine RH, plus GRH for all Dirichlet L-functions.

**Proof chain at the top.** `rhOfAll := Formalism.VW.rh_of_every allChi`, `allChi := UpperTheory.FinalTheorems.everyCharacter`, with `UpperTheory.EveryCharacter := ∀ N χ s, 1/2 < Re s → (χ ≠ 1 ∨ s ≠ 1) → LFunction χ s ≠ 0`. The reductions EveryCharacter ⇒ RH and ⇒ critical-line statements (`CritLine.lean`, `RhOfRight.lean`, `RiemannHypothesisOfEveryCharacter.lean`) are short, correct Mathlib-style functional-equation arguments (`completedRiemannZeta_one_sub`, `Gammaℝ_eq_zero_iff`, `LFunction_modOne_eq`, `completedLFunction_one_sub`). `everyCharacter := everyCharacter_of_row galoisLocalGlobalStrong_recParameter`, where `galoisLocalGlobalStrong_recParameter : UpperTheory.GalStar.Row0b recT := galoisRepresentations_of_thetaLift UpperTheory.TP.K.tLiftK` (a hypothesis-free theorem; the chain then enters the 141k-file `Development` library).

**Literature inputs.** Deep theorems are stated as Props/structures and then *proved* inside the development, e.g. `GlobalTheory.Published.LocalLanglandsGL` (a structure `Laws` with fields `bij`, `dim`, `one`, `eps`, `twist`, `central`, `dual`, `cusp`, `langlands`, `det`, `prod`, `supp` — the local Langlands correspondence for GL_n with ε-factor and Zelevinsky compatibilities), `GlobalTheory.Published.chebotarevDegreeOne'` (a 71-line genuine proof over Mathlib's `IsDedekindDomain`/`HeightOneSpectrum` machinery), `LitLoc`/`LitAut` structures bundling Brauer, base change, Howe duality, Artin reciprocity, Chebotarev, Casselman–Wallach, Harish-Chandra inputs, discharged by hypothesis-free theorems further down. Whether such theorems are genuinely proved at full strength or only for custom definitions that trivialise them cannot be decided by reading; **if the final theorem compiles with Mathlib and no axioms, the proof is valid regardless of how the intermediate notions are named**.

**Static scans (whole project).** `sorry` 0, `admit` 0, `sorryAx` 0, `axiom` 0, `opaque` 0, `unsafe` 0, `native_decide` 0, `ofReduceBool` 0, `implemented_by` 0, `@[extern` 0, `skipKernelTC` 0, `addDeclWithoutChecking` 0, `axiomDecl` 0; `addDecl` 2 (one file), `partial def` 2, `set_option` 88,139 (heartbeats), `elab` 4, `run_cmd` 5, `run_tac` 32, `macro` 87. Vacuity signals are low (`: Prop := True` 8, `:= trivial` 210 among 819k theorems).

**Metaprogramming review.** `Formalism/HermitianCurvature/HermitianCurvatureProofs/CutCptCopy.lean`: a `cpt_copy_thms` command that copies a dependency cone of declarations under new names with three constants substituted, re-adding each via `addDecl` (kernel-checked); a refactoring tool, sound. `Formalism/LocalToGlobal/NumberFieldFamilies/OwnStruct.lean`: a `kcopy` tactic repackaging a term through structure/forall eta and assigning the goal; the resulting declaration is kernel-checked. `…/HeckeNonvanishing/Imports.lean`: `kexactB` assigns an elaborated term to the goal (kernel-checked at declaration time). `BuildAid/D1–D5.lean`: only add names to the library-suggestions deny list. `EvalFrameOrd.lean`: a `positivity` extension. All `run_tac` uses are `revertAll; exact …`. **No kernel bypass was found.**

**Status: author-claimed; statically clean; not compiled.** The statement is correct, the Mathlib pin is upstream, the toolchain is an official release, and no trick visible to static analysis is present. What remains is exactly one check: build `Main` and print the axioms of `riemannHypothesis`. If that build succeeds with only `propext`, `Classical.choice`, `Quot.sound`, the claim is a kernel-checked proof of RH (modulo Lean kernel bugs). If it fails, the claim is void. Until then nothing from Engine A may enter a dependency graph with status better than author-claimed.

## 3. How to run the decisive check (for whoever has the hardware)

```
elan toolchain install leanprover/lean4:v4.33.1   # or let lake read lean-toolchain
cd lean && lake exe cache get                     # Mathlib oleans for rev 0df444a…
lake build Main                                   # the whole project: 17.5 M lines
echo 'import Main
#print axioms riemannHypothesis
#print axioms LFunction_eq_zero_re' > Check.lean && lake env lean Check.lean
```

Cost estimate: Mathlib from cache ≈ 5–6 GB; the project's own oleans for 175k modules are likely tens of GB; compile time at 100–300 lines/s per core is 16–48 core-hours, so hours on a 64-core machine, days on 4 cores. The pattern-only parts (`Formalism`, `GroundTheory`) can be built first as a cheap sanity check that the corpus compiles at all; 5,927 files import only Mathlib.

## 4. Reusability of Engine A's intermediate statements

Files whose names match the announced ingredients: `*Bessel*` 881, `*Seesaw*` 452, `*ThetaLift*` 472, `*Iwasawa*` 269, `*Rallis*` 89, `*Interlac*` 44, `*ChowlaSelberg*` 9, `*SiegelMass*` 8, `*Bost*` 3, `*Behrend*` 3 (and `Formalism/PeriodIntegrals/BesselPeriodGGP.lean`: archimedean GGP/Bessel data with explicit `InterlacingCondition` and `HalfIntegralDifference` predicates). The exact statements of "theta-lift multiplicity", "seesaw independence of the Hecke character", "integrality" and "slope bound" were **not extracted** in this pass; they are reachable only through the custom `GlobalTheory`/`Formalism` notions, and extracting them as stand-alone mathematical lemmas is a dedicated job (W4). Status: **author-claimed**, reusable only after compilation and after translation out of the project's private definitions.

## 5. Other sources (abstracts fetched 4 Dec 2026)

- **Lagarias–Rodgers, "Higher Correlations and the Alternative Hypothesis" (arXiv:1905.12123).** Defines AH as Conjecture 2.2: *"For all sufficiently large j, γ̃_{j+1} − γ̃_j = h_j + o(1), with h_j ∈ {1/2, 1, 3/2, 2, …}."* Main theorem: a deterministic sequence on ½ℤ with AH spacings whose correlation functions against all band-limited test functions (Rudnick–Sarnak class) agree with the sine process; Appendix B gives the AH gap law = ½-discrete sine process. Status: **published**.
- **Alpöge–Furman, "More than two thirds of the zeta zeros are simple and on the critical line" (arXiv:2608.13637).** Abstract: at least 2/3 of zeros (with multiplicity) simple and on the line, at least 5/6 distinct (previous records 5/12 and 0.6603); with the Montgomery–Taylor window 0.6725 and 0.8362; "Montgomery's 1973 deduction [made] unconditional: … replaced by a rank–trace inequality applied to a finite compression of Weil's Hermitian form, with Sylvester's law of inertia handling off-line pairs"; inputs from Aryan and from Baluyot–Goldston–Suriajaya–Turnage-Butterbaugh; extends to primitive Dirichlet L-functions; "formally verified in Lean 4". Status: **published, formally verified per authors**. Note for SPECTRA: this is a *positivity* tool; positivity yields lower bounds on form factors (Goldston–Gonek–Özlük–Snyder type), never the upper bound that AH-exclusion needs (see `FABLE_ROUND1.md` §4).
- **Inoue, "Small gaps between consecutive zeros of the Riemann zeta-function" (arXiv:2604.05733).** Resonance-correlation method (Montgomery pair correlation + Montgomery–Odlyzko); μ < 0.50895 under RH. Status: **published**.
- **OpenAI quasi-RH (7/8 and 11/12), PrimeGaps186, two-point Chowla:** **not audited here**.

## 6. Our own prior results used below (all in this repository)

ACUE/AH facts: Montgomery band + half-lattice support ⇒ the full AH pair correlation and q_0 = 1 (`GUE_VS_AH_TRANSFER.md`, Prop. 4) — **proved**; depth separation N²D ≥ π²/8 (AH) vs N^{−8/3} (CUE) — **proved**; impostor fibre dimensions 0,0,2,10,80,403,1804,7295 (N = 3..10) — **exact**; three-point rigidity exact for N ≤ 8 and certified to fail at N = 9, 10 — **exact**; N = 11 transfer pairs with equal gap laws and different survival — **certified** (Astra, replayed). New in this round: `AH_BRAGG.md` (Props. 1–2) and the protected discrete derivative moments (`FABLE_ROUND1.md`, Theorem T2).

## 7. Update (4 December 2026, later the same day)

**Verification status of the Alpöge–Claude proof, as publicly reported.** A web search returns: a joint statement of the Lean FRO and the Mathlib Initiative dated 21 November 2026 certifying the statement and the proof of the classical Riemann Hypothesis after checks by members of both communities; Michael Rubinstein's page at Waterloo (https://www.math.uwaterloo.ca/~mrubinst/alpoge_claude_grh/) with a 265-page working guide, an outline of a shortened proof (v1.5 of 27 November, later v1.5.7), and a record of a check of the Lean proof on Waterloo servers; a much shorter Lean proof of the same five theorems posted on 25 November by Luke Sernau and colleagues; coverage in Scientific American and Nature. The user's handoff document additionally cites two sets of check records by Andrew Sutherland at MIT. **None of these pages was read directly here** (the hosts are outside this session's network allowlist, and attaching the repository `lsernau/grh-lean` was refused by the sandbox), and I still have not compiled anything myself. Status: *machine-checked per third-party public reports; statically clean per my own audit (§2)*. If the proof stands, every "under RH/GRH" statement in this folder becomes unconditional.

**Mathematical content of the short proof**, as summarised on pages 15–18 of the handoff document (from Rubinstein's outline, not read here): a one-sided bound for a smoothed, centred prime sum is derived from three inputs — (A) upper bounds for the Fock-norm lengths of high derivatives of normalised theta functions on CM lattices, (B) enough independent directions, (C) an arithmetic covolume lower bound — compared through D(h − 3E) ≤ n(h − m·rem + E) + 2δ; the common main term h cancels and the number m of iterated lifts is optimised at about √x because denominators cost m². My reading of this as "Stepanov over ℤ with multiplicity simulated by theta lifts" is in `ARITHMETIC_VOLUME_AND_AH.md` §1.

**Papers read for the concept-first pass.** Keating–Rudnick, arXiv:1204.0708 (Theorem 2.1 and eqs. (4.25)–(4.31): exact identity between the short-interval variance of Λ in F_q[t] and the family form factor in the plateau regime n > N = n−h−2; Katz equidistribution in PU(N)). Sawin–Shusterman, arXiv:1808.04001 (Theorems 1.1, 1.3, 1.7, 1.9, Proposition 4.3: Chowla with power saving |M_d|^{1−β/p}, shifts as large as a fixed power of X, for q large in terms of p). The preprint "The Selberg integral at polynomial lengths and pair correlation beyond one" cited in the user's material could not be found by search; unverified.
