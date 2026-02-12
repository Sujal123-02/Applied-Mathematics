import math

def compute_eigen_2x2(matrix):
    a=matrix[0][0]
    b=matrix[0][1]
    c=matrix[1][0]
    d=matrix[1][1]
    trace=a+d
    determinant=a*d-b*c
    discriminant = trace**2 -4*determinant
    if discriminant<0:
        print("Complex eigenvalue , not supported here.")
        return None,None
    sqrt_disc=math.sqrt(discriminant)
    lambda1=(trace + sqrt_disc)/2
    lambda2=(trace-sqrt_disc)/2

    def find_vector(lam):
        v1=-(b)/(a-lam) if a-lam !=0 else 1
        return [1,v1]
        

    eigenvector1=find_vector(lambda1)
    eigenvector2=find_vector(lambda2)
    return [lambda1,lambda2],[eigenvector1,eigenvector2]


def inverse_2x2(M):
    a,b=M[0]
    c,d=M[1]
    det=a*d-b*c
    if det==0:
        print("Matrix is singular, cannot invert.")
    inv=[[ d/det, -b/det],
         [-c/det,  a/det]]
    return inv

def matmul(A,B):
    return [[sum(A[i][k]*B[k][j] for k in range(len(B))) for j in range(len(B[0]))] for i in range(len(A))]


A=[[8,-4],
  [2,2]]

eigenvalues,eigenvectors=compute_eigen_2x2(A)
print("Eigenvalues: ",eigenvalues)
print("Eigenvectors:",eigenvectors)
P=[[eigenvectors[0][0],eigenvectors[1][0]],
   [eigenvectors[0][1],eigenvectors[1][1]]]
print("Matrix P:",P)


P_inv=inverse_2x2(P)
print("P inverse:",P_inv)


D=[[eigenvalues[0],0],
   [0,eigenvalues[1]]]
print("Diagonal D:",D)