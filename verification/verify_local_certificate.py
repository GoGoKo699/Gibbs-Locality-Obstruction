from sympy import Matrix, diag, eye, kronecker_product as kron, zeros, factorial

X, Z, I = Matrix([[0,1],[1,0]]), diag(1,-1), eye(2)
def comm(a,b):
    return a*b-b*a
for n in (2,3,4):
    def site(op,j):
        return kron(*(op if i==j else I for i in range(n))).as_mutable()
    x,z = ([site(op,j) for j in range(n)] for op in (X,Z))
    h=x[0]+z[0]*z[1]+3*x[1]
    for j in range(2,n):
        h+=2*z[j-1]*x[j]+z[j]
    a=z[0]
    b=comm(h,a)
    assert b == comm(x[0],a)
    assert comm(h,b) != comm(x[0],b)
    # Direct cross-generator terms for q1=1-D/2 and q0=1.
    def term(v,w,r):
        return (v*r*w.H+w*r*v.H-w.H*v*r-r*v.H*w)/2
    powers=[(-h)**j/factorial(j) for j in range(4)]
    residual=[]
    for j,r in enumerate(powers):
        m=term(a,a,r)
        if j: m-=term(b,a,powers[j-1])/2
        if j>1: m+=term(b,b,powers[j-2])
        residual.append(m)
    assert all(r.is_zero_matrix for r in residual[:3])
    d=2**(n-2)
    local=Matrix(4,4,lambda i,j: sum(residual[3][i*d+t,j*d+t] for t in range(d))/2**n)
    assert not local.is_zero_matrix
    print(n,max(map(abs, local)))
