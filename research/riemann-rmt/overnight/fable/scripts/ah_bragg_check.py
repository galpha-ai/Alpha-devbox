"""Exact / numerical checker for the AH-to-Bragg lemma (Project SPECTRA, workstream W1, Fable).

Finite model: N points x_j in [0,N) on a circle of circumference N (mean spacing 1).  Grid form factor
   F_N(k/N) = |sum_j exp(2 pi i (k/N) x_j)|^2 / N,   k in Z,
band functional for a fixed smooth bump phi >= 0 with phi(2) = 1 and support (2-delta, 2+delta):
   B_N(phi) = (1/N) sum_k phi(k/N) F_N(k/N)        (Riemann sum of int phi F over the grid alpha = k/N),
single-mode power  S_N = F_N(2) = |sum_j exp(4 pi i x_j)|^2 / N.
For ACUE(N) (points on the half-lattice s/2, s in Z/2N) the grid Fourier modes are the power sums p_k, so
F_N(2 + m/N) = |p_m|^2/N exactly (aliasing), E_ACUE F_N(2) = N (atom of mass 1), E_ACUE B_N -> 1 + int phi(a)|a-2| da.
Regression tests (proposal section 4, CE1):
  (a) exact half-lattice configurations (clock and random half occupation);
  (b) sinusoidally phase-modulated half-lattice x = s/2 + A sin(2 pi nu s/(2N)) with 4 pi A = first zero of J_0,
      which kills the SINGLE Fourier mode but keeps the band mass as long as nu = o(N) (gaps still -> half-integers);
  (c) the same with nu proportional to N (gap deviations of order 1: AH violated), where the band mass is lost;
  (d) CUE samples (no atom: band mass ~ int phi).
Also checks exactly, by enumeration of ACUE(N) for small N, that E|p_{2N+m}|^2 = E|p_m|^2 (2-periodicity) and the
value of E_ACUE B_N against the formula 1 + sum_{m != 0} phi(2+m/N) E|p_m|^2 / N^2."""
import itertools, sys, numpy as np
J0_FIRST_ZERO = 2.404825557695773  # first positive zero of J_0 (scipy.special.jn_zeros(0,1)[0])

def bump(a, centre=2.0, delta=0.1):
    t = (a - centre) / delta
    return np.where(np.abs(t) < 1, np.exp(1 - 1/np.maximum(1 - t*t, 1e-300)), 0.0)

def band_stats(x, N, delta=0.1):
    ms = np.arange(-int(delta*N) - 1, int(delta*N) + 2)
    ks = 2*N + ms
    F = np.abs(np.exp(2j*np.pi*np.outer(ks/N, x)).sum(axis=1))**2 / N
    B = (bump(ks/N, 2.0, delta) * F).sum() / N
    S = np.abs(np.exp(4j*np.pi*x).sum())**2 / N
    return B, S

rng = np.random.default_rng(7)
A = J0_FIRST_ZERO / (4*np.pi)          # 4 pi A = 2.4048...: J_0(4 pi A) = 0
delta = 0.1
grid = np.linspace(1.5, 2.5, 200001)
print(f"bump delta = {delta}, int phi = {bump(grid).mean():.5f}, A (Bessel-zero amplitude) = {A:.5f}")
print("--- (a)-(d) regression tests, N = 4000 ---")
N = 4000
clock = np.arange(N, dtype=float)                                    # gaps 1 (ACUE's clock)
occ = np.sort(rng.choice(2*N, N, replace=False)); half = occ / 2.0   # random half occupation of the half-lattice
for name, x in (("clock", clock), ("random half-lattice", half)):
    B, S = band_stats(x, N, delta); print(f"   {name:28s} band mass {B:8.4f}   single-mode F_N(2) {S:10.2f}   (N = {N})")
for nu in (3, 10, 30, 100, 400, 1200):
    x = half + A*np.sin(2*np.pi*nu*occ/(2*N))
    gapdev = np.abs(((np.diff(np.concatenate([x, [x[0]+N]]))*2 + 0.5) % 1) - 0.5).max() / 2
    B, S = band_stats(x, N, delta)
    print(f"   modulated nu={nu:5d} (nu/N={nu/N:.3f})      band mass {B:8.4f}   single-mode F_N(2) {S:10.2f}   max gap deviation from (1/2)Z {gapdev:.4f}")
for trial in range(2):
    M = 200
    Q, R = np.linalg.qr((rng.standard_normal((M, M)) + 1j*rng.standard_normal((M, M)))/np.sqrt(2)); Q = Q*(np.diag(R)/np.abs(np.diag(R)))
    th = np.sort(np.angle(np.linalg.eigvals(Q)) % (2*np.pi)); x = th*M/(2*np.pi)
    B, S = band_stats(x, M, delta); print(f"   CUE sample N={M}                 band mass {B:8.4f}   single-mode F_N(2) {S:10.2f}")
print("--- exact ACUE(N) check of 2-periodicity and of the band formula ---")
for N in [int(a) for a in sys.argv[1:]] or [5, 6, 7, 8]:
    M = 2*N; zeta = np.exp(1j*np.pi/N)
    tab = np.abs(zeta**np.arange(M)[:,None] - zeta**np.arange(M)[None,:])**2
    Ep = np.zeros(3*N+1); Z = 0.0; EB = 0.0
    ms = np.arange(-int(delta*N)-1, int(delta*N)+2)
    for S in itertools.combinations(range(M), N):
        S = list(S); w = np.prod(tab[np.ix_(S,S)][np.triu_indices(N,1)]); Z += w
        s = np.array(S); pk = np.array([abs(np.sum(zeta**(k*s)))**2 for k in range(3*N+1)])
        Ep += w*pk
        EB += w*np.sum(bump((2*N+ms)/N, 2.0, delta)*pk[2*N+ms])/N**2
    Ep /= Z; EB /= Z
    per = max(abs(Ep[2*N+m] - Ep[abs(m)]) for m in range(-N, N+1))
    formula = 1 + sum(bump(2+m/N, 2.0, delta)*Ep[abs(m)]/N**2 for m in ms if m != 0)
    print(f"   N={N}: max_m |E|p_(2N+m)|^2 - E|p_m|^2| = {per:.1e};  E|p_2N|^2/N^2 = {Ep[2*N]/N**2:.6f};  E B_N = {EB:.6f}  vs 1 + sum phi E|p_m|^2/N^2 = {formula:.6f};  continuum 1 + int phi|a-2| = {1 + (bump(grid)*np.abs(grid-2)).mean():.6f}")
