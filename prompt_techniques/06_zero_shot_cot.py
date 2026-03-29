import sys
import os

# Fix import path
sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), '..')))

from helper import generate_response, print_block

print("\n🔹 ZERO-SHOT CHAIN-OF-THOUGHT\n")

prompt = """
A store sold the following items:

Item A: 120 units  
Item B: 80 units  
Item C: 100 units  

Question: What is the total number of units sold and the average per item?

Let's think step by step.
"""

response = generate_response(prompt)

print_block("Zero-Shot CoT Prompt", prompt)
print_block("Model Response", response)