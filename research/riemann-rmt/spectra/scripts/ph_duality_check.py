"""Particle-hole duality of ACUE and what it does to moments, ratios and the Moebius-type coefficients.
Exact enumeration of ACUE(N) (N-subsets C of the 2N-th roots of unity, weight |Delta(C)|^2).

Claims checked (all are exact identities; proofs in ARITHMETIC_VOLUME_AND_AH.md):
 (a) |Delta(C)| = |Delta(C^c)|                       (ACUE is invariant under C -> complement: half filling)
 (b) Lambda_C(z) * Lambda_{C^c}(z) = z^{2N} - 1      (so 1/Lambda_C = Lambda_{C^c} / (z^{2N}-1))
 (c) BOX THEOREM: E_ACUE |Lambda_C(z)|^{2k} = E_CUE |Lambda(z)|^{2k} for EVERY complex z and every k <= N
     (Cauchy-Binet + alias-free DFT: the symbol |z - l|^{2k} has degree k, matrix size N, grid 2N), and fails at k = N+1.
 (d) coefficients h_j of 1/prod(1 - l w) ("Moebius coefficients"): for EVERY half-lattice configuration
     h_j = 0 whenever N < (j mod 2N) < 2N, and E_ACUE |h_j|^2 = 1 for (j mod 2N) in [0, N].   CUE: E|h_j|^2 = 1 for all j.
 (e) negative second moment: E_ACUE |Lambda_C(z)|^{-2} = (sum_{j<=N} |z|^{2j}) / |z^{2N}-1|^2 ;
     CUE: E |det(1 - U/z)|^{-2} = 1/(1-|z|^{-2}) (|z|>1); after averaging the angle of z the ratio ACUE/CUE is
     r^{N-1}(r^{N+1}-1)/(r^{2N}-1), r=|z|^2, which tends to e^{2d}/(1+e^{2d}) for |z| = e^{d/N}  (-> 1/2 as d -> 0).
 (f) discrete negative moment: E_ACUE sum_n |Lambda'(l_n)|^{-2} = (N+1)/(2N)   (CUE: exactly 1; Gonek-Hejhal analogue)
 (g) particle-hole symmetry of local patterns and vanishing of the connected 3-point function of consecutive sites."""
import itertools, sys, numpy as np
from math import lgamma, exp

def cue_moment_toeplitz(N, z, k, M=4096):
    th = 2*np.pi*np.arange(M)/M
    f = np.abs(z - np.exp(1j*th))**(2*k)
    fh = np.fft.fft(f)/M                      # fh[m] = (1/2pi) int f e^{-im th}
    idx = (np.arange(N)[:, None] - np.arange(N)[None, :]) % M
    return np.linalg.det(fh[idx]).real

rng = np.random.default_rng(3)
for N in [int(a) for a in sys.argv[1:]] or [4, 5, 6, 7, 8]:
    M2 = 2*N
    lam = np.exp(1j*np.pi*np.arange(M2)/N)
    S = np.array(list(itertools.combinations(range(M2), N)), dtype=np.int16)
    ns = len(S)
    tab = np.abs(lam[:, None] - lam[None, :])**2
    w = np.ones(ns)
    for i in range(N):
        for j in range(i+1, N): w *= tab[S[:, i], S[:, j]]
    occ = np.zeros((ns, M2), dtype=bool); occ[np.arange(ns)[:, None], S] = True
    # complement index
    Sc = np.array([np.flatnonzero(~o) for o in occ], dtype=np.int16)
    wc = np.ones(ns)
    for i in range(N):
        for j in range(i+1, N): wc *= tab[Sc[:, i], Sc[:, j]]
    P = w/w.sum()
    print(f"N={N}: {ns} configurations")
    print(f"  (a) max |Delta(C)|^2/|Delta(C^c)|^2 - 1 = {np.abs(w/wc - 1).max():.1e}")
    zt = 0.7*np.exp(0.9j)
    LC = np.prod(zt - lam[S], axis=1); LCc = np.prod(zt - lam[Sc], axis=1)
    print(f"  (b) max |Lambda_C Lambda_Cc - (z^2N - 1)| = {np.abs(LC*LCc - (zt**M2 - 1)).max():.1e}")
    # (c) box theorem at three points: on the circle (generic angle), inside, outside
    for z in (np.exp(0.37j), 0.8*np.exp(1.1j), 1.25*np.exp(-0.6j)):
        out = []
        for k in (1, 2, N-1, N, N+1):
            a = float(P @ np.abs(np.prod(z - lam[S], axis=1))**(2*k)); c = cue_moment_toeplitz(N, z, k)
            out.append(f"k={k}: {abs(a-c)/c:.1e}")
        print(f"  (c) |z|={abs(z):.2f}: rel.diff ACUE vs CUE of E|Lambda(z)|^(2k):  " + "   ".join(out))
    # (d) Moebius coefficients h_j, j = 0..4N, vectorised recurrence from the e_i
    E = np.zeros((ns, N+1), dtype=complex); E[:, 0] = 1
    for i in range(N):
        E[:, 1:] = E[:, 1:] + E[:, :-1]*lam[S[:, i]][:, None]      # multiply by (1 + lam w)
    J = 4*N
    H = np.zeros((ns, J+1), dtype=complex); H[:, 0] = 1
    for j in range(1, J+1):
        acc = np.zeros(ns, dtype=complex)
        for i in range(1, min(j, N)+1): acc += (-1)**(i-1)*E[:, i]*H[:, j-i]
        H[:, j] = acc
    gap = [j for j in range(J+1) if N < (j % M2) < M2]; band = [j for j in range(J+1) if (j % M2) <= N]
    Eh = P @ np.abs(H)**2
    print(f"  (d) max over ALL configurations and gap indices j (N < j mod 2N < 2N) of |h_j| = {np.abs(H[:, gap]).max():.1e};"
          f"  max |E|h_j|^2 - 1| over band indices = {np.abs(Eh[band] - 1).max():.1e}")
    # (e) negative second moment
    for d in (0.25, 1.0):
        r = np.exp(2*d/N); zz = np.exp(d/N)*np.exp(0.123j)
        a = float(P @ np.abs(np.prod(zz - lam[S], axis=1))**(-2.0))
        form = sum(abs(zz)**(2*j) for j in range(N+1))/abs(zz**M2 - 1)**2
        ratio = r**(N-1)*(r**(N+1) - 1)/(r**(2*N) - 1)
        print(f"  (e) d={d}: E_ACUE|Lambda(z)|^-2 = {a:.8f}  formula {form:.8f};  angle-averaged ACUE/CUE ratio {ratio:.4f}  (N->inf: {np.exp(2*d)/(1+np.exp(2*d)):.4f})")
    # (f) discrete negative moment
    T = tab[S[:, :, None], S[:, None, :]].copy()
    T[:, np.arange(N), np.arange(N)] = 1.0
    dm = np.sum(1.0/np.prod(T, axis=2), axis=1)             # sum_n |Lambda'(l_n)|^{-2}
    print(f"  (f) E_ACUE sum_n |Lambda'(l_n)|^-2 = {float(P@dm):.10f}   (N+1)/(2N) = {(N+1)/(2*N):.10f}   [CUE: exactly 1]")
    # (g) particle-hole symmetry of patterns, connected 3-point function
    worst = 0.0
    for width in (3, 4, 5):
        for pat in itertools.product([0, 1], repeat=width):
            p1 = float(P @ np.all(occ[:, :width] == np.array(pat, bool), axis=1))
            p2 = float(P @ np.all(occ[:, :width] == ~np.array(pat, bool), axis=1))
            worst = max(worst, abs(p1 - p2))
    k3 = float(P @ np.prod(occ[:, :3] - 0.5, axis=1))
    print(f"  (g) max |P(pattern) - P(complement pattern)| (widths 3-5) = {worst:.1e};  connected 3-point of sites 0,1,2 = {k3:.1e}")
