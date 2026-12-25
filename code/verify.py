#!/usr/bin/env python3
"""Independent verifier: brute-force cross distances for small L; formula check for larger L; negative controls."""
import csv, math
def brute(L):
    X=[(i,j) for i in range(L) for j in range(L) if (i+j)%2==0]
    Y=[(i,j) for i in range(L) for j in range(L) if (i+j)%2==1]
    assert len(X)==len(Y)==L*L//2
    return len({(x[0]-y[0])**2+(x[1]-y[1])**2 for x in X for y in Y})
rows=list(csv.DictReader(open("data/table661.csv")))
tab={int(r["L"]):int(r["count"]) for r in rows}
for L in [2,4,6,8,10,12,16,20,30]:
    b=brute(L); print("brute L",L,b,"table",tab[L]); assert b==tab[L]
# negative control: halves partition must give a different (larger) count at L=16
L=16; pts=[(i,j) for i in range(L) for j in range(L)]
halves=len({(x[0]-y[0])**2+(x[1]-y[1])**2 for x in pts[:128] for y in pts[128:]})
print("negative control halves L=16",halves,"vs checkerboard",tab[16]); assert halves>tab[16]
# spot-check formula count at L=100 by direct representability enumeration
L=100; vals=set()
for a in range(-(L-1),L):
    for b in range(-(L-1),L):
        if (a+b)%2==1: vals.add(a*a+b*b)
print("formula L=100",len(vals),"table",tab[100]); assert len(vals)==tab[100]
assert rows[-1]["L"]=="2000" and rows[-1]["n"]=="2000000" and rows[-1]["count"]=="557990"
print("ALL CHECKS PASS")
