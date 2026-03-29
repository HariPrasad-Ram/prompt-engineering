import sys
import os

# Fix import path
sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), '..')))

from helper import generate_response, print_block

print("\n🔹 CHAIN OF THOUGHT PROMPTING\n")

prompt = """
A company has sales data for 3 months:

January: 100 units  
February: 150 units  
March: 200 units  

Question: "What is total and average of 100, 150, 200?"

Think step by step before giving the final answer.
"""

response = generate_response(prompt)

print_block("Chain of Thought Prompt", prompt)
print_block("Model Response", response)