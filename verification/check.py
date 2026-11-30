from math import gcd
from itertools import product
def mul(a,b):
    s=0
    while b:
        if b&1:s^=a
        a<<=1
        b>>=1
    return s
def div(a,b):
    q=0
    while a.bit_length()>=b.bit_length():
        j=a.bit_length()-b.bit_length()
        a^=b<<j
        q^=1<<j
    return q,a
def rem(a,b):return div(a,b)[1]
def inv(a,b):
    if b==1:return 0
    r,s=a,b
    t,u=1,0
    while s:
        q,w=div(r,s)
        r,s=s,w
        t,u=u,t^mul(q,u)
    assert r==1
    return rem(t,b)
def fib(k):
    a,b=0,1
    for _ in range(k):a,b=b,(b<<1)^a
    return a
def combine(v):
    q=0
    for j in range(v.bit_length()):
        if (v>>j)&1:q^=fib(j+1)
    return q
def coords(f):
    v=0
    while f:
        j=f.bit_length()-1
        v^=1<<j
        f^=fib(j+1)
    return v
def rank(cols):
    es={}
    for x in cols:
        while x:
            i=x.bit_length()-1
            if i in es:x^=es[i]
            else:
                es[i]=x
                break
    return len(es)
def formula(a,b,m,n):
    B=b-1
    g=gcd(a,m);r=g-1
    if B<=r:return g-B+gcd(n,b)-1
    f,d,Fb=fib(a),fib(g),fib(b)
    A0,rr=div(f,d);assert not rr
    c,rr=div(fib(m),d);assert not rr
    H=inv(c,A0)
    def col(y,k):
        u,r0=div(combine(y),d)
        u=rem(mul(H,u),A0)^mul(A0,k)
        z=coords(rem(mul(fib(m-1),u),f))&((1<<B)-1)
        y1=rem(mul(fib(n+1),combine(y))^mul(fib(n),combine(z)),Fb)
        return r0^(y1<<r)
    return 1+B+r-rank([col(1<<j,0) for j in range(B)]+[col(0,1<<j) for j in range(r)])
def direct(a,b,m,n):
    cells={(i,j) for i,w in enumerate([a-1]*(m-1)+[b-1]*n) for j in range(w)}
    ids={w:k for k,w in enumerate(sorted(cells))}
    A=[sum(1<<ids[(x+dx,y+dy)] for dx,dy in [(1,0),(0,1),(-1,0),(0,-1)] if (x+dx,y+dy) in ids) for x,y in ids]
    return 1+len(A)-rank(A)
num=0
for a,b,m,n in product(range(2,17),range(1,16),range(1,15),range(1,15)):
    if a<=b:continue
    v=formula(a,b,m,n)
    assert v==direct(a,b,m,n),(a,b,m,n,v,direct(a,b,m,n))
    assert v==formula(m+n,m,b,a-b),(a,b,m,n,v)
    num+=1
print(num,'exact fat-hook cases match direct adjacency and conjugate formula')
