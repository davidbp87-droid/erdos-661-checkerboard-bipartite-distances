import math, numpy as np
Lmax=2000; B=Lmax-1
need=np.full(2*B*B+1,10**9,dtype=np.int32)
for a in range(B+1):
    bs=np.arange(1-a%2,B+1,2); vals=a*a+bs*bs
    # for fixed a, m=max(a,b) increasing in b; use np.minimum.at still but only odd vals
    np.minimum.at(need,vals,np.maximum(a,bs).astype(np.int32))
odd=need[1::2]; odd=odd[odd<=B]
hist=np.bincount(odd,minlength=B+1); cum=np.cumsum(hist)
rows=[]
for L in range(2,Lmax+1,2):
    cnt=int(cum[L-1]); n=L*L//2; ratio=cnt/(n/math.sqrt(math.log(n)))
    rows.append((L,n,cnt,ratio))
    if L in [2,4,6,8,10,20,50,100,200,500,1000,1500,2000]: print(L,n,cnt,round(ratio,4))
with open('data/table661.csv','w') as f:
    f.write('L,n,count,ratio_to_n_over_sqrt_log_n\n')
    for r in rows:f.write(f"{r[0]},{r[1]},{r[2]},{r[3]:.6f}\n")
