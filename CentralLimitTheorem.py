import numpy as np
import matplotlib.pyplot as plt
from scipy.stats import norm

# ----------------------------
# Step 1: Generate a Non-Normal Population
# ----------------------------
# Using Exponential distribution (skewed, not normal)
population = np.random.exponential(scale=2.0, size=10000)

# ----------------------------
# Step 2: Define Sampling Parameters
# ----------------------------
sample_size = 20      # elements per sample
num_samples = 1000    # number of samples

# ----------------------------
# Step 3: Compute Sample Means
# ----------------------------
sample_means = []
for _ in range(num_samples):
    # Take a random sample of given size (with replacement)
    sample = np.random.choice(population, size=sample_size, replace=True)
    sample_means.append(np.mean(sample))

# ----------------------------
# Step 4: Plot Distributions
# ----------------------------
plt.figure(figsize=(12,6))

# (a) Plot Original Population
plt.subplot(1,2,1)
plt.hist(population, bins=50, color='skyblue', edgecolor='black', density=True)
plt.title("Original Population (Exponential)")
plt.xlabel("Value")
plt.ylabel("Probability Density")

# (b) Plot Sampling Distribution of Means
plt.subplot(1,2,2)
plt.hist(sample_means, bins=50, color='salmon', edgecolor='black', density=True)

# Compute mean & std of sample means
mean = np.mean(sample_means)
std = np.std(sample_means)

# Generate Normal Distribution curve (CLT prediction)
x = np.linspace(min(sample_means), max(sample_means), 1000)
pdf = norm.pdf(x, mean, std)

# Overlay the normal curve
plt.plot(x, pdf, 'r', linewidth=2, label="Normal Distribution (CLT Prediction)")
plt.title("Sampling Distribution of Means (CLT)")
plt.xlabel("Sample Mean")
plt.ylabel("Probability Density")
plt.legend()

plt.tight_layout()
plt.show()
