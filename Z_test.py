# ****** Import Required Libraries ******
import numpy as np
from scipy.stats import norm

# ****** Z-Test Function Definition ******
def z_test(data_points, hypothesized_mean, std=None, significance_level=0.05, test_type='two-sided'):
    data_points = np.array(data_points)
    sample_size = len(data_points)
    sample_mean = np.mean(data_points)

    if std is None:
        std = np.std(data_points, ddof=1)

    # Calculate Z-score using formula: (x̄ - μ) / (σ / √n)
    z_score = (sample_mean - hypothesized_mean) / (std / np.sqrt(sample_size))

    # Calculate p-value Based on Test Type
    if test_type == 'two-sided':
        p_val = 2 * (1 - norm.cdf(abs(z_score)))
    elif test_type == 'greater':
        p_val = 1 - norm.cdf(z_score)
    elif test_type == 'less':
        p_val = norm.cdf(z_score)
    else:
        raise ValueError("test_type must be 'two-sided', 'less', or 'greater'")

    # Determine whether to reject the null hypothesis
    reject_null = p_val < significance_level

    # Return results in a dictionary
    return {
        "Sample Mean": sample_mean,
        "Hypothesized Mean": hypothesized_mean,
        "Z-Score": z_score,
        "p-value": p_val,
        "Conclusion": "Reject H0" if reject_null else "Fail to Reject H0"
    }

# Sample Data and Hypothesis
dataset = [75, 56, 84, 25, 99, 88, 84, 83, 75, 64, 48, 45]
mu_hypothesis = 50
alpha_val = 0.05

# ****** Run Z-Test and Display Results ******
test_result = z_test(dataset, mu_hypothesis, std=None, significance_level=alpha_val, test_type='two-sided')
print("Sample Mean:", test_result["Sample Mean"])
print("Hypothesized Mean:", test_result["Hypothesized Mean"])
print("Z-Score:", test_result["Z-Score"])
print("p-value:", test_result["p-value"])
print("Conclusion:", test_result["Conclusion"])


'''
===============     OUTPUT :-  =====================
Microsoft Windows [Version 10.0.26200.7171]
(c) Microsoft Corporation. All rights reserved.

C:\Users\Study\SY\Academics>python -u "c:\Users\Study\SY\Academics\AM\Z_test.py"
Sample Mean: 68.83333333333333
Hypothesized Mean: 50
Z-Score: 3.022309796574583
p-value: 0.002508536744805223
Conclusion: Reject H0

C:\Users\Study\SY\Academics>
'''






# import numpy as np
# from scipy.stats import norn

# def z_test(smaple_data,hypo_mean,std=None,significance_level=0.05,test_type="two tail "):
#     sample_data=np.array(sample_data)
#     sample_size=len(sample_data)
#     sample_mean=np.mean(sample_data)

#     if std is None:
#         std=np.std(sample_data,ddof=10)

#     z_score=(sample_mean-hypo_mean)/(std/np.sqrt(sample_size))

#     if test_type=="two tail":
#         p_val=2*(1-norm.cdf(abs(z_score)))
#     elif test_type=="greater inr tail":
#         p_val=1-norm.cdf(abs(z_score))
#     elif test_type=="Leser one tail":
#         p_val=norm.cdf(abs(z_score))
#     else:
#         print("Error")

#     reject_null=p_val<significance_level

#     return{
#         "Sample mean":sample_mean,
#         "Hypothetical ": hypo_mean,

#         }

# import numpy as np
# from scipy.stats import norm
# import math

# def z_test(sample_points,null_hypo,sample_mean,std=None,significance=0.05,test_type="two tail"):
#     sample_points=np.array(sample_points)
#     sample_mean=np.mean(sample_points)
#     sample_size=len(sample_points)

#     if std==None:
#         std=np.std(sample_points,ddof=1)
    
#     z_score=(sample_mean-null_hypo)/(std/math.sqrt(sample_size))

#     if test_type=="two tail":
#         p_val=2*(1-norm.cdf(abs(z_score)))
#     elif test_type=="greater one tail":
#         p_val=1-norm.cdf(z_score)
#     elif test_type=="less one tail":
#         p_val=norm.cdf(z_score)
#     else:
#         print("Error")
    
#     rejext_null= p_val<significance
#     return{
#         "Sample Mean=":sample_mean,
#         "Null Hypo =":null_hypo,
#         "Z score":z_score,
#         "p val":p_val,
#         "Conclusion":"Reject hypo" if rejext_null else "Fail reject null hypo"}

# sample_points=[100,200]
# null_hypo=50
# alpha=0.05

# result=z_test(sample_points,null_hypo,std=None,significance=alpha,test_type="two tail")
# print("Conclusion is ",result["Conclusion"])