import sys
import os

# Fix import path
sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), '..')))

from helper import generate_response, print_block

print("\n🔹 ZERO SHOT PROMPTING\n")

# 🔥 Pure zero-shot (no guidance, no format)
prompt = "What is total and average of 120, 80, 100?"

response = generate_response(prompt)

print_block("Zero Shot Prompt", prompt)
print_block("Model Response", response)