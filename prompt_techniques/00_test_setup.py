import sys
import os

# ✅ Fix import path
sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), '..')))

from helper import generate_response, print_block, debug_env

# 🔍 Check API
debug_env()

print("Starting test...\n")

prompt = "Explain what is Data Analyst in simple words"

response = generate_response(prompt)

print("Response received\n")

print_block("Test Prompt", prompt)
print_block("Model Response", response)