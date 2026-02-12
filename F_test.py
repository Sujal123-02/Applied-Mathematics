# Practical 3 – Hypothesis Testing
# F-Test for Comparison of Variances

from scipy import stats

print("=== F-Test for Comparison of Variances ===")

# Example: Compare variance of test scores between two batches
batch_1 = [14, 15, 16, 15, 14, 13]
batch_2 = [10, 12, 11, 13, 12, 11]

var1 = stats.tvar(batch_1)
var2 = stats.tvar(batch_2)

F = var1 / var2 if var1 > var2 else var2 / var1
df1 = len(batch_1) - 1
df2 = len(batch_2) - 1

F_critical = stats.f.ppf(0.95, df1, df2)

print(f"Variance 1 = {var1:.3f}, Variance 2 = {var2:.3f}")
print(f"F = {F:.3f}, Critical F = {F_critical:.3f}")

if F > F_critical:
    print("Reject H0 → Variances are significantly different.")
else:
    print("Fail to reject H0 → No significant difference in variances.")


'''
================     OUTPUT :-      =======================

Microsoft Windows [Version 10.0.26200.7171]
(c) Microsoft Corporation. All rights reserved.

C:\Users\Study\SY\Academics>python -u "c:\Users\Study\SY\Academics\AM\F_test.py"
=== F-Test for Comparison of Variances ===
Variance 1 = 1.100, Variance 2 = 1.100
F = 1.000, Critical F = 5.050
Fail to reject H0 → No significant difference in variances.

C:\Users\Study\SY\Academics>

'''




# from scipy import stats

# batch_1 = [14, 15, 16, 15, 14, 13]
# batch_2 = [10, 12, 11, 13, 12, 11]

# var1=stats.tvar(batch_1)
# var2=stats.tvar(batch_2)

# F=var1/var2 if var1>var2 else var2/var1

# df1=len(batch_1)-1
# df2=len(batch_2)-1

# F_critical=stats.f.ppf(0.95,df1,df2)

# if F>F_critical:
#     print("Hypo rejected")
# else:
#     print("Hypo is fail to reject")