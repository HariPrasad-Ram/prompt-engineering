import sys
import os

sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), '..')))

from helper import generate_response, print_block

print("\n🔹 PROMPT DESIGN PATTERNS\n")

prompt = """
Role:
You are a senior data analyst.

Instruction:
List the key skills required for a Data Analyst.

Constraints:
- Exactly 5 skills
- Each skill must have 1-line explanation

Output Format (JSON):
{
  "skills": [
    {
      "name": "skill",
      "description": "explanation"
    }
  ]
}
"""

response = generate_response(prompt)

print_block("Pattern-based Prompt", prompt)
print_block("Model Response", response)