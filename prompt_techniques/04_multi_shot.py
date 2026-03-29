import sys
import os

# Fix import path
sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), '..')))

from helper import generate_response, print_block

print("\n🔹 MULTI-SHOT PROMPTING\n")

prompt = """
Example 1 (Short Answer):
Question: What are the key skills required for a Web Developer?
Answer: HTML, CSS, JavaScript, Git, Problem-solving

Example 2 (Numbered List):
Question: What are the key skills required for a Graphic Designer?
Answer:
1. Adobe Photoshop
2. Illustrator
3. Creativity
4. Typography
5. Communication

Example 3 (Brief Explanation):
Question: What are the key skills required for a Content Writer?
Answer:
- Writing skills: Ability to create clear content
- SEO: Optimize for search engines
- Research: Gather accurate information
- Creativity: Engage readers
- Editing: Improve quality

Now answer this in a **numbered list format with short explanations**:

Question: What are the key skills required for a Data Analyst?
Answer:
"""

response = generate_response(prompt)

print_block("Multi Shot Prompt", prompt)
print_block("Model Response", response)