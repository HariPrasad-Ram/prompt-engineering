import json
from helper import generate_response


# 🔧 CLEAN JSON RESPONSE (VERY IMPORTANT)
def clean_json_response(response):
    response = response.strip()

    # Remove markdown ```json ``` if present
    if response.startswith("```"):
        response = response.replace("```json", "")
        response = response.replace("```", "")

    return response.strip()


# 🔥 SKILL EXTRACTION FUNCTION
def extract_skills(text):
    prompt = f"""
    Role:
    You are an AI system that extracts skills from text.

    Task:
    Extract technical skills from the input.

    Input:
    {text}

    Constraints:
    - Max 8 skills
    - No duplicates
    - Only data/tech-related skills

    Output Format (STRICT JSON):
    {{
      "skills": [
        {{
          "name": "skill",
          "category": "Programming/Tool/Analysis",
          "level": "Beginner/Intermediate/Advanced"
        }}
      ]
    }}

    Important:
    Return ONLY JSON.
    """

    response = generate_response(prompt)

    # ✅ Clean response before parsing
    response = clean_json_response(response)

    try:
        return json.loads(response)
    except:
        return {"error": "Invalid JSON", "raw": response}


# 🔥 JOB MATCHING FUNCTION
def match_skills(resume_text, job_description):
    prompt = f"""
    Role:
    You are an AI system that compares resume skills with job requirements.

    Task:
    Compare the resume with job description.

    Resume:
    {resume_text}

    Job Description:
    {job_description}

    Constraints:
    - Match based on skills
    - Score between 0 to 100

    Output Format (STRICT JSON):
    {{
      "match_score": number,
      "matched_skills": ["skill1", "skill2"],
      "missing_skills": ["skill1", "skill2"]
    }}

    Important:
    Return ONLY JSON.
    """

    response = generate_response(prompt)

    # ✅ Clean response before parsing
    response = clean_json_response(response)

    try:
        return json.loads(response)
    except:
        return {"error": "Invalid JSON", "raw": response}