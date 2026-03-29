import sys
import os

sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), '..')))

from helper import generate_response, print_block

print("\n🔹 JSON PROMPTING (STRUCTURED OUTPUT)\n")

prompt = """
Role:
You are a data analyst expert.

Task:
Provide key skills required for a Data Analyst.

Constraints:
- Exactly 5 skills
- Each skill must include name and description

Output Format (STRICT JSON):
{
  "skills": [
    {
      "name": "skill_name",
      "description": "short explanation"
    }
  ]
}

Important:
- Do NOT add extra text
- Do NOT explain anything outside JSON
- Return only valid JSON
"""

response = generate_response(prompt)

print_block("JSON Prompt", prompt)
print_block("Model Response", response)