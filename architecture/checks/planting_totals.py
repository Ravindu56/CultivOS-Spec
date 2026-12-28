"""Simulate two rules for hiding small groups in planting totals and count the leaks.

Run: python3 planting_totals.py (about 30 seconds). See ../slice-1-design.md.
"""
import random
from fractions import Fraction as F
def inspan(rows,t):
    rows=[r[:] for r in rows]; t=t[:]; n=len(t); piv=0
    for c in range(n):
        p=next((i for i in range(piv,len(rows)) if rows[i][c]),None)
        if p is None: continue
        rows[piv],rows[p]=rows[p],rows[piv]; d=rows[piv][c]; rows[piv]=[x/d for x in rows[piv]]
        for i in range(piv+1,len(rows)):
            if rows[i][c]:
                m=rows[i][c]; rows[i]=[a-m*b for a,b in zip(rows[i],rows[piv])]
        if t[c]: m=t[c]; t=[a-m*b for a,b in zip(t,rows[piv])]
        piv+=1
    return not any(t)
def world(r):
    D=r.randint(2,4); ag=[(d,a) for d in range(D) for a in range(r.randint(1,4))]
    W=r.randint(0,3); tank={}
    for w in range(W): tank[w]=set(r.sample(ag,r.choice([1,1,2]) if len(ag)>1 else 1))
    cells=[(x,w) for x in ag for w in [None]+[w for w in tank if x in tank[w]]]
    n={c:r.choice([0,0,1,2,3,4,5,7,12,30]) for c in cells}
    A={'C':set(cells)}
    for d in range(D): A['D',d]={c for c in cells if c[0][0]==d}
    for x in ag: A['A',x]={c for c in cells if c[0]==x}
    for w in tank: A['W',w]={c for c in cells if c[1]==w}
    return cells,n,A
small=lambda k:0<k<5
def tree(n,A,hid,cnt):
    ch=True
    while ch:
        ch=False
        for p in [k for k in A if k=='C' or k[0]=='D']:
            kids=[k for k in A if k!='C' and ((p=='C' and k[0]=='D') or (p!='C' and k[0]=='A' and k[1][0]==p[1]))]
            if p in hid: continue
            if small(sum(cnt[k] for k in kids if k in hid)):
                v=[k for k in kids if k not in hid and cnt[k]]
                hid.add(min(v,key=lambda k:(cnt[k],str(k))) if v else p); ch=True
def v1(n,A):
    cnt={k:sum(n[c] for c in s) for k,s in A.items()}; hid={k for k in A if small(cnt[k])}
    tree(n,A,hid,cnt)
    for w in [k for k in A if k!='C' and k[0]=='W' and k not in hid]:
        for p in A:
            if p!=w and p!='C' and p[0] in'DA' and A[p]&A[w] and p not in hid and small(sum(n[c] for c in A[p]-A[w])): hid.add(w)
    return hid
def leaks(cells,n,A,hid):
    vec=lambda s:[F(c in s) for c in cells]
    # empty cells are visible as "no plans", so an attacker knows them
    vis=[vec(A[k]) for k in A if k not in hid]+[vec({c}) for c in cells if n[c]==0]
    targets=[A[k] for k in A if small(sum(n[c] for c in A[k]))]
    targets+=[A[p]-A[k] for p in A for k in A if p!=k and small(sum(n[c] for c in A[p]-A[k]))]
    return any(inspan(vis,vec(t)) for t in targets if t)
def v3(n,A):
    """publish top-down; show an area only if nothing small becomes derivable"""
    cells=list(n); hid=set(A); 
    for k in sorted(A,key=lambda k:(0 if k=='C' else {'D':1,'A':2,'W':3}[k[0]],-sum(n[c] for c in A[k]),str(k))):
        if small(sum(n[c] for c in A[k])): continue
        hid.remove(k)
        if leaks(cells,n,A,hid): hid.add(k)
    return hid
for name,f,N in(('rule as written',v1,1500),('publish-if-safe',v3,400)):
    r=random.Random(7); bad=0; shown=tot=0
    for _ in range(N):
        c,n,A=world(r); h=f(n,A); bad+=leaks(c,n,A,h)
        ok=[k for k in A if sum(n[x] for x in A[k])>=5]; tot+=len(ok); shown+=sum(k not in h for k in ok)
    print(name,'| cases',N,'| leaks',bad,'| safe-size areas still shown',f'{100*shown//tot}%')
