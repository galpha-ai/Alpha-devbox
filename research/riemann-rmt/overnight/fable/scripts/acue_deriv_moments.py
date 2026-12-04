"""Discrete moments of the derivative of the characteristic polynomial at eigenvalues, ACUE vs CUE.
Theorem (SPECTRA, Fable round 1): for 1 <= k <= N,
   E_ACUE sum_n |Lambda'(l_n)|^{2k} = E_CUE sum_n |Lambda'(l_n)|^{2k} = D_{N-1}(|1-e^{it}|^{2k+2})
                                   = prod_{j=0}^{N-2} Gamma(j+1) Gamma(j+2k+3) / Gamma(j+k+2)^2.
Proof: |Delta(C)|^2 prod_{m!=n}|l_n-l_m|^{2k} = |Delta(C\\n)|^2 prod_{l in C\\n}|l_n-l|^{2k+2}; Cauchy-Binet turns the sum
over (N-1)-subsets of the remaining 2N-1 grid points into the determinant of the (N-1)x(N-1) Toeplitz matrix of the
discrete Fourier coefficients of w(l) = |1-l|^{2k+2}, a trigonometric polynomial of degree k+1, which equals 2N times
the continuous Toeplitz matrix because (N-2)+(k+1) < 2N (no aliasing on the 2N-point grid); the same determinant gives
the CUE value (Heine/Selberg).  Checked by exact enumeration of ACUE and by CUE Monte Carlo."""
import itertools, sys, numpy as np
from math import lgamma, exp
def formula(N, k):
    return exp(sum(lgamma(j+1) + lgamma(j+2*k+3) - 2*lgamma(j+k+2) for j in range(N-1)))
def acue_exact(N, k):
    M = 2*N; z = np.exp(1j*np.pi*np.arange(M)/N)
    tab = np.abs(z[:, None] - z[None, :])**2
    num = 0.0; Z = 0.0
    for S in itertools.combinations(range(M), N):
        S = list(S); sub = tab[np.ix_(S, S)]
        w = np.prod(sub[np.triu_indices(N, 1)]); Z += w
        np.fill_diagonal(sub, 1.0)
        num += w * np.sum(np.prod(sub, axis=1)**k)
    return num / Z
def cue_mc(N, k, samples, rng):
    acc = 0.0
    for _ in range(samples):
        A = (rng.standard_normal((N, N)) + 1j*rng.standard_normal((N, N)))/np.sqrt(2)
        Q, R = np.linalg.qr(A); Q = Q * (np.diag(R)/np.abs(np.diag(R)))
        lam = np.linalg.eigvals(Q)
        d = np.abs(lam[:, None] - lam[None, :])**2; np.fill_diagonal(d, 1.0)
        acc += np.sum(np.prod(d, axis=1)**k)
    return acc / samples
rng = np.random.default_rng(1)
for N in [int(a) for a in sys.argv[1:]] or [3, 4, 5, 6, 7, 8]:
    for k in (1, 2):
        f = formula(N, k); a = acue_exact(N, k)
        c = cue_mc(N, k, 20000, rng) if k == 1 else float('nan')
        print(f"N={N} k={k}: formula {f:.6f}   ACUE exact {a:.6f}   rel.diff {abs(a-f)/f:.1e}" + (f"   CUE MC {c:.4f} (rel.err ~{2/np.sqrt(20000):.0e})" if k == 1 else ""), flush=True)
