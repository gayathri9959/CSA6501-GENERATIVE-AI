# Prompt Engineering Assignment
# Generate a Promotional Social Media Post for an AI Workshop

# -----------------------------
# Zero-shot Prompt
# -----------------------------
zero_shot = """
Create a professional and engaging social media post promoting an AI Workshop.
The post should include:
- Workshop title
- Date and time
- Key topics
- Call to action
- Relevant hashtags
"""

# -----------------------------
# One-shot Prompt
# -----------------------------
one_shot = """
Example:

Event: Python Programming Workshop

Social Media Post:
🚀 Join our Python Programming Workshop and kickstart your coding journey!
📅 Date: 20 August 2026
🕒 Time: 10:00 AM
📍 Venue: ABC College Auditorium

Learn Python basics, real-world projects, and career opportunities.

👉 Register today! Limited seats available.

#Python #Coding #Workshop #Programming

Now create a similar promotional social media post for an AI Workshop.
"""

# -----------------------------
# Few-shot Prompt
# -----------------------------
few_shot = """
Example 1

Event: Web Development Workshop

Social Media Post:
🌐 Build modern websites with HTML, CSS, and JavaScript!
📅 Date: 15 September 2026
🕒 Time: 11:00 AM
📍 Venue: XYZ College

Register now and improve your web development skills.

#WebDevelopment #HTML #CSS #JavaScript

--------------------------------------------------

Example 2

Event: Data Science Workshop

Social Media Post:
📊 Explore the world of Data Science!
Learn Python, Data Analysis, and Machine Learning from experts.
📅 Date: 25 September 2026
🕒 Time: 2:00 PM

Don't miss this opportunity!

#DataScience #MachineLearning #Python

--------------------------------------------------

Now create a professional social media post promoting an AI Workshop.
Include:
- Attractive opening
- Workshop details
- Benefits of attending
- Call to action
- Relevant hashtags
"""

# -----------------------------
# Display Prompts
# -----------------------------
print("========== ZERO-SHOT PROMPT ==========")
print(zero_shot)

print("\n========== ONE-SHOT PROMPT ==========")
print(one_shot)

print("\n========== FEW-SHOT PROMPT ==========")
print(few_shot)
