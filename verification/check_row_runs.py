from collections import Counter
from random import Random

def period(w):
    return 2 if w == 1 else 2*(w+1)

def nullity(shape):
    ix = [(i,j) for i,w in enumerate(shape) for j in range(w)]
    ix = {ij:k for k,ij in enumerate(ix)}
    piv = {}
    for i,j in ix:
        x = sum(1 << ix[v] for v in ((i-1,j),(i+1,j),(i,j-1),(i,j+1)) if v in ix)
        while x:
            k = x.bit_length()-1
            if k not in piv:
                piv[k] = x
                break
            x ^= piv[k]
    return len(ix) - len(piv)

def reduce_rows(rows):
    return tuple(w for w,h in sorted(Counter(rows).items(), reverse=True)
                 for _ in range(h % period(w)))

def parts(n,m):
    if not n:
        yield ()
    for w in range(min(n,m),0,-1):
        for tail in parts(n-w,w):
            yield (w,)+tail

def transfer_order(w):
    mask = (1 << w)-1
    def T(u,v): return (((u << 1) & mask) ^ (u >> 1) ^ v, u)
    B = [(1<<k,0) for k in range(w)]+[(0,1<<k) for k in range(w)]
    Q = B[:]
    for k in range(1,2*(w+1)+1):
        Q = [T(*v) for v in Q]
        if Q == B:
            return k
    raise AssertionError(w)

assert all(transfer_order(w) == period(w) for w in range(1,65))
ncase=0
for n in range(27):
    for shape in parts(n,n):
        assert nullity(shape) == nullity(reduce_rows(shape)), shape
        ncase+=1
print(ncase, 'partitions through size 26')
rng=Random(3827)
for k in range(1000):
    middle=rng.randint(2,10)
    a=rng.randint(middle+1,12)
    b=rng.randint(1,middle-1)
    shape=(a,)*rng.randint(1,5)+(middle,)*period(middle)+(b,)*rng.randint(1,5)
    assert nullity(shape) == nullity(reduce_rows(shape)), shape
print('1000 seeded disappearing interior runs and 64 exact transfer orders')
