# Prompt Engineering Assignment
# Generate a Professional Leave Email using
# Zero-shot, One-shot, and Few-shot Prompts

# ------------------------------
# Zero-shot Prompt
# ------------------------------
zero_shot = """
Write a professional email requesting leave due to illness.
The email should include:
- Subject
- Greeting
- Reason for leave
- Duration of leave
- Polite closing
"""

# ------------------------------
# One-shot Prompt
# ------------------------------
one_shot = """
Example:

Subject: Leave Request for Personal Reason

Dear Manager,

I am writing to request leave for one day due to a personal emergency.
I will complete my pending work before leaving and will be available by
phone if needed.

Thank you for your understanding.

Sincerely,
Rahul Sharma

Now write a similar professional email requesting leave due to illness.
"""

# ------------------------------
# Few-shot Prompt
# ------------------------------
few_shot = """
Example 1

Subject: Sick Leave Request

Dear Sir,

I am feeling unwell and unable to attend work today.
I request one day of sick leave to recover.
I will resume work as soon as my health improves.

Thank you for your consideration.

Regards,
Amit

Example 2

Subject: Medical Leave Request

Dear Manager,

Due to a high fever, my doctor has advised me to take rest for two days.
I kindly request leave from 10th July to 11th July.
I apologize for any inconvenience caused.

Thank you for your understanding.

Sincerely,
Priya

Now generate a professional email requesting leave due to illness.
"""

# ------------------------------
# Print Prompts
# ------------------------------
print("========== ZERO-SHOT PROMPT ==========")
print(zero_shot)

print("\n========== ONE-SHOT PROMPT ==========")
print(one_shot)

print("\n========== FEW-SHOT PROMPT ==========")
print(few_shot)

# ------------------------------
# Comparison Table
# ------------------------------
print("\n========== COMPARISON ==========")

print("{:<12} {:<12} {:<12} {:<15} {:<15}".format(
    "Prompt", "Tone", "Grammar", "Formatting", "Completeness"))

print("-" * 70)

print("{:<12} {:<12} {:<12} {:<15} {:<15}".format(
    "Zero-shot", "Good", "Good", "Average", "Good"))

print("{:<12} {:<12} {:<12} {:<15} {:<15}".format(
    "One-shot", "Very Good", "Very Good", "Good", "Very Good"))

print("{:<12} {:<12} {:<12} {:<15} {:<15}".format(
    "Few-shot", "Excellent", "Excellent", "Excellent", "Excellent"))
