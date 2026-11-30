# Q3828: A Fibonacci-polynomial formula for fat-hook billiards

**Source.** David J. Hemmer,
[Billiard Orbits in Young Diagrams: Medial Links, Bicycle Spaces, and Domino Tilings](https://arxiv.org/pdf/2609.16533v1#page=24),
arXiv:2609.16533v1, Problem 7.3, printed and PDF p. 24:
“Can we find an explicit formula for σ(aᵐ,bⁿ)?” The context is
the fat hook with integers a>b≥1 and m,n≥1.

**Answer.** The following formula uses gcd, division and inversion of
explicit Fibonacci polynomials, and only a binary matrix of order at
most 2 min(b−1,m−1)−1 in the branch that needs a matrix. It never builds
the full diagram. A scalar expression for the same value is also given.
In the other branch the answer is just a combination of two gcds.
No general gcd-only simplification is claimed.

## Formula

All polynomial computations are over F₂. Let F₀=0, F₁=1 and
F_{i+1}=tF_i+F_{i−1}. Equivalently for i≥1,
F_i=Σ_j binom(i−1−j,j) t^(i−1−2j), with 0≤j≤floor((i−1)/2).
Write rem_Q and quo_Q for polynomial remainder and quotient by Q.

Set B=b−1, g=gcd(a,m) and r=g−1. If B≤r, the formula is
```
sigma = g − B + gcd(n,b) − 1.                              (1)
```
Otherwise put D=F_g, A₀=F_a/D and H=(F_m/D)^(-1) mod A₀.
The inverse exists by the Fibonacci gcd identity (see proof). If the
modulus is 1 take H=0. Define a square binary matrix M of order L=B+r
by describing its action on a pair (y,k) of ordinary coefficient
vectors, regarded as polynomials Y of degree <B and K of degree <r:
```
q = quo_D(Y),       r0 = rem_D(Y)
U = rem_A0(H q) + A₀ K
Z = low_B( rem_Fa(F_{m−1} U) )
r1 = rem_Fb( F_{n+1} Y + F_n Z )
M(y,k) = (coefficient vector of r0, coefficient vector of r1).
```
Here low_B expands its argument in the monic basis F₁,...,F_{a−1},
discards all terms with basis index >B and returns the remaining
polynomial. In particular Y already represents the coordinate
vector of the top row of the lower rectangle in its own Fibonacci
basis; converting the input to that basis is unnecessary when forming
M with ordinary monomial coordinates.

The value is
```
sigma = 1 + B + r − rank_F2(M).                             (2)
```
For a strictly scalar expression, use these explicit M entries in
```
sigma = 1 + log₂[Σ_{e∈{0,1}^L} ∏_{i=1}^L
                         (1+(-1)^(Σ_j M_ij e_j))/2].
```
Each term of the sum is 0 or 1. Formula (2) is faster to evaluate.
Conjugation of the diagram replaces (a,b,m,n) by (m+n,m,b,a−b)
and preserves the answer. Choose the orientation having smaller
B before evaluating either branch. In the matrix branch r<B,
hence the dimension bound above; if B=0 the first branch applies.

## Proof

By Hemmer's Corollary 2.15, σ is one plus the nullity of the binary
adjacency matrix on the diagram with its first row and column
removed. This truncated diagram comprises m−1 rows of width a−1
above n rows of width B. Denote by T_s the adjacency of the path
on s vertices and by J the first-B-coordinate inclusion from the
narrow to the wide row space. The empty width is allowed.
The equation for three consecutive equal-width rows x_{i−1},x_i,x_{i+1}
is x_{i+1}=T_s x_i+x_{i−1}. Thus two consecutive rows determine all
others; missing neighbors are zero.

In the upper rectangle use a zero top ghost row and first-row
parameter u. Its i-th row is F_i(T_{a−1})u. The first narrow row
is y. The required ghost row for the wide recurrence is Jy, and
the last wide row projected to the narrow space is z. In the
lower rectangle the top ghost row is z, and the first row y.
Its bottom ghost row must vanish. All matching and boundary
equations are therefore exactly
```
F_m(T_{a−1})u = Jy,
z = Jᵀ F_{m−1}(T_{a−1})u,
F_{n+1}(T_B)y + F_n(T_B)z = 0.                              (3)
```
For m=1, the upper rectangle is empty; the first equation says
u=Jy, the second says z=0. Thus the ghost parameter creates no
extra freedoms. For B=0 the narrow rows and equations are empty.

The path representation identifies a row of width s with
F₂[t]/(F_{s+1}), sending the j-th coordinate vector to F_j(t).
Indeed e_j=F_j(T_s)e₁ by recurrence, e₁ is cyclic, and the
characteristic polynomial F_{s+1} annihilates T_s. Multiplication
by t is T_s in these coordinates. Inclusion J preserves the
polynomial representing a narrow vector, whereas Jᵀ is low_B,
not ordinary quotient-ring reduction. By the source's Lemma 3.1,
gcd(F_a,F_m)=F_g. Consequently the first equation of (3) can
hold exactly when D divides Y, and in that case its entire set
of solutions in the wide ring is U in the formula as K ranges
over polynomials of degree <r. The second equation then becomes
the displayed computation of Z. The last equation is exactly r1=0.
Together r0=r1=0 define ker M. The rows generated from (3) give
a linear bijection between ker M and the full adjacency kernel:
the first rows recover the parameters, and the formulas recover
all rows. In the empty upper rectangle the ghost parameter is
uniquely fixed by y as noted. This proves (2).

If B≤r, then deg Y<B≤deg D. The only possible Y divisible by D
is zero, and u ranges over the r-dimensional space ker F_g(T_{a−1}).
On that space F_{m−1}(T_{a−1}) is invertible because F_{m−1}
and F_m are coprime, including m=1 where the space is zero.
For any vector w in ker F_g(T_{a−1}), the first r coordinates
determine it: their vanishing implies
⟨F_j(T_{a−1})e₁,w⟩=0 for j=1,...,r. These polynomials span
the degrees <r, and F_g(T_{a−1})w=0 reduces all higher
powers when paired with w. Symmetry of T_{a−1} and cyclicity
of e₁ imply w=0. Hence the first r coordinates give an isomorphism
onto F₂^r, and projection to the first B coordinates is onto.
So z in (3) is freely specifiable with preimage dimension r−B.
The remaining equation is F_n(T_B)z=0, whose nullity is
deg gcd(F_n,F_b)=gcd(n,b)−1. Adding one to the sum of these
dimensions gives (1).

## Periodicity and checks

For fixed a,b, σ depends on m mod 2a and n mod 2b, with periods
not asserted minimal. In the ring modulo F_s, take
T=[[t,1],[1,0]]. Its s-th power has off-diagonal entries F_s=0,
and equal diagonal entries F_{s+1}=F_{s−1} mod F_s. Its determinant
is one in characteristic two, so T^(2s)=I in that ring.
Apply this at s=a and s=b to the consecutive polynomial pairs
in (3); this proves periodicity and permits reducing very large
heights to positive representatives before using the formula.
As additional checks, b=1 gives σ=gcd(a,m), and m=1 gives
σ=gcd(n+1,b) by the surviving rectangle.

check.py verifies 23,520 fat hooks against direct binary adjacency
elimination and also against the transposed-parameter formula.
These calculations are diagnostics; the proof above is uniform.
The replay uses the Fibonacci basis for the Y-input columns, an
invertible change of basis that leaves the rank in (2) unchanged.

## Literature and status

The [current arXiv record](https://arxiv.org/abs/2609.16533)
offers v1 as the only version found, and
[Hemmer's publication page](https://pages.mtu.edu/~djhemmer/)
lists the paper. No journal version or subsequent exact fat-hook
answer was located in the bounded 2026-11-29 search. Credit goes to
Hemmer for the graph nullity reduction, Fibonacci gcd identity and
rectangle formula. His Corollary 2.15 can compute any individual
diagram using its full adjacency matrix; it does not give the
narrow-interface formula, its singular-case gcd collapse or two
periods. [Barkley–Liu](https://doi.org/10.37236/9151) studies
related channel and billiard methods; the search did not find this
fat-hook specialization there. The contribution is the explicit
gluing, compression and arithmetic consequences, not the underlying
linear algebra. Priority is not certified and a general gcd-only
formula is not claimed.
