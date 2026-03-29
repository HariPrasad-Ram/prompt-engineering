# AI Skill Extractor

## Objective
Extract technical skills from user input using structured prompting and JSON output.

---

## Input Example

I have experience in SQL, Python, Excel, and Power BI.
I also worked on data cleaning and dashboards.

---

## Prompt Structure

Role:
You are an AI system that extracts skills from text.

Task:
Extract all relevant technical skills.

Constraints:
- Only technical skills
- Max 6 skills
- No duplicates

Output Format (JSON):
{
  "skills": [
    {
      "name": "skill_name",
      "category": "tool/programming/analysis"
    }
  ]
}

---

## Output Example

{
  "skills": [
    {"name": "SQL", "category": "database"},
    {"name": "Python", "category": "programming"},
    {"name": "Excel", "category": "tool"}
  ]
}

---

## Key Learnings

- Structured prompts improve accuracy
- JSON output enables system integration
- Prompt design patterns improve consistency