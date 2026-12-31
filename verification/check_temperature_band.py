import numpy as np
from scipy.linalg import expm
x = np.array([[0.,1.],[1.,0.]])
z = np.diag([1.,-1.])
I = np.eye(2)
H = np.kron(x,I) + .7*np.kron(z,z)
def state(b):
    a = expm(-b*H)
    return a/a.trace()
def marginal(b):
    return np.trace(state(b).reshape(2,2,2,2),axis1=1,axis2=3)
for b in (.01,.001):
    for w in (b,b**3):
        err = np.linalg.norm((marginal(b+w)-marginal(b))/w + x/2)
        assert err < 3*b*b+1e-7, err
assert np.linalg.norm(x@z-z@x)>2
print("Two widths and two temperatures recover the interior term")
