"""The simplest place where one can watch primes enter as divisibility (rank-one toy of the Alpoge-Claude proof,
after Banks, arXiv:2612.09198, section 2.3, specialised to the lemniscatic curve y^2 = x^3 - x with CM by Z[i]).

sl(z) = lemniscate sine:  sl'' = -2 sl^3,  sl(0) = 0, sl'(0) = 1.   alpha_j := sl^{(j)}(0)  (j = 1, 5, 9, ...) are integers.
Claim to observe: alpha_j is divisible by a prime p = 3 mod 4 (inert in Q(i), curve supersingular mod p) about
j (1/p + 1/p^3 + ...) times, and essentially not by primes p = 1 mod 4 (split).  Unique factorisation then gives
     sum_{p = 3 mod 4} v_p(alpha_j) log p  <=  log |alpha_j|  ~  log j!,
an upper bound for a sum over half of the primes obtained from the size of one integer."""
from fractions import Fraction
from math import factorial, log
J = 201
a = [Fraction(0)]*(J+1); a[1] = Fraction(1)
for n in range(0, J-1):                       # (n+2)(n+1) a_{n+2} = -2 [z^n] s^3
    c = Fraction(0)
    for i in range(1, n+1):
        if a[i] == 0: continue
        for k in range(1, n-i+1):
            l = n - i - k
            if l >= 1 and a[k] != 0 and a[l] != 0: c += a[i]*a[k]*a[l]
    a[n+2] = -2*c/((n+2)*(n+1))
def vp(N, p):
    N = abs(N); e = 0
    while N % p == 0: N //= p; e += 1
    return e
primes = [3, 7, 11, 19, 23, 5, 13, 17, 29]
print("alpha_j for j = 1, 5, 9, 13, 17:", [int(factorial(j)*a[j]) for j in (1, 5, 9, 13, 17)])
print("   j | exponent of p in alpha_j:  inert p = 3, 7, 11, 19, 23  ||  split p = 5, 13, 17, 29  | predicted j*p/(p^2-1) for p=3,7,11")
for j in (5, 9, 13, 17, 41, 81, 121, 161, 201):
    A = factorial(j)*a[j]; assert A.denominator == 1; A = int(A.numerator)
    v = [vp(A, p) for p in primes]
    print(f" {j:3d} | {v[:5]}  ||  {v[5:]}  | {[round(j*p/(p*p-1),1) for p in (3,7,11)]}")
print("   j | log|alpha_j|   log j!   sum over inert p<=j of v_p log p   ratio to log|alpha_j|   sum over split p<=j   ratio")
def is_prime(n): return n > 1 and all(n % d for d in range(2, int(n**0.5)+1))
for j in (41, 81, 121, 161, 201):
    A = int((factorial(j)*a[j]).numerator); LA = log(abs(A))
    inert = sum(vp(A, p)*log(p) for p in range(3, j+1) if is_prime(p) and p % 4 == 3)
    split = sum(vp(A, p)*log(p) for p in range(3, j+1) if is_prime(p) and p % 4 == 1)
    print(f" {j:3d} | {LA:10.1f}   {log(factorial(j)):8.1f}   {inert:10.1f}   {inert/LA:6.3f}   {split:8.1f}   {split/LA:6.3f}")
