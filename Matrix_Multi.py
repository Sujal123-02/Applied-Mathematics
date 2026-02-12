def inputmat(r, c):
    mat = []
    for i in range(r):
        row = []
        for j in range(c):
            d = int(input(""))
            row.append(d)
        mat.append(row)
    return mat

def printmat(m):
    for i in range(len(m)):
        for j in range(len(m[0])):
            print(m[i][j], end=" ")
        print()

def promat(m1, m2):
    m = []
    for i in range(len(m1)):
        row = []
        for j in range(len(m2[0])):
            res = 0
            for k in range(len(m2)):
                res = res + m1[i][k] * m2[k][j]
            row.append(res)
        m.append(row)
    return m

# Main code
A = []
B = []

r = int(input("No of rows: "))
c = int(input("No of columns: "))

print("Enter Matrix A:")
A = inputmat(r, c)

print("Enter Matrix B:")
B = inputmat(r, c)

print("Matrix 1:")
printmat(A)

print("Matrix 2:")
printmat(B)

C = promat(A, B)

print("Multiplication")
printmat(C)