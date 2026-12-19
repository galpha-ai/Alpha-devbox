"""A finite arithmetic world where "variance of primes in short intervals" IS "the form factor beyond the band".

F_q[t], monic polynomials of degree n, short interval I(A;h) = {f : deg(f - A) <= h} of size H = q^(h+1).
Keating-Rudnick (arXiv:1204.0708, eq. (4.25)-(4.28) and Thm 2.1): the variance of nu(A;h) = sum_{f in I} Lambda(f) is
   Var/H = (1 - 1/q) * < |tr Theta_chi^n|^2 >  + small,   chi even primitive mod T^(n-h),  Theta_chi in U(N),  N = n-h-2,
and since n > N always, this is the form factor at alpha = n/N > 1: the plateau regime, exactly where CUE and ACUE
differ.  Katz: as q -> infinity the Theta_chi equidistribute in PU(N), so Var/H -> min(n, N) = N (the Goldston-Montgomery
law h log(x/h)).  The half-lattice (ACUE) alternative would give the fold-back 2N - n for N < n < 2N and a Bragg value N^2
at n = 2N (interval length ~ sqrt(x)); for the Moebius function it would give variance 0 for N < n < 2N.
This script computes the exact variances at FIXED small q by brute force (sieve over all monic polynomials)."""
import sys, numpy as np

def digits(q, e):
    """(q^e, e+1) array: row = coefficients (t^0..t^e) of the monic polynomial of degree e with that index"""
    idx = np.arange(q**e, dtype=np.int64)
    D = np.empty((q**e, e+1), dtype=np.int32)
    for i in range(e):
        D[:, i] = (idx // q**i) % q
    D[:, e] = 1
    return D

def mult_all(q, g, D):
    """indices of g*m for all monic m (rows of D); g = coefficient list (t^0..t^d), monic"""
    d = len(g) - 1; e = D.shape[1] - 1
    C = np.zeros((D.shape[0], d+e+1), dtype=np.int32)
    for i, gi in enumerate(g):
        if gi: C[:, i:i+e+1] += gi*D
    C %= q
    return C[:, :d+e].astype(np.int64) @ (q**np.arange(d+e, dtype=np.int64))

def coeffs(q, idx, d):
    return [(idx // q**i) % q for i in range(d)] + [1]

def polymul(q, a, b):
    return list(np.convolve(a, b) % q)

def run(q, n):
    Dcache = {}
    def Dm(e):
        if e not in Dcache: Dcache[e] = digits(q, e)
        return Dcache[e]
    irr = {}                                             # degree -> list of coefficient lists
    for d in range(1, n//2 + 1):
        comp = np.zeros(q**d, dtype=bool)
        for a in range(1, d//2 + 1):
            for P in irr[a]:
                comp[mult_all(q, P, Dm(d-a))] = True
        irr[d] = [coeffs(q, int(i), d) for i in np.flatnonzero(~comp)]
    Om = np.zeros(q**n, dtype=np.int16); dg = np.zeros(q**n, dtype=np.int16); nsq = np.zeros(q**n, dtype=bool)
    Lam = np.zeros(q**n, dtype=np.float64)
    for a in range(1, n//2 + 1):
        for P in irr[a]:
            g = [1]
            for j in range(1, n//a + 1):
                g = polymul(q, g, P)
                f = mult_all(q, g, Dm(n - a*j))
                Om[f] += 1; dg[f] += a
                if j >= 2: nsq[f] = True
                if a*j == n and not (a == 1 and P[0] == 0):      # f = P^j exactly; exclude T^n as in Keating-Rudnick
                    Lam[f] = a
    Lam[dg == 0] = n                                     # no factor of degree <= n/2: irreducible
    Om[dg < n] += 1                                      # exactly one prime factor of degree > n/2
    mu = np.where(nsq, 0, 1 - 2*(Om % 2)).astype(np.float64)
    n_irr = int((dg == 0).sum())
    print(f"q={q} n={n}: {q**n} monic polynomials, {n_irr} irreducible (exact count check: sum Lambda = {Lam.sum():.0f} vs q^n-1 = {q**n-1}),"
          f" squarefree density {np.count_nonzero(mu)/q**n:.5f} (1-1/q = {1-1/q:.5f})")
    print("    h   N=n-h-2  alpha=n/N |  Var(Lambda)/H   CUE: N    half-lattice: fold-back/Bragg |  Var(mu)/H   diag 1-1/q   half-lattice")
    for h in range(0, n-3):
        H = q**(h+1); N = n - h - 2
        vL = Lam.reshape(-1, H).sum(axis=1).var() / H
        vM = mu.reshape(-1, H).sum(axis=1).var() / H
        r = n % (2*N)
        acue = N*N if r == 0 else N - abs(r - N)
        gA = 1 if r <= N else 0
        print(f"   {h:2d}    {N:3d}     {n/N:6.3f}  |  {vL:10.4f}     {N:4d}        {acue:6d}                  |  {vM:8.4f}     {1-1/q:.4f}       {gA}")

for arg in sys.argv[1:] or ["3,12", "5,8", "7,7"]:
    q, n = (int(x) for x in arg.split(","))
    run(q, n)
