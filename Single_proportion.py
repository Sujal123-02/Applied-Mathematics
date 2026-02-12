# Practical 3 – Hypothesis Testing
# Z-Test for Single Proportion

import math

print("=== Z-Test for Single Proportion ===")

# Example: Out of 1000 voters, 540 favor a candidate
# Claimed population proportion = 0.50

n = 1000
x = 540
p0 = 0.50
p_hat = x / n

Z = (p_hat - p0) / math.sqrt((p0 * (1 - p0)) / n)

print(f"Sample Proportion = {p_hat:.3f}, Z = {Z:.3f}")

if abs(Z) > 1.96:
    print("Reject H0 → Proportion significantly different from 0.5.")
else:
    print("Fail to reject H0 → No significant difference in proportion.")

'''
    ====================      OUTPUT:-     =================

    C:\Users\Study\SY\Academics>python -u "c:\Users\Study\SY\Academics\AM\Single_proportion.py"
=== Z-Test for Single Proportion ===
Sample Proportion = 0.540, Z = 2.530
Reject H0 → Proportion significantly different from 0.5.


 '''

















# import math

# n=1000
# x=540
# p0=0.50

# p_hat=x/n

# z=(p_hat-p0)/math.sqrt((p0(1-p0))/n)

# if abs(z)>1.96:
#     print("Hypo is rejected")
# else:
#     print("Hypo is failed to reject")   