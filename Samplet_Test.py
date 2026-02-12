
from scipy import stats

print("=== Small Sample t-Test for Difference of Means ===")

# -----------------------------------------------
# Example: Marks scored by two groups of students
# -----------------------------------------------
group_A = [82, 88, 90, 85, 87]   # Sample 1
group_B = [78, 75, 80, 74, 77]   # Sample 2

# Step 1: Perform independent t-test using SciPy
t_stat, p_value = stats.ttest_ind(group_A, group_B)

# Step 2: Display calculated values
print(f"\nGroup A Marks: {group_A}")
print(f"Group B Marks: {group_B}")
print(f"\nt-statistic = {t_stat:.3f}")
print(f"p-value = {p_value:.3f}")

# Step 3: Decision rule (significance level = 0.05)
alpha = 0.05
if p_value < alpha:
    print("\n Reject H0 → There is a significant difference in the means of the two groups.")
else:
    print("\n Fail to reject H0 → No significant difference between the two group means.")

# -----------------------------------------------
# Step 4: Interpretation
# -----------------------------------------------
print("\n--- INTERPRETATION ---")
print("H₀ : μ₁ = μ₂  (There is no significant difference between the two groups)")
print("H₁ : μ₁ ≠ μ₂  (There is a significant difference between the two groups)")
print("Decision is based on the p-value compared to α = 0.05.")


'''
=============    OUTPUT :-  ================

Microsoft Windows [Version 10.0.26200.7171]
(c) Microsoft Corporation. All rights reserved.

C:\Users\Study\SY\Academics>python -u "c:\Users\Study\SY\Academics\AM\Samplet_Test.py"
=== Small Sample t-Test for Difference of Means ===

Group A Marks: [82, 88, 90, 85, 87]
Group B Marks: [78, 75, 80, 74, 77]

t-statistic = 5.543
p-value = 0.001

 Reject H0 → There is a significant difference in the means of the two groups.

--- INTERPRETATION ---
H₀ : μ₁ = μ₂  (There is no significant difference between the two groups)
H₁ : μ₁ ≠ μ₂  (There is a significant difference between the two groups)
Decision is based on the p-value compared to α = 0.05.

C:\Users\Study\SY\Academics>

'''



# from scipy import stats

# group_A = [82, 88, 90, 85, 87]  
# group_B = [78, 75, 80, 74, 77]

# t_stat,p_val=stats.ttest_ind(group_A,group_B)

# print(t_stat)
# print(p_val)

# alpa=0.05

# if p<alpa:
#     print("Null Hypo is rejected")
# else:
#     print("Null hypo failed to reject")