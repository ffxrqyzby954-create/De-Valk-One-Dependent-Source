"""Finite tests for One_Dependent_Source.tex. Standard Python 3."""
from collections import Counter
from itertools import combinations, product

if not __debug__:
    raise ValueError("Assertions must be enabled.")


def subsets(seq):
    for r in range(len(seq)+1):
        yield from combinations(seq, r)


def tuples(q, k, y):
    for prefix in product(range(q),repeat=k-1):
        yield prefix + ((y-sum(prefix)) % q,)


def test_shares():
    total=checks=0
    for q,k in product(range(2,6),range(1,7)):
        for y in range(q):
            rows=list(tuples(q,k,y))
            total+=len(rows)
            assert len(set(rows))==q**(k-1)
            assert all(sum(t)%q==y for t in rows)
            for A in subsets(range(k)):
                if len(A)==k:
                    continue
                counts=Counter(tuple(t[i] for i in A) for t in rows)
                assert len(counts)==q**len(A)
                assert set(counts.values())=={q**(k-1-len(A))}
                checks+=1
    print('Tuples and proper projections:',total,checks)


def test_geometry():
    cases=0
    for d,k in ((1,2),(1,5),(2,2),(2,3),(3,2)):
        W=list(product(range(k),repeat=d))
        for h in product(range(-6,7),repeat=d):
            dist=min(max(abs(a-b-t) for a,b,t in zip(x,y,h))
                     for x in W for y in W)
            assert dist==max(0,max(map(abs,h))-k+1)
            cases+=1
    print('Distances between cubes:',cases)


def test_all_cuts():
    # Y_i = B_i B_{i+2} on i=0,...,5 with fair independent B_i.
    # X_i = (U_i, Y_i - U_{i+1} mod 2), with independent fair U.
    n=6
    weights=Counter()
    for b in product(range(2),repeat=n+2):
        y=tuple(b[i]*b[i+2] for i in range(n))
        for u in product(range(2),repeat=n+1):
            x=tuple(2*u[i]+(y[i]^u[i+1]) for i in range(n))
            assert all((x[i]%2)^(x[i+1]//2)==y[i] for i in range(n-1))
            weights[x]+=1
    total=sum(weights.values())
    checks=0
    for state in product(range(3),repeat=n):
        A=[i for i,t in enumerate(state) if t==1]
        B=[i for i,t in enumerate(state) if t==2]
        if not A or not B or min(abs(i-j) for i in A for j in B)<2:
            continue
        left,right,pair=Counter(),Counter(),Counter()
        for x,w in weights.items():
            a,b=tuple(x[i] for i in A),tuple(x[j] for j in B)
            left[a]+=w
            right[b]+=w
            pair[a,b]+=w
        assert all(pair[a,b]*total==left[a]*right[b] for a in left for b in right)
        checks+=1
    print('Configurations and ordered separated pairs:',total,checks)


if __name__=='__main__':
    test_shares()
    test_geometry()
    test_all_cuts()
