# 🚀 AI Resume Analyzer (Skill Extractor + Job Matcher)

This project is an AI-powered web application that extracts skills from resumes and matches them with job descriptions using advanced Prompt Engineering techniques.

It demonstrates how Large Language Models (LLMs) can be used to build real-world intelligent systems.

---

# 🧠 Project Overview

This system performs:

### 1️⃣ Skill Extraction
- Extracts technical skills from resume text
- Categorizes skills (Programming / Tool / Analysis)
- Assigns skill levels
- Outputs structured JSON

### 2️⃣ Job Matching
- Compares resume with job description
- Calculates match score
- Identifies:
  - ✅ Matched skills
  - ❌ Missing skills

---

# 🔥 Prompt Engineering Techniques Used

This project was built step-by-step using multiple prompting techniques:

---

## 1. Zero-Shot Prompting
- Direct instruction without examples
- Used for basic responses

---

## 2. One-Shot Prompting
- Provided one example to guide output format

---

## 3. Few-Shot Prompting
- Multiple examples used to improve consistency

---

## 4. Multi-Shot Prompting
- Controlled variations and improved pattern learning

---

## 5. Chain-of-Thought (CoT)
- Encouraged step-by-step reasoning
- Improved logical accuracy

---

## 6. Zero-Shot CoT
- Used "Let's think step by step"
- Improved reasoning without examples

---

## 7. System / User Role Prompting
- Defined model behavior using roles
- Improved tone and clarity

---

## 8. Prompt Structuring
- Used clear sections:
  - Role
  - Task
  - Constraints
  - Output Format
- Improved control and consistency

---

## 9. Prompt Versioning
- Iteratively improved prompts (v1 → v2 → v3)
- Compared outputs to optimize performance

---

## 10. JSON Prompting (Structured Output)
- Forced model to return machine-readable JSON
- Enabled integration with systems

---

## 11. Prompt Design Patterns
- Combined multiple techniques:
  - Role + Instruction + Constraints + Format
- Achieved production-level prompts

---

## 12. Prompt Tuning vs Instruction Tuning
- Understood difference between:
  - Improving prompts (user level)
  - Improving model training (system level)

---

# 🧠 How These Techniques Are Used in This Project

- Structured prompts ensure consistent output
- JSON prompting enables parsing and UI integration
- Role-based prompts improve response quality
- Design patterns combine multiple techniques for reliability
- Response cleaning handles real-world LLM inconsistencies

---

# ⚙️ Technologies Used

- Python
- Streamlit (UI)
- Pandas
- Gemini API (LLM)
- Prompt Engineering

---

# 📂 Project Structure
prompt-engineering/
│
├── app.py # Streamlit UI
├── helper.py # API handling
├── prompt_techniques/
│ ├── skill_extractor_pro.py # Core AI logic
│ └── (all prompt experiments)
│
├── prompts/ # Prompt documentation
├── .env
├── .gitignore
├── README.md



---

# 🚀 How It Works

1. User enters resume + job description
2. Structured prompt sent to LLM
3. LLM returns JSON output
4. System cleans response (handles ```json issue)
5. JSON is parsed and displayed in UI

---

# 🛠️ Setup Instructions

## 1️⃣ Clone Repo

git clone <your-repo-link>
cd prompt-engineering


## 2️⃣ Install Dependencies

pip install -r requirements.txt


## 3️⃣ Add API Key
Create `.env` file:

GEMINI_API_KEY=your_api_key_here


---

## ▶️ Run App

streamlit run app.py


---

# 🧪 Example

### Resume:

I know SQL, Python, Excel and worked on dashboards.


### Job Description:

Looking for Data Analyst with SQL, Python, Tableau, and Statistics.


---

# 📊 Output

- Match Score: 50%
- Matched Skills: SQL, Python
- Missing Skills: Tableau, Statistics

---

# 🔥 Key Challenges Solved

### ❌ Problem
LLM returned:
```json
{...}
✅ Solution
Implemented response cleaning
Ensured valid JSON parsing

🚀 Future Improvements
Skill recommendations
Job role prediction
Deployment (Streamlit Cloud)
Database integration