from sentence_transformers import SentenceTransformer
from sklearn.metrics.pairwise import cosine_similarity

# Lightweight aani fast AI model load karto (first time ~80MB download hoil)
model = SentenceTransformer('all-MiniLM-L6-v2')

def calculate_similarity(resume_text: str, jd_text: str) -> float:
    """Resume aani Job Description madhla semantic match score (0-100%) kadhto."""
    if not resume_text.strip() or not jd_text.strip():
        return 0.0

    # Donhi text la AI embeddings (vectors) madhe convert karto
    embeddings = model.encode([resume_text, jd_text])

    # Cosine similarity calculate karto
    score = cosine_similarity([embeddings[0]], [embeddings[1]])[0][0]

    # Percentage madhe convert karun 2 decimal paryant round karto
    return round(float(score) * 100, 2)


if __name__ == "__main__":
    sample_resume = "Python developer skilled in Machine Learning, Streamlit, SQL, and Git."
    sample_jd = "Looking for a Python engineer with experience in ML, data analysis, and SQL."

    match_score = calculate_similarity(sample_resume, sample_jd)
    print(f"AI Match Score: {match_score}%")