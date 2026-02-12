import numpy as np
import matplotlib.pyplot as plt

coin_outcomes = ["H", "T"]


sample_space = [(x, y) for x in coin_outcomes for y in coin_outcomes]


joint_pmf = {}
for (x, y) in sample_space:
    joint_pmf[(x, y)] = 1/4


pmf_matrix = np.zeros((2, 2))  

for i, x in enumerate(coin_outcomes):
    for j, y in enumerate(coin_outcomes):
        pmf_matrix[i, j] = joint_pmf[(x, y)]


plt.figure(figsize=(6,5))
plt.imshow(pmf_matrix, cmap="Blues", interpolation="nearest")


for i in range(2):
    for j in range(2):
        plt.text(j, i, f"{pmf_matrix[i,j]:.3f}", ha='center', va='center', color='black')

plt.title("Joint Probability Mass Function (2 Coins)")
plt.xlabel("Coin 2")
plt.ylabel("Coin 1")
plt.xticks(np.arange(2), coin_outcomes)
plt.yticks(np.arange(2), coin_outcomes)
plt.colorbar(label="Probability")
plt.show()
