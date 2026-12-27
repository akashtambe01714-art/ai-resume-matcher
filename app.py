import streamlit as st
from src.parser import extract_text_from_pdf
from src.matcher import calculate_similarity
from src.analyzer import analyze_skills

# Page setup
st.set_page_config(page_title="AI Resume & JD Matcher", page_icon="📄", layout="wide")

st.title("📄 AI Resume & Job Description Matcher (ATS Analyzer)")
st.markdown("Upload your **PDF Resume** and paste the **Job Description** to get an AI-powered ATS match score and skill gap analysis.")

st.divider()

# Input columns
col1, col2 = st.columns(2)

with col1:
    st.subheader("1. Upload Resume (PDF)")
    uploaded_file = st.file_uploader("Choose your resume PDF", type=["pdf"])

with col2:
    st.subheader("2. Paste Job Description")
    jd_text = st.text_area("Paste the target Job Description here...", height=200)

# Analyze Button
if st.button("🚀 Analyze Resume", type="primary", use_container_width=True):
    if not uploaded_file:
        st.warning("Please upload a PDF resume first.")
    elif not jd_text.strip():
        st.warning("Please paste a Job Description first.")
    else:
        with st.spinner("Analyzing resume with AI..."):
            # 1. Extract text from PDF
            resume_text = extract_text_from_pdf(uploaded_file)

            if not resume_text:
                st.error("Could not extract text from this PDF. Please upload a text-based PDF (not a scanned image).")
            else:
                # 2. Calculate AI Semantic Score & Skill Match
                semantic_score = calculate_similarity(resume_text, jd_text)
                skill_results = analyze_skills(resume_text, jd_text)
                skill_score = skill_results["skill_match_score"]

                # 3. Hybrid Final ATS Score (60% AI Meaning + 40% Exact Skills)
                final_score = round((0.6 * semantic_score) + (0.4 * skill_score), 2)

                st.divider()
                st.subheader("📊 ATS Analysis Results")

                # Metrics Row
                m1, m2, m3 = st.columns(3)
                m1.metric("Overall ATS Score", f"{final_score}%")
                m2.metric("AI Semantic Match (60%)", f"{semantic_score}%")
                m3.metric("Exact Skill Match (40%)", f"{skill_score}%")

                st.progress(min(int(final_score), 100))

                # Feedback Banner
                if final_score >= 75:
                    st.success("Strong Match! Your resume is well-aligned with this Job Description.")
                elif final_score >= 50:
                    st.info("Moderate Match. Adding the missing skills below will boost your ATS score.")
                else:
                    st.error("Low Match. Consider tailoring your projects and skills to match this role.")

                # Skills Breakdown
                s1, s2 = st.columns(2)
                with s1:
                    st.markdown("### ✅ Matched Skills")
                    if skill_results["matched_skills"]:
                        st.write(", ".join([f"`{s}`" for s in skill_results["matched_skills"]]))
                    else:
                        st.write("No exact skills matched.")

                with s2:
                    st.markdown("### ❌ Missing Skills (Add these if you know them)")
                    if skill_results["missing_skills"]:
                        st.write(", ".join([f"`{s}`" for s in skill_results["missing_skills"]]))
                    else:
                        st.write("Great! No key skills missing from our database.")

                # Downloadable Report
                report_text = f"""AI RESUME & JD MATCHER REPORT
=============================
Overall ATS Score: {final_score}%
AI Semantic Match: {semantic_score}%
Exact Skill Match: {skill_score}%

Matched Skills: {', '.join(skill_results['matched_skills']) or 'None'}
Missing Skills: {', '.join(skill_results['missing_skills']) or 'None'}
"""
                st.download_button(
                    label="⬇️ Download Analysis Report (.txt)",
                    data=report_text,
                    file_name="ats_resume_report.txt",
                    mime="text/plain"
                )