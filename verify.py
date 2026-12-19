#!/usr/bin/env python3
"""Exact rational replay of the extremizers and chord-budget inequality."""
from fractions import Fraction as F
from itertools import combinations
from random import Random

def line(a,b):
    x,y=a
    z,w=b
    m=(w-y)/(z-x)
    return m,y-m*x

def val(pts,t):
    for a,b in zip(pts,pts[1:]):
        if a[0]<=t<=b[0]:
            m,c=line(a,b)
            return m*t+c
    raise ValueError(t)

def forward(u,K,v):
    A,B=1+v,1-v
    return K*(B+A*u)/(A+B*u), A+B*u

def inverse(x,K,v):
    A,B=1+v,1-v
    u=(K*B-A*x)/(B*x-K*A)
    return u,A+B*u

def chord_factor(pts,u,w):
    a,b=(u,val(pts,u)),(w,val(pts,w))
    m,c=line(a,b)
    return max(y/(m*x+c) for x,y in [a,b]+[(x,y) for x,y in pts if u<x<w])

def extremizer(s,m):
    q=s*s
    K=(q**m+q**(-m))/2
    v=(q**m-1)/(q**m+1)
    centers=[(q**(2*i+1-m),s**(2*i+1-m)) for i in range(-1,m+1)]
    ends=[q**(2*i-m) for i in range(m+1)]
    gg=[(ends[0],val(centers,ends[0]))]+centers[1:-1]+[(ends[-1],val(centers,ends[-1]))]
    ff=[]
    for u,g in gg:
        x,fac=forward(u,K,v)
        assert inverse(x,K,v)==(u,fac)
        ff.append((x,g/fac))
    assert ff[0][0]==1 and ff[-1][0]==K*K
    slopes=[line(a,b)[0] for a,b in zip(ff,ff[1:])]
    assert slopes[0]==ff[0][1] and slopes[-1]==0
    assert all(a>b>=0 for a,b in zip(slopes,slopes[1:]))
    expected=(q+1)**2/(4*q)
    for i,(u,w) in enumerate(zip(ends,ends[1:])):
        assert chord_factor(gg,u,w)==expected
        s0,s1=forward(u,K,v)[0],forward(w,K,v)[0]
        assert chord_factor(ff,s0,s1)==expected
        a,b=line(gg[i],gg[i+1]),line(gg[i+1],gg[i+2])
        M,C=a
        N,D=b
        gamma=(w/u)*(D*M)/(N*C)
        assert gamma==q**4  # tau and the intercept/slope budget both equal log(q)
    return m

def general_chords():
    rng=Random(201209)
    checks=0
    for _ in range(160):
        s=F(rng.randint(10,32),9)
        q=s*s
        k=rng.randint(1,4)
        K=(q**k+q**(-k))/2
        v=(q**k-1)/(q**k+1)
        n=rng.randint(3,10)
        xs=[1+(K*K-1)*F(i,n) for i in range(n+1)]
        slopes=sorted((F(rng.randrange(20),20) for _ in range(n)),reverse=True)
        ff=[(F(1),slopes[0]+F(rng.randrange(1,10),10))]
        for i,slope in enumerate(slopes):
            ff.append((xs[i+1],ff[-1][1]+slope*(xs[i+1]-xs[i])))
        gg=[]
        for x,y in ff:
            u,fac=inverse(x,K,v)
            gg.append((u,fac*y))
        for i,j in combinations(range(len(gg)),2):
            u,w=gg[i][0],gg[j][0]
            Ma,Ca=line(gg[i],gg[i+1])
            Mb,Cb=line(gg[j-1],gg[j])
            assert min(Ma,Mb,Ca,Cb)>0
            D=chord_factor(gg,u,w)
            assert D==chord_factor(ff,xs[i],xs[j])
            gamma=(w/u)*Cb*Ma/(Mb*Ca)
            # If T=gamma^(1/4), the factor bound is (T+2+1/T)/4.
            # Squaring T+1/T twice gives this equivalent rational comparison.
            kappa=4*D-2
            assert kappa>=2 and gamma>=1
            assert gamma+1/gamma >= (kappa*kappa-2)**2-2
            checks+=1
    return checks

def main():
    cells=0
    for p,r in ((3,2),(4,3),(5,4),(7,5),(11,6),(13,8),(21,20),(29,27)):
        for m in range(1,14):
            cells+=extremizer(F(p,r),m)
    print(f"104 rational extremizers; {cells} exact maximizing cells")
    print(f"160 arbitrary rational profiles; {general_chords()} exact interval-bound comparisons")

if __name__=="__main__":
    main()
