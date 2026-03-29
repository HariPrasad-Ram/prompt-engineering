import sys
import os

sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), '..')))

from helper import generate_response, print_block

print("\n🔹 PROMPT STRUCTURING BASICS\n")

prompt = """
Role:
You are a senior data analyst and a great teacher.

Task:
Explain the key skills required for a Data Analyst.

Constraints:
- Keep the answer concise
- Maximum 5 points
- Use simple language

Output Format:
- Numbered list with short explanation
"""

response = generate_response(prompt)

print_block("Structured Prompt", prompt)
print_block("Model Response", response)