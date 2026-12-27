# AI Resume & Job Description Matcher (ATS Analyzer)
🚀 **Live Demo:** [Try AI Resume & JD Matcher](https://ai-resume-matcher-w65sajcadqbqrpukgvenao.streamlit.app)
An AI-powered web application that evaluates how well a candidate's PDF resume matches a target Job Description using NLP embeddings and skill gap analysis.

## Features
- **PDF Text Extraction:** Cleanly parses text-based PDF resumes.
- **Hybrid ATS Scoring:** Combines Semantic Similarity (60% via `all-MiniLM-L6-v2`) and Exact Skill Matching (40%).
- **Skill Gap Analysis:** Highlights matched and missing technical/soft skills.
- **Downloadable Report:** Exports the complete analysis as a `.txt` file.

## Tech Stack
- Python, Streamlit, Sentence-Transformers, Scikit-learn, PyPDF
