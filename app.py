import streamlit as st
import pandas as pd
from prompt_techniques.skill_extractor_pro import extract_skills, match_skills

st.set_page_config(page_title="AI Skill Extractor", layout="centered")

st.title("🚀 AI Skill Extractor + Job Matcher")

# 🔹 Resume Input
st.subheader("📄 Resume")
resume_input = st.text_area("Paste Resume", height=150)

# 🔹 Job Description Input
st.subheader("💼 Job Description")
jd_input = st.text_area("Paste Job Description", height=150)

# 🔹 Buttons
col1, col2 = st.columns(2)

# ---------------- SKILL EXTRACTION ----------------
with col1:
    if st.button("Extract Skills"):
        if resume_input.strip() == "":
            st.warning("Enter resume text")
        else:
            result = extract_skills(resume_input)

            if "skills" in result:
                df = pd.DataFrame(result["skills"])
                st.subheader("📊 Extracted Skills")
                st.dataframe(df)
            else:
                st.error("Error parsing skills")
                st.text(result)

# ---------------- JOB MATCHING ----------------
with col2:
    if st.button("Match Job"):
        if resume_input.strip() == "" or jd_input.strip() == "":
            st.warning("Enter both resume and job description")
        else:
            match = match_skills(resume_input, jd_input)

            if "match_score" in match:
                st.subheader("📈 Match Result")

                st.metric("Match Score", f"{match['match_score']}%")

                st.write("✅ Matched Skills:", match["matched_skills"])
                st.write("❌ Missing Skills:", match["missing_skills"])
            else:
                st.error("Error parsing match result")
                st.text(match)