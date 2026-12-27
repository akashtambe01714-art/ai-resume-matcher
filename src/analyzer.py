import json
import re
from pathlib import Path

def load_skills(filepath: str = "data/skills_db.json") -> list:
    """JSON file madhun skills list load karto."""
    with open(Path(filepath), "r", encoding="utf-8") as f:
        data = json.load(f)
    return data.get("skills", [])

def extract_skills(text: str, skills_list: list) -> set:
    """Dilelya text madhe konte skills aahet te exact word matching ne shodhto."""
    text_lower = text.lower()
    found_skills = set()
    for skill in skills_list:
        pattern = r'\b' + re.escape(skill.lower()) + r'\b'
        if re.search(pattern, text_lower):
            found_skills.add(skill)
    return found_skills

def analyze_skills(resume_text: str, jd_text: str) -> dict:
    """Matched skills, missing skills, aani skill match percentage return karto."""
    skills_list = load_skills()
    resume_skills = extract_skills(resume_text, skills_list)
    jd_skills = extract_skills(jd_text, skills_list)

    matched = sorted(list(resume_skills.intersection(jd_skills)))
    missing = sorted(list(jd_skills - resume_skills))

    skill_score = round((len(matched) / len(jd_skills)) * 100, 2) if jd_skills else 0.0

    return {
        "matched_skills": matched,
        "missing_skills": missing,
        "skill_match_score": skill_score
    }

if __name__ == "__main__":
    sample_resume = "Python developer skilled in Machine Learning, Streamlit, SQL, and Git."
    sample_jd = "Looking for a Python engineer with experience in Machine Learning, Docker, AWS, and SQL."

    result = analyze_skills(sample_resume, sample_jd)
    print("Matched Skills:", result["matched_skills"])
    print("Missing Skills:", result["missing_skills"])
    print(f"Skill Match Score: {result['skill_match_score']}%")