"""The test solves weighted equations in the energy basis of two and four spins and compares the reconstructed orbit with a commuting control."""
import numpy as np

X = np.array([[0., 1.], [1., 0.]])
Z = np.diag([1., -1.])

def site(A, i, n):
    h = np.array([[1.]])
    for j in range(n):
        h = np.kron(h, A if i == j else np.eye(2))
    return h

for n in (2, 4):
    z = [site(Z, i, n) for i in range(n)]
    for g in (0, 1):
        h = -sum(a@b for a, b in zip(z, z[1:])) - g*sum(site(X, i, n) for i in range(n))
        e, v = np.linalg.eigh(h)
        p = np.exp(-0.75*e)
        f = (v.T @ z[-1] @ v)*p
        orbit = []
        for s in np.linspace(0.1, 0.9, 2*n):
            y = f/(s*p[:, None]+(1-s)*p)
            orbit.append(y.ravel())
        rank = np.linalg.matrix_rank(orbit, tol=1e-10)
        print(n, g, rank)
        assert rank == (2*n if g else 1)
print("OK")
