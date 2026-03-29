import sys
import os

# Fix import path
sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), '..')))

from helper import generate_response, print_block

print("\n🔹 AI SKILL EXTRACTOR\n")

# 🔥 User input (you can change this)
user_input = """
I have experience in SQL, Python, Excel, and Power BI.
I also worked on data cleaning and dashboards.
"""

# 🔥 Structured + JSON prompt
prompt = f"""
Role:
You are an AI system that extracts skills from text.

Task:
Extract all relevant technical skills from the given input.

Input:
{user_input}

Constraints:
- Extract only technical/data-related skills
- Maximum 6 skills
- Do not include duplicates

Output Format (STRICT JSON):
{{
  "skills": [
    {{
      "name": "skill_name",
      "category": "tool/programming/analysis"
    }}
  ]
}}

Important:
- Return ONLY valid JSON
- No explanation
"""

response = generate_response(prompt)

print_block("User Input", user_input)
print_block("Extracted Skills (JSON)", response)