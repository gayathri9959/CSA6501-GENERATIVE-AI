# Prompt Engineering Assignment
# Topic: Applications of Artificial Intelligence in Healthcare

# -------------------------
# Zero-shot Prompt
# -------------------------
zero_shot = """
Write a 200-word blog on the topic "Applications of Artificial Intelligence in Healthcare."
The blog should be informative, easy to understand, and include an introduction,
key applications, benefits, and a conclusion.
"""

print("========== ZERO-SHOT PROMPT ==========")
print(zero_shot)

# -------------------------
# One-shot Prompt
# -------------------------
one_shot = """
Example:

Topic: Benefits of Online Education

Blog:
Online education has transformed learning by making education accessible from anywhere.
Students can attend classes online, access study materials, and interact with teachers.
It offers flexibility, reduces travel costs, and allows self-paced learning.
As technology continues to improve, online education will become even more effective.

Now write a similar 200-word blog on:
"Applications of Artificial Intelligence in Healthcare."
"""

print("\n========== ONE-SHOT PROMPT ==========")
print(one_shot)

# -------------------------
# Few-shot Prompt
# -------------------------
few_shot = """
Example 1

Topic: Importance of Renewable Energy

Blog:
Renewable energy sources such as solar and wind reduce pollution,
protect the environment, and provide sustainable power for future generations.

Example 2

Topic: Role of Cloud Computing

Blog:
Cloud computing allows users to store data online, access applications from anywhere,
and improve collaboration while reducing infrastructure costs.

Now write a well-structured 200-word blog on:
"Applications of Artificial Intelligence in Healthcare."

The blog should include:
1. Introduction
2. Major Applications
3. Benefits
4. Challenges
5. Conclusion
"""

print("\n========== FEW-SHOT PROMPT ==========")
print(few_shot)
