"""Check the random-input purity formula and finite variance bounds with NumPy."""
from itertools import permutations
from math import prod
import numpy as np


def haar_moment(d, t):
    shape = (d,)*(2*t)
    I = np.eye(d**t).reshape(shape)
    return sum(I.transpose((*p, *range(t, 2*t))) for p in permutations(range(t))
               ).reshape(d**t, d**t)/prod(range(d, d+t))


rng = np.random.default_rng(187)
for d in (2, 3):
    for r in (1, d):
        mat = rng.normal(size=(d*r,d))+1j*rng.normal(size=(d*r,d))
        V = np.linalg.qr(mat)[0].reshape(d,r,d)
        A = np.einsum('bei,cej->bcij', V.conj(), V)
        # Output swap pulled back to the two identical pure inputs.
        W = np.einsum('bcij,cbkl->ikjl', A, A).reshape(d*d,d*d)
        p = np.trace(W @ haar_moment(d,2)).real
        p2 = np.trace(np.kron(W,W) @ haar_moment(d,4)).real
        out = np.einsum('be i,ce i->bc', V, V.conj())
        env = np.einsum('be i,bf i->ef', V, V.conj())
        assert abs(p-(np.trace(out @ out)+np.trace(env @ env))/(d*(d+1))) < 1e-12
        assert p >= 2/(d+1)-1e-12 and p*p-1e-12 <= p2 <= 24*p*p
        print("d",d,"environment",r,"mean purity",round(p,6))
for d in (2,3,4,16,256,65536):
    for k in (1,int(d**.5),d):
        C = 10000
        N = C*d**1.5/k**.25
        for p in (1/d,7/(6*d),1.):
            v = (3*p**1.5+2*p/k**.5)/N+(d*p+1+2*d/k**.5)/N**2
            assert v/p**2 <= 5/C+4/C**2
            assert abs(p-13/(12*d)) >= p/14-1.e-14
print("Haar moment and relative variance bounds passed.")
