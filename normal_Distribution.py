import math
import numpy as np
import matplotlib.pyplot as plt

def normal_dist(x,m,s):
    coeff=1/(s*math.sqrt(2*math.pi))
    expo=math.exp(-(0.5*((x-m)/s)**2))
    return coeff*expo

m=float(input("Enter the mean :"))
s=float(input("Enter the standard deviation :"))
x_values= np.linspace(-5,5,1000)
n_values=[normal_dist(x,m,s) for x in x_values]

plt.plot(x_values,n_values,label=f'N({m},{s}²)')
plt.title("Normal Distribution")
plt.xlabel("X")
plt.ylabel("Probability Density")
plt.grid(True)
plt.show() 






# import numpy as np
# import matplotlib.pyplot as plt
# import math

# def Norm_dist(x,m,s):

#     coeff=1/(s*math.sqrt(2*math.pi))
#     expo=math.exp(-0.5*((x-m)/s)**2)
#     return coeff*expo

# m=0
# s=1

# x_values=np.linspace(5,-5,1000)
# n_values=[Norm_dist(x,m,s) for x in x_values]
# plt.plot(x_values,n_values)
# plt.show()