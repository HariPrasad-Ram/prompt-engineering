# JSON Prompting

Role:
You are a data analyst expert.

Task:
Provide key skills required for a Data Analyst.

Constraints:
- Exactly 5 skills
- Each skill must include name and description

Output Format (STRICT JSON):
{
  "skills": [
    {
      "name": "skill_name",
      "description": "short explanation"
    }
  ]
}

Important:
- Do NOT add extra text
- Return only valid JSON