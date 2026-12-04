"""What the Alternative Hypothesis would demand of the ordinary primes and of the Moebius function.
Variance over x in [X0, X0+W] of  psi(x+h)-psi(x)-h  and of  M(x+h)-M(x),  for h = x^theta.
 Goldston-Montgomery / GUE:   Var_Lambda = h (log(x/h) + A),  A = 1 - gamma - log 2pi = -1.4152   (0 < theta < 1)
 half-lattice (AH) reading:   Var_Lambda = h (log(x/h^2) + O(1)) for theta < 1/2 (fold-back 2 - alpha), ~ h log^2 x at h ~ sqrt x
 Good-Churchhouse / GUE:      Var_mu = (6/pi^2) h ;   half-lattice (AH) reading: o(h) for 0 < theta < 1/2.
Finite-x numerics cannot refute an asymptotic hypothesis; the table only shows what AH would have to undo."""
import numpy as np, sys
X0 = int(float(sys.argv[1])) if len(sys.argv) > 1 else 10**8
W = int(float(sys.argv[2])) if len(sys.argv) > 2 else 3*10**7
hs = [10, 30, 100, 300, 1000, 3000, 10000, 30000]
L = W + max(hs) + 1
top = X0 + L
r = int(top**0.5) + 2
sv = np.ones(r+1, dtype=bool); sv[:2] = False
for p in range(2, int(r**0.5)+1):
    if sv[p]: sv[p*p::p] = False
primes = np.flatnonzero(sv)
n = np.arange(X0, top, dtype=np.int64)
resid = n.copy(); mu = np.ones(L, dtype=np.int8); lam = np.zeros(L)
for p in primes:
    p = int(p); s = (-X0) % p
    resid[s::p] //= p; mu[s::p] *= -1
    s2 = (-X0) % (p*p); mu[s2::p*p] = 0
    pk = p*p
    while pk < top:
        if pk >= X0: lam[pk - X0] = np.log(p)
        pk *= p
isprime = resid == n
lam[isprime] = np.log(n[isprime])
mu[resid > 1] *= -1                                   # one remaining large prime factor
print(f"x in [{X0:.3g}, {X0+W:.3g}]: {int(isprime.sum())} primes in the segment, squarefree density {np.count_nonzero(mu)/L:.5f} (6/pi^2 = {6/np.pi**2:.5f})")
Psi = np.concatenate([[0.0], np.cumsum(lam)]); M = np.concatenate([[0], np.cumsum(mu.astype(np.int64))])
xbar = X0 + W/2; lx = np.log(xbar); A = 1 - 0.5772156649 - np.log(2*np.pi)
print("      h   theta | Var_Lambda/h   GM: log(x/h)+A   AH leading: log(x/h^2) | Var_mu/h   6/pi^2   AH: ->0 for theta<1/2")
for h in hs:
    P = Psi[h:h+W] - Psi[:W] - h
    Q = (M[h:h+W] - M[:W]).astype(np.float64)
    vL = np.mean(P*P)/h; vM = np.mean(Q*Q)/h
    print(f"  {h:6d}  {np.log(h)/lx:.3f} |  {vL:9.4f}      {lx - np.log(h) + A:9.4f}        {lx - 2*np.log(h):9.4f}          |  {vM:.4f}   {6/np.pi**2:.4f}")
