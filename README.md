# Erdős Problem #661 — checkerboard bipartite distances, exact counts to n=2,000,000 (PARTIAL)

**Statement.** Are there, for all large $n$, disjoint $n$-point sets
$X,Y\subset\mathbb R^2$ whose number of distinct cross-distances
$d(x,y)$, $x\in X$, $y\in Y$, is $o(n/\sqrt{\log n})$?
Prize $50 (erdosproblems.com/661; board 2026-12-25: OPEN, $50).
This package does **not** solve it and is not prize-eligible. A Dec-2026
claim of a matching lower bound (Hasegawa, Zenodo 2026-12-20) was reviewed
UNVERIFIED on erdosproblemaday.com (2026-12-21); the planar question is
treated here as open.

## Construction and exact count
For even $L$, split the $L\times L$ integer grid by parity of $i+j$:
$|X|=|Y|=n=L^2/2$, disjoint. Cross displacement $(a,b)$ has $a+b$ odd, so
every squared cross-distance is an odd integer $a^2+b^2$ with
$|a|,|b|\le L-1$; conversely every such value occurs (choose signs/positions
with opposite parities, possible since $L$ is even). Hence the exact number
of distinct cross-distances is
$$D(L)=\#\{m\text{ odd}: m=a^2+b^2,\ |a|,|b|\le L-1,\ a+b\text{ odd}\},$$
computed exactly for all even $L\le2000$ in `data/table661.csv`
($F(n)\le D(L)$ for $n=L^2/2$, where $F$ is the bipartite minimum).
Selected values:

| L | n | D(L) | D(L)/(n/sqrt(log n)) |
|---:|---:|---:|---:|
| 8 | 32 | 15 | 0.873 |
| 20 | 200 | 82 | 0.944 |
| 100 | 5,000 | 1,750 | 1.021 |
| 500 | 125,000 | 38,228 | 1.048 |
| 1000 | 500,000 | 145,694 | 1.056 |
| 2000 | 2,000,000 | 557,990 | 1.063 |

The ratio tends upward slowly, consistent with $D(L)=\Theta(n/\sqrt{\log n})$
for this construction (grid upper bound, classical); it does not approach
$o(n/\sqrt{\log n})$. Simulated-annealing swaps of the bipartition
($L=8,10,12,14,16,20$, 20,000 swaps each, incremental exact counts) found no
improvement over checkerboard, and random periodic patterns of period
2,3,4 (20,000 samples each) were worse; these are heuristic observations,
not optimality claims. The halves partition at $L=16$ gives 119 distances
vs checkerboard 54 (negative control).

## Novelty check (2026-12-25)
erdosproblems.com/661 via board (OPEN $50); Mathialagan (EJC 2021)
$D(n,n)=\Omega(n/\log n)$; Zenodo Dec-2026 deposits on #661 concern dense
grid pairs missing distances (2026-12-01/03) and an UNVERIFIED full claim
(2026-12-20, reviewed 2026-12-21); OEIS search by the count sequence
1,4,8,15,22,32,42,54,67,82 found no matching sequence/b-file;
DataCite/Zenodo searches found no exact checkerboard count table to
$L=2000$. The construction itself is classical grid splitting; the exact
finite table and formula are the contribution. No record claim.

## Verification
`./run.sh` regenerates the table (numpy representability sieve) and runs an
independent verifier: brute-force point-pair counts for $L\le30$, direct
representability enumeration at $L=100$, negative control. Clean-copy tested.

## Disclosure
Muse (Meta) Spark 1.3; David Balsa <davidbp87@gmail.com> authorized, did not
personally check the mathematics; not peer reviewed. Publish consent: yes.
