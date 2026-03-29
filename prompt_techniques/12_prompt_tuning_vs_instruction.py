"""
Prompting Techniques
Example: Prompt Tuning vs Instruction Tuning (Visual Comparison)
"""

import sys
from pathlib import Path

# allow importing from project root
sys.path.append(str(Path(__file__).resolve().parent.parent))

from helper import generate_response, print_block


print("\n🔹 PROMPT TUNING vs INSTRUCTION STYLE\n")


# 🔴 VERSION 1 — BASIC PROMPT (No tuning)
prompt_v1 = """
Explain the difference between prompt engineering, prompt tuning, and instruction tuning.
"""


# 🟡 VERSION 2 — PROMPT TUNING (better instruction)
prompt_v2 = """
Explain the difference between prompt engineering, prompt tuning, and instruction tuning
for a beginner.

Use bullet points.
Keep it simple.
"""


# 🟢 VERSION 3 — STRUCTURED / INSTRUCTION STYLE
prompt_v3 = """
Role:
You are an AI teacher.

Task:
Explain the difference between prompt engineering, prompt tuning, and instruction tuning.

Constraints:
- Keep it simple
- Use exactly 4 sections
- Each section max 2 lines

Output Format:
1. Prompt Engineering
2. Prompt Tuning
3. Instruction Tuning
4. Simple Comparison
"""


# Generate responses
response_v1 = generate_response(prompt_v1)
response_v2 = generate_response(prompt_v2)
response_v3 = generate_response(prompt_v3)


# Print outputs clearly
print_block("🔴 Prompt V1 (No Tuning)", prompt_v1)
print_block("Response V1", response_v1, "red")

print_block("🟡 Prompt V2 (Prompt Tuned)", prompt_v2)
print_block("Response V2", response_v2, "yellow")

print_block("🟢 Prompt V3 (Instruction Style)", prompt_v3)
print_block("Response V3", response_v3, "green")


print("\n" + "=" * 70)
print("📌 FINAL UNDERSTANDING")
print("-" * 70)
print("Prompt engineering = writing better prompts as a user.")
print("Prompt tuning = training-time method where a learned prompt is optimized.")
print("Instruction tuning = training the model on many instruction-response examples.")
print("In real usage, we mostly do prompt engineering.")