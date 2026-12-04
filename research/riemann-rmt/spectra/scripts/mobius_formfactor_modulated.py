"""Is the vanishing of the 'Moebius form factor' on 1 < alpha < 2 a property of exact lattices only, or of the
Alternative Hypothesis as actually defined (gaps = half-integers + o(1), slowly drifting phase allowed)?

For N points l_n = exp(2 pi i x_n / N) on the circle, 1/prod(1 - l_n w) = sum_j h_j w^j with h_j = sum_n c_n l_n^j,
c_n = 1/prod_{m != n}(1 - l_m/l_n).  These h_j play the role of the Dirichlet coefficients of 1/zeta (the Moebius
function) at 'length' T^(j/N).  Exact half-lattice: h_j = 0 for N < j mod 2N < 2N (identity).  CUE: E|h_j|^2 = 1.
We compare the band averages  B1 = mean |h_j|^2 over 0.2N<j<0.8N,  B2 over 1.2N<j<1.8N,  B3 over 2.2N<j<2.8N  for
 (i) a bounded-discrepancy half-lattice configuration {2j + b_j}, b_j in {0,1} at random;
 (ii) the same with a slow sinusoidal phase modulation of Bessel-zero amplitude (the configuration that kills the
      single Fourier mode F(2) but keeps the Bragg band mass) for several numbers nu of modulation periods;
 (iii) Haar CUE samples."""
import numpy as np
rng = np.random.default_rng(11)
A = 2.404825557695773/(4*np.pi)
def bands(x, N):
    lam = np.exp(2j*np.pi*x/N)
    Rm = 1 - lam[None, :]/lam[:, None]; np.fill_diagonal(Rm, 1.0)
    logc = -np.log(Rm).sum(axis=1)                       # log c_n (principal branches; only exp(sum) matters)
    c = np.exp(logc)
    J = np.arange(0, 3*N+1)
    h = (c[None, :]*np.exp(2j*np.pi*np.outer(J, x)/N)).sum(axis=1)
    p = np.abs(h)**2
    sel = lambda a, b: p[(J > a*N) & (J < b*N)].mean()
    return sel(0.2, 0.8), sel(1.2, 1.8), sel(2.2, 2.8)
N = 500
s = 2*np.arange(N) + rng.integers(0, 2, N)               # sites on Z/2N, gaps in {1,2,3} half-units
x0 = s/2.0
print(f"N = {N}; band averages of |h_j|^2 (B1: band, B2: 'gap' 1<alpha<2, B3: next band)")
b = bands(x0, N); print(f"   exact half-lattice                 B1 {b[0]:.3e}  B2/B1 {b[1]/b[0]:.2e}  B3/B1 {b[2]/b[0]:.3f}")
for nu in (1, 3, 10, 30, 100):
    x = x0 + A*np.sin(2*np.pi*nu*s/(2*N))
    dev = np.abs(((np.diff(np.concatenate([x, [x[0]+N]]))*2 + 0.5) % 1) - 0.5).max()/2
    b = bands(x, N); print(f"   modulated, nu={nu:3d} (gap dev {dev:.4f})   B1 {b[0]:.3e}  B2/B1 {b[1]/b[0]:.2e}  B3/B1 {b[2]/b[0]:.3f}")
for t in range(3):
    Q, R = np.linalg.qr((rng.standard_normal((N, N)) + 1j*rng.standard_normal((N, N)))/np.sqrt(2)); Q = Q*(np.diag(R)/np.abs(np.diag(R)))
    x = np.sort(np.angle(np.linalg.eigvals(Q)) % (2*np.pi))*N/(2*np.pi)
    b = bands(x, N); print(f"   CUE sample                         B1 {b[0]:.3e}  B2/B1 {b[1]/b[0]:.2e}  B3/B1 {b[2]/b[0]:.3f}")
