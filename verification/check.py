from collections import Counter
import numpy as np
def transposition(n,i,j):
    a=list(range(n))
    a[i],a[j]=a[j],a[i]
    return tuple(a)
def square(swaps):
    return Counter(tuple(a[i] for i in b) for a in swaps for b in swaps)
for s in range(2,9):
    stars=Counter()
    tower=Counter()
    for i in range(s):
        stars.update(square([transposition(s,i,j) for j in range(s) if j!=i]))
        tower.update(square([transposition(s,i,j) for j in range(i)]))
    stars[tuple(range(s))]+=s*(s-1)//2
    assert stars == Counter({k:3*v for k,v in tower.items()})
def swap(i,j):
    return np.eye(16).reshape((2,)*8).swapaxes(i,j).reshape(16,16)
A,B=swap(0,2),swap(1,3)
I=np.eye(16)
L=(I+A@B/2)@np.linalg.inv(I+A/4)
assert abs(np.trace(L)-16)<1e-12
assert abs(np.trace(I+A@B/2)-16)>1
print('star identities and two-call normalization passed')
