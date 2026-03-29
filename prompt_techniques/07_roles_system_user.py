import sys
import os

sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), '..')))

from helper import generate_response, print_block

print("\n🔹 SYSTEM / USER ROLE PROMPTING\n")

prompt = """
System: You are a senior data analyst and a great teacher. Explain concepts simply.

User: What are the key skills required for a Data Analyst?

Assistant:
"""

response = generate_response(prompt)

print_block("Role-based Prompt", prompt)
print_block("Model Response", response)