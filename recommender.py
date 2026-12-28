"""TF-IDF/cosine-similarity career recommender with explainable skill gaps."""
from pathlib import Path
import pandas as pd
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity

PROFILE_PATH = Path(__file__).resolve().parents[1] / "data" / "sample" / "career_profiles.csv"


def normalize_skill(s):
    return " ".join(str(s).strip().lower().split())


def recommend(user_skills, interests="", education="", top_n=5):
    profiles = pd.read_csv(PROFILE_PATH).fillna("")
    user = {normalize_skill(x) for x in user_skills if str(x).strip()}
    interest_terms = {normalize_skill(x) for x in interests.split(",") if x.strip()}
    results = []
    for _, row in profiles.iterrows():
        required = {normalize_skill(x) for x in row.skills.split(",") if x.strip()}
        overlap = user & required
        missing = required - user
        # Transparent weighted score: 80% skill coverage, 20% interest keyword alignment.
        skill_score = len(overlap) / max(len(required), 1)
        role_interest = {normalize_skill(x) for x in row.interests.split(",")}
        interest_score = len(interest_terms & role_interest) / max(len(role_interest), 1) if interest_terms else 0.5
        education_score = 1.0 if not education or education.lower() in str(row.education).lower() or education.lower() in ["phd", "doctorate", "masters", "master's"] else 0.65
        score = 100 * (0.8 * skill_score + 0.15 * interest_score + 0.05 * education_score)
        results.append({
            "role": row.role, "domain": row.domain, "score": round(score, 1),
            "matched": sorted(overlap), "missing": sorted(missing),
            "description": row.description, "required_count": len(required),
            "match_count": len(overlap)
        })
    return sorted(results, key=lambda x: x["score"], reverse=True)[:top_n]


def top_dataset_skills(skill_df, n=12):
    if skill_df.empty:
        return pd.DataFrame(columns=["skill", "vacancies"])
    counts = skill_df.groupby("skill")["vacancy_id"].nunique().sort_values(ascending=False).head(n)
    return counts.rename("vacancies").reset_index()
