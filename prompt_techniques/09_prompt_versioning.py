import sys
import os

sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), '..')))

from helper import generate_response, print_block

print("\n🔹 PROMPT VERSIONING\n")

# 🔹 Version 1 (basic)
prompt_v1 = """
Explain the key skills required for a Data Analyst.
"""

# 🔹 Version 2 (structured)
prompt_v2 = """
Role: You are a data analyst expert.

Task: List key skills required for a Data Analyst.

Constraints:
- Maximum 5 points
- Keep it concise

Output Format:
- Numbered list
"""

# 🔹 Version 3 (optimized)
prompt_v3 = """
Role: You are a senior data analyst and mentor.

Task: List the most important skills required for a Data Analyst.

Constraints:
- Exactly 5 points
- Each point must have 1-line explanation
- Keep language simple

Output Format:
1. Skill – Explanation
"""

# Generate responses
response_v1 = generate_response(prompt_v1)
response_v2 = generate_response(prompt_v2)
response_v3 = generate_response(prompt_v3)

# Print results
print_block("Prompt V1", prompt_v1)
print_block("Response V1", response_v1)

print_block("Prompt V2", prompt_v2)
print_block("Response V2", response_v2)

print_block("Prompt V3", prompt_v3)
print_block("Response V3", response_v3)