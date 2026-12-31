"""Direct permutation moments of separate Choi blocks with different Pauli mixtures."""
import numpy as np
from itertools import combinations
from functools import reduce
def moments(probs,b):
    # The Bell states label a Pauli mixture. Any common change of basis
    # commutes with the swaps, so compute in the full Bell product basis.
    p=reduce(np.kron,[np.array(probs)]*b)
    D=len(p)
    U=np.zeros((D,D))
    idx=np.arange(D)
    for i,j in combinations(range(b),2):
        U[idx,idx.reshape((4,)*b).swapaxes(i,j).ravel()]+=2
    h=b*(b-1)
    purity=sum(x*x for x in probs)
    cubic=sum(x**3 for x in probs)
    mean=p@U.diagonal()
    var=p@np.sum(U*U,axis=1)-mean**2
    assert abs(mean-h*purity)<1e-12
    assert abs(var-2*h*(1-purity**2)-4*h*(b-2)*(cubic-purity**2))<1e-12
    return mean,var
lengths=[2,3,4]
H=sum(b*(b-1) for b in lengths)
alt=[[.5,.5,0,0],[.75,.25,0,0],[1.,0,0,0]]
m,v=np.sum([moments(p,b) for p,b in zip(alt,lengths)],axis=0)
u,w=np.sum([moments([.25]*4,b) for b in lengths],axis=0)
assert w<=2*H and v<=4*H+4*m**1.5
# Independent uniformly random Pauli choices average to depolarization
# for one use per interval, but a repeated choice correlates two outputs.
assert abs(u-H/4)<1e-12
print('ordered pairs',H,'null',u,w,'alternative',m,v)
