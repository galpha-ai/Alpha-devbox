# AH ⇒ Bragg: the exact lemma, its quantifiers, and the regression tests

*Project SPECTRA, workstream W1 (Fable, adversarial reviewer). 4 December 2026. Checker: `overnight/fable/scripts/ah_bragg_check.py` (log alongside).*

**Summary.** Gate G0 passes. Under the Lagarias–Rodgers formulation of the Alternative Hypothesis, Montgomery's form factor is asymptotically 2-periodic against every fixed test function (unconditionally), and under RH the band functional of the proposal converges to 1 + ∫φ(α)|α − 2| dα, which is ≥ 1. The atom cannot be dodged by phase modulation: the single Fourier mode F_T(2) can be killed (Bessel-zero clocks) while the band mass stays 1, so AH-exclusion must be stated for a band, never for one frequency. The AH-exclusion criterion is therefore: any T-uniform bound sup_{|α−2|<δ} F_T(α) ≤ C with 2δC < 1. Since F_T ≤ F_T(0) ≍ log T trivially, the saving needed is a *logarithm*, not a power.

## 1. Normalisations and the hypothesis

Zeros T < γ ≤ 2T, N_T = N(2T) − N(T), w(u) = 4/(4 + u²), and

  F_T(α) = (1/N_T) Σ_{T<γ,γ'≤2T} w(γ − γ') T^{iα(γ−γ')}.

Normalised difference ũ = (γ − γ') (log T)/2π, so T^{iα(γ−γ')} = e^{2πiαũ}. For φ ∈ C_c^∞(ℝ) write φ̌(x) = ∫ φ(α) e^{2πiαx} dα. Then

  B_T(φ) := ∫ φ(α) F_T(α) dα = (1/N_T) Σ_{γ,γ'} w(γ − γ') φ̌(ũ).            (1)

For φ supported in (2 − δ, 2 + δ) put ψ(β) = φ(2 + β); then φ̌(x) = e^{4πix} ψ̌(x).

**AH, as defined by Lagarias–Rodgers** (arXiv:1905.12123, Conjecture 2.2, quoted from the paper): *"For all sufficiently large j, γ̃_{j+1} − γ̃_j = h_j + o(1), with h_j an element of the set {1/2, 1, 3/2, 2, …} for all j."* Here γ̃_j are the rescaled ordinates with mean spacing 1. Two consequences we use: (i) all gaps beyond some height are ≥ 1/2 − o(1), so at most 2R + 2 zeros lie within normalised distance R of any zero (no clustering, no multiple zeros); (ii) if γ, γ' are within normalised distance R they are separated by at most 2R + 2 gaps, hence dist(ũ, ½ℤ) ≤ (2R + 2)·o(1).

(The weaker "almost all gaps" formulation needs an extra clustering input; see §4(iii).)

## 2. Proposition 1 (AH ⇒ approximate 2-periodicity; unconditional)

*Assume AH (LR form). Then for every ψ ∈ C_c^∞(ℝ),*

  ∫ ψ(β) F_T(2 + β) dβ − ∫ ψ(β) F_T(β) dβ → 0  (T → ∞).

*Proof.* By (1) the difference is (1/N_T) Σ w(γ−γ') ψ̌(ũ) (e^{4πiũ} − 1). Fix R. Pairs with |ũ| ≤ R: by (ii), |e^{4πiũ} − 1| ≤ 4π·dist(2ũ, ℤ) ≤ 4π(2R+2)·o(1) → 0, uniformly over the ≤ (2R+2)N_T such pairs (the finitely many zeros below the LR threshold contribute o(1)). Pairs with |ũ| > R: by (i) there are at most 4 per unit shell per zero, so their contribution is ≤ 8 Σ_{j≥R} sup_{j≤|x|≤j+1} |ψ̌(x)| → 0 as R → ∞, uniformly in T (ψ̌ ∈ 𝒮). ∎

## 3. Proposition 2 (RH + AH ⇒ the exact band limit)

*Assume RH and AH. Let φ ≥ 0 be smooth, supported in (1, 3), with φ(2) = 1. Then*

  lim_{T→∞} B_T(φ) = 1 + ∫ φ(α) |α − 2| dα.

*Proof.* By Proposition 1, B_T(φ) = ∫ ψ(β) F_T(β) dβ + o(1) with supp ψ ⊂ (−1, 1). Montgomery's theorem (RH): F_T(β) = (1 + o(1)) T^{−2|β|} log T + |β| + o(1) uniformly for |β| ≤ 1, so ∫ ψ F_T → ψ(0) + ∫ ψ(β)|β| dβ = 1 + ∫ φ(α)|α − 2| dα. ∎

**Corollary 3.**
(a) liminf_T B_T(φ) ≥ 1 for every admissible φ (the lower bound the proposal asked to be proved rather than assumed). The GUE prediction is ∫ φ.
(b) For every δ ∈ (0, 1): lim_T ∫_{2−δ}^{2+δ} F_T(α) dα = 1 + δ² under AH + RH; so the band average of F_T near 2 is 1/(2δ) + δ/2, unbounded as δ → 0.
(c) **AH-exclusion criterion (RH).** AH is false as soon as, for some δ ∈ (0,1), limsup_T ∫_{2−δ}^{2+δ} F_T(α) dα < 1, in particular as soon as sup_{|α−2|<δ} F_T(α) ≤ C for all large T with 2δC < 1. Equivalently: *bounded form factor on any fixed band around α = 2 refutes AH.*
(d) The trivial bound F_T(α) ≤ F_T(0) = 1 + (1 + o(1)) log T (positivity, w positive-definite) gives B_T(φ) ≤ (∫φ)(1 + log T); the saving required by (c) is a factor ≍ δ log T, a logarithm, not a power of T.
(e) The same argument gives atoms of mass 1 at every even integer α = 2j (replace ψ(β) = φ(2j + β); the pair phases e^{2πi·2jũ} = 1 on ½ℤ). α = 2 is the cheapest to attack on the prime side.
(f) Under AH + RH all zeros beyond some height are simple (part of the LR definition). Under the weaker "almost all gaps" AH, Montgomery's theorem still forces the diagonal mass q_0 = 1, i.e. almost all zeros simple, and the full pair correlation q_k = ½ (k even ≠ 0), ½ − 2/(π²k²) (k odd): the 2-periodic extension of δ_0 + |α| from (−1,1) has these Fourier coefficients (this is Proposition 4 of `GUE_VS_AH_TRANSFER.md`).

## 4. CE1: what can and cannot evade the lemma

(i) **Single mode vs band.** F_T(2) = (1/N_T)|Σ_γ w^{1/2}-type T^{2iγ}|² is a one-point coherent sum. A half-lattice with a slowly varying phase x_j = s_j/2 + A sin(ωs_j) and 4πA = 2.4048… (first zero of J_0) has Σ_j e^{4πix_j} ≈ N J_0(4πA) = 0, so F_T(2) → 0, while all its gaps are within ≈ Aω of ½ℤ. The band functional does not care: for pairs at bounded distance the modulation phase difference is ≈ Aω·(s_j − s_k) → 0, and the mass sits in sidebands at 2 ± nω/2π inside the band. **Any AH-exclusion statement must be a band statement.** The proposal's warning is correct and sharp.

(ii) **Fixed-size deviations.** If gaps are only within a fixed ε₀ > 0 of ½ℤ (not → 0), the pairs within R have phase errors ≤ 4π(2R+2)ε₀ and the band mass degrades to 1 − O(Rε₀) − tail(R); optimising R gives a lower bound 1 − O(ε₀^{1/2}) for Gaussian-type ψ̌. So the lemma is robust: the atom disappears only when the gap deviations are of order one, which is "not AH".

(iii) **Weak AH (almost all gaps).** With exceptional gaps of density o(1) and no a priori control of clustering, pairs straddling a bad gap must be shown to carry o(1) mass. Under RH this follows from Rudnick–Sarnak: the local counts M_R(n) = #{γ' : |ũ| ≤ R} satisfy Σ_n M_R(n)^4 ≪_R N_T (majorise the indicator by a band-limited function with Fourier support in (−½, ½) and use the 5-level correlation with total support < 2), and then Σ_{bad n} M_R(n)² ≤ (#bad)^{1/2}(Σ M_R^4)^{1/2} = o(N_T). The LR form needs none of this.

(iv) **Nonuniform windows / triangular arrays.** Proposition 1 is proved window by window; any window [T, 2T] (or [0, T]) works because the argument is a bounded-range pair count. Triangular arrays whose gap deviations do not tend to zero uniformly in the window are excluded by (ii).

## 5. Regression tests (`ah_bragg_check.py`, N = 4000, bump δ = 0.1, ∫φ = 0.1207)

| configuration | band mass B_N(φ) | single mode F_N(2) | max gap deviation from ½ℤ |
|---|---|---|---|
| clock (all gaps 1) | 1.0000 | 4000 = N | 0 |
| random half occupation of ½ℤ | 1.0606 | 4000 = N | 0 |
| Bessel-zero modulated, ν = 3 cycles | 1.0604 | 0.06 | 0.005 |
| ν = 10 | 1.0586 | 0.27 | 0.016 |
| ν = 30 | 1.0440 | 0.02 | 0.046 |
| ν = 100 (ν/N = δ/4) | 0.8539 | 0.60 | 0.13 |
| ν = 400 | 0.0571 | 0.85 | 0.25 (AH violated) |
| ν = 1200 | 0.0591 | 0.43 | 0.25 (AH violated) |
| CUE samples (N = 200) | 0.149, 0.104 | 1.13, 0.11 | — |

Exact finite-N statement for ACUE (enumeration, N = 5..8): E|p_{2N+m}|² = E|p_m|² to 10⁻¹³ (2-periodicity by aliasing), E|p_{2N}|²/N² = 1 (atom of mass exactly 1), and E B_N(φ) = 1 + Σ_{m≠0} φ(2 + m/N) E|p_m|²/N² exactly (= 1.000000 when δN < 1; the continuum value 1 + ∫φ|α−2| = 1.0040 for this φ).

## 6. Status for the DAG

- AH(LR) ⇒ 2-periodicity of F_T against test functions: **PROVED** (unconditional).
- AH(LR) + RH ⇒ lim B_T(φ) = 1 + ∫φ|α−2|: **PROVED**.
- "F_T(2) = o(log T) refutes AH": **FALSE** (Bessel-zero clocks).
- "bounded band average of F_T near 2 refutes AH" (RH): **PROVED** (Cor. 3(c)).
- Weak-AH version: **PROVED under RH** via Rudnick–Sarnak majorants (sketch in §4(iii)); unconditional clustering control: OPEN.
