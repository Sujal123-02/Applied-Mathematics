import matplotlib.pyplot as plt
import numpy as np

def fact(n):
    if n==1 or n==0:
        return 1
    else:
        return n*fact(n-1)
    
# x=int(input("Enter number : "))
# print("Factorial is ",fact(x))

n=int(input("Enter the Number of trials : "))
prob=[]
p=float(input("Enter the probability of Sucess : "))
q=float(1-p)
for r in range(n+1):
    t=fact(n)/(fact(n-r)*fact(r))
    a=t*(p**r) * (q**(n-r))
    prob.append(a)
    print("Probability of X=[",r,"] is : ",prob[r])
num=np.arange(n+1)
print(num)
plt.bar(num,prob)
plt.title('Binomial Distribution')
plt.xlabel('No. of Trials')
plt.ylabel('Probability')
plt.show()
S=0
for r in range(n+1):
    S+=num[r]*prob[r]
print("Expected Values : ",S)







# import numpy as np
# import matplotlib.pyplot as plt
# import math

# def fact(r):
#     if r==0 or r==1:
#         return 1
#     else:
#         return r*fact(r-1)
    
# n=5
# p=0.5
# q=0.5
# prob=[]

# for r in range(n+1):
#     t=fact(n)/(fact(n-r)*fact(r))
#     a=t*p**r*q**(n-r)
#     prob.append(a)

# num=np.arange(n+1)

# plt.bar(num,prob)
# plt.show()










# import numpy as np
# import matplotlib.pyplot as plt

# def fact(n):
#     if n==0 or n==1:
#         return 1
#     else:
#         return n*fact(n-1)

# n=int(input(""))
# prob=[]
# p=float(input())
# for  r in range(n+1) :
#     q=1-p    
#     t=fact(n)/(fact(n-r)*fact(r))
#     a=t*p**r*q**(n-r)
#     prob.append(a)
# num=np.arange(n+1)

# plt.bar(num,prob)






# import numpy as np
# import matplotlib as plt
# import math

# def normal_dist(x,m,s):
#     coef=1/(s*math.sqrt(2*math.pi))
#     expo=math.exp(-0.5*((x-m)/s)**2)
#     return coef*expo

# m=input()
# s=input()

# x_values=np.linespace(-5,5,1000)
# n_values=[normal_dist(x,m,s) for x in x_values]

# plt.plot(x_values,n_values)

