import matplotlib.pyplot as plt
import numpy as np
import math

def fact(n):
    if n==1 or n==0:
        return 1
    else:
        return n*fact(n-1)
    
#x=int(input("Enter number : "))
# print("Factorial is ",fact(x))

n=int(input("Enter the Number of trials : "))
prob=[]
p=float(input("Enter the probability of Sucess : "))
mean=n*p

# poisson_dist=[(math.exp(-(mean))*mean**x)/fact(x) for x in range(n+1)]




for x in range(n+1):
    a=(math.exp(-(mean))*mean**x)/fact(x)
    prob.append(a)
    print("Probability of X=[",x,"] is : ",prob[x])
num=np.arange(n+1)
print(num)
plt.bar(num,prob)
plt.title('Poisson Distribution')
plt.xlabel('No. of Trials')
plt.ylabel('Probability')
plt.show()
S=0
for X in range(n+1):
    S+=num[x]*prob[x]
print("Expected Values : ",S)
