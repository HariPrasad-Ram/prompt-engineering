import sys
import os

# Fix import path
sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), '..')))

from helper import generate_response, print_block

print("\n🔹 ONE SHOT PROMPTING\n")

# 🔥 One-shot example included
prompt = """
Example:
Question: What are the key skills required for a Web Developer?
Answer:
1. HTML
2. CSS
3. JavaScript
4. Git
5. Problem-solving

Now answer this:

Question: What are the key skills required for a Data Analyst?
Answer:
"""

response = generate_response(prompt)

print_block("One Shot Prompt", prompt)
print_block("Model Response", response)