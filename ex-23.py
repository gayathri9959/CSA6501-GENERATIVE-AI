# Prompt Engineering Assignment
# Summarize an article into 50 words using
# Zero-shot, One-shot, and Few-shot prompts

# --------------------------------------------------
# Article
# --------------------------------------------------
article = """
Artificial Intelligence (AI) is transforming various industries by automating tasks,
improving decision-making, and increasing efficiency. In healthcare, AI helps doctors
diagnose diseases, predict health risks, and personalize treatments. In education,
AI supports personalized learning and automated grading. Businesses use AI to analyze
customer behavior, improve marketing strategies, and optimize operations. Although AI
offers numerous advantages, challenges such as data privacy, ethical concerns, and job
displacement must be addressed to ensure responsible and beneficial use.
"""

# --------------------------------------------------
# Zero-shot Prompt
# --------------------------------------------------
zero_shot = f"""
Summarize the following article in exactly 50 words.

Article:
{article}
"""

# --------------------------------------------------
# One-shot Prompt
# --------------------------------------------------
one_shot = f"""
Example:

Article:
Online learning allows students to attend classes from anywhere. It provides flexibility,
reduces travel costs, and offers access to quality educational resources.

Summary (50 words):
Online learning enables flexible education by allowing students to study from anywhere.
It reduces travel costs, improves access to learning resources, and supports self-paced
education, making learning more convenient and accessible.

Now summarize the following article in exactly 50 words.

Article:
{article}
"""

# --------------------------------------------------
# Few-shot Prompt
# --------------------------------------------------
few_shot = f"""
Example 1

Article:
Renewable energy reduces pollution and helps protect the environment while providing
sustainable power.

Summary:
Renewable energy provides clean, sustainable power while reducing pollution and
protecting the environment. It supports long-term energy security and helps combat
climate change.

Example 2

Article:
Cloud computing enables users to store data online, access applications remotely,
and collaborate efficiently.

Summary:
Cloud computing allows remote data storage, easy application access, and better
team collaboration while reducing infrastructure costs and improving scalability.

Now summarize the following article in exactly 50 words.

Article:
{article}
"""

# --------------------------------------------------
# Print Prompts
# --------------------------------------------------
print("========== ZERO-SHOT PROMPT ==========")
print(zero_shot)

print("\n========== ONE-SHOT PROMPT ==========")
print(one_shot)

print("\n========== FEW-SHOT PROMPT ==========")
print(few_shot)

# --------------------------------------------------
# Comparison Table (Sample)
# --------------------------------------------------
print("\n========== COMPARISON ==========")
print("{:<12} {:<12} {:<15} {:<12}".format(
    "Prompt", "Accuracy", "Completeness", "Readability"))
print("-" * 55)
print("{:<12} {:<12} {:<15} {:<12}".format(
    "Zero-shot", "Good", "Moderate", "Good"))
print("{:<12} {:<12} {:<15} {:<12}".format(
    "One-shot", "Very Good", "Good", "Very Good"))
print("{:<12} {:<12} {:<15} {:<12}".format(
    "Few-shot", "Excellent", "Excellent", "Excellent"))
