# Row-run periods for Young-diagram billiards
Companion to #118/Q3828; partial progress on Q3827. Not a new counted solve.

**Source and scope.** David J. Hemmer, *Billiard Orbits in Young Diagrams: Medial Links, Bicycle Spaces, and Domino Tilings*, [arXiv:2609.16533v1](https://arxiv.org/abs/2609.16533), is the current public version located on November 29, 2026. [Problem 7.1, p. 23](https://arxiv.org/pdf/2609.16533v1#page=23), asks in part to “determine the asymptotic growth of the counting sequence a(n)”. [Problem 7.4, p. 24](https://arxiv.org/pdf/2609.16533v1#page=24), asks in part to “Determine which transformations of λ preserve the orbit number”. We give a lower bound, a fixed-largest-part enumeration, and a normal form for row-period moves only. Neither unrestricted problem is fully settled.

## Transfer and its exact order
For a Young diagram μ, let A(μ) be its cell adjacency over F₂. By [Hemmer's Corollary 2.15, p. 8](https://arxiv.org/pdf/2609.16533v1#page=8), σ(λ) = 1 + nullity A(μ) for μ obtained by deleting the first row and column of λ.

Let P be the width-w path adjacency matrix. On a run of equal width, write each row vector as a column u_i. Then the null equations are u_{i+1} = P u_i + u_{i−1}. Set T(u,v) = (Pu+v,u) and F₀=0, F₁=1, F_{k+1}=xF_k+F_{k−1}. By induction, for k≥1,
```
T^k = [ F_{k+1}(P)   F_k(P)     ]
      [ F_k(P)       F_{k-1}(P) ].
```
Expansion of the path characteristic determinant along an end row gives χ_P=F_{w+1}. Thus T^(w+1)=diag(C,C), C=F_w(P). Taking the 2-by-2 determinant over the commutative ring F₂[P] gives C²=I, since det T=1 in that ring. Hence T^(2(w+1))=I.

For w≥2 this is the exact order of the **transfer matrix**. The vectors e₁, Pe₁, …, P^(w−1)e₁ are independent: the last nonzero coordinate of P^j e₁ is j+1 with coefficient 1. This proves that the minimal polynomial has degree w. If T^k=I with k>0, the off-diagonal equation F_k(P)=0 forces k≥w+1. A proper divisor of 2(w+1) is at most w+1, but F_w(P)≠I because F_w(x)−1 is nonzero and has degree w−1<w. For w=1, P=0 and T swaps the two coordinates, so the order is 2. Write L(1)=2 and L(w)=2(w+1) for w≥2. Exact transfer order does not assert minimal period for each orbit-count sequence.

## Replacing or deleting a run
For a run of h rows, outgoing data (u_{h+1},u_h) equals T^h(u₁,u₀), with the two external rows projected to width w by truncation or zero extension. Every interior value is determined by u₁,u₀. A positive replacement h′≡h mod L(w) preserves this transfer relation and both external equations: it fixes u₁, the row seen above, and u_h, the row seen below, with the same projections at each end. This gives inverse linear correspondences on kernels, including h′=1.

If h is a positive multiple of L(w), identity transfer gives u₁=u_{h+1} and u_h=u₀. So we may delete the run and connect the two external rows directly. Their widths a,b satisfy a≥w≥b when both exist. Along these widths, the two consecutive zero extensions b→w→a equal direct zero extension, and the truncations a→w→b equal direct truncation. These are exactly the vertical adjacency contributions in the external equations, so there is no extra boundary condition. If either external row is absent, it contributes zero; if both are absent, the deleted run has zero kernel by the same identity. To invert deletion, take u₁ from the projected lower row and u₀ from the projected upper row and propagate the recurrence. This proves invariance of nullity in all cases.

Consequently reduce every row multiplicity mod L(w) in μ. The order of reductions is immaterial and the residues uniquely classify equivalence under these row moves (in the truncated diagram). At maximum truncated width W the reduced diagram has at most ∑_{w=1}^W w(2w+1) cells. Transposition gives the analogous column moves. We do not claim uniqueness for a mixed row/column procedure, nor classify all orbit-preserving moves.

## Lower bound at every sufficiently large exact size
Set M=floor(N^(1/3)/2). For N≥64, M≥2 and M+2∑_{a=2}^M a²≤M+2M³≤N. Start λ with top row M. For each 2≤a≤M independently include zero or 2a additional rows of length a. Sort them and fill to exactly N with length-one rows. The truncation has zero or 2a rows of width a−1, divisible by L(a−1) (including a=2). Every run vanishes, hence σ(λ)=1. The 2^(M−1) diagrams are distinct. Thus a(N)≥2^(floor(N^(1/3)/2)−1) for N≥64, giving exp(cN^(1/3)) for some absolute c>0 and all sufficiently large N.

## Exact enumeration at fixed largest part
Fix largest part M. Put d_a=L(a−1) for 2≤a≤M, and let S_M consist of residue tuples 0≤r_a<d_a for which the truncated shape with r_a rows of width a−1 has zero nullity. Then the generating function counting one-orbit partitions with largest part exactly M is
```
q^M (sum_{r ∈ S_M} q^(sum_{a=2}^M a r_a))
   / ((1−q) product_{a=2}^M (1−q^(a d_a))).
```
The top row contributes q^M, ones give (1−q)^−1, and arbitrary full run periods contribute the other factors. The empty tuple is allowed, also when M=1. For M≥2 the coefficient is
```
|S_M| N^(M−1) / ((M−1)! product_{a=2}^M a d_a) + O_M(N^(M−2)).
```
Indeed q=1 is the only possible pole of order M, since the denominator factor 1−q is nonzero at every other root of unity. At q=1 the numerators give |S_M|>0 and the remaining factors contribute the stated leading constant. For M=1 the count is one for N≥1.

## Relationship to prior work
Section 3 of Hemmer supplies the path Fibonacci-polynomial technique and rectangle formula; this note uses the full boundary transfer to allow mixed widths, in particular disappearance of an interior run. The rectangular orbit formula alone does not give the boundary relation for a disappearing run. Scoped searches of the paper title, problem, and general row-period terms located no explicit earlier general statement. These closely related deductions are preserved as partial progress, not priority-certified. See the separate original #118 packet for the fat-hook formula. Two independent pre-publication reviews are still required.
