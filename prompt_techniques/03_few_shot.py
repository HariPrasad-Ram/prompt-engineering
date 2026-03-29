import sys
import os

# Fix import path
sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), '..')))

from helper import generate_response, print_block

print("\n🔹 FEW SHOT PROMPTING\n")

prompt = """
Example 1:
Question: What are the key skills required for a Web Developer?
Answer:
1. HTML
2. CSS
3. JavaScript
4. Git
5. Problem-solving

Example 2:
Question: What are the key skills required for a Graphic Designer?
Answer:
1. Adobe Photoshop
2. Illustrator
3. Creativity
4. Typography
5. Communication

Now answer this:

Question: What are the key skills required for a Data Analyst?
Answer:
"""

response = generate_response(prompt)

print_block("Few Shot Prompt", prompt)
print_block("Model Response", response)