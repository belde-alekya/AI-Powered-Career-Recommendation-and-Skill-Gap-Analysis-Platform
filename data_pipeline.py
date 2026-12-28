"""Load the Kaggle source tables and build a normalized vacancy-skill table."""
from pathlib import Path
import re
import pandas as pd

RAW = Path(__file__).resolve().parents[1] / "data" / "raw"
SAMPLE = Path(__file__).resolve().parents[1] / "data" / "sample" / "career_profiles.csv"


def _find_col(df, candidates):
    cols = {re.sub(r'[^a-z0-9]', '', c.lower()): c for c in df.columns}
    for candidate in candidates:
        key = re.sub(r'[^a-z0-9]', '', candidate.lower())
        if key in cols:
            return cols[key]
    for key, original in cols.items():
        if any(re.sub(r'[^a-z0-9]', '', c.lower()) in key for c in candidates):
            return original
    return None


def load_kaggle_tables(raw_dir=RAW):
    files = list(Path(raw_dir).glob("*.csv"))
    if not files:
        return None
    frames = {p.stem.lower(): pd.read_csv(p) for p in files}
    vacancy = next((v for k, v in frames.items() if "vacanc" in k and "skill" not in k), None)
    skills = next((v for k, v in frames.items() if "skill" in k and "vacanc" not in k), None)
    links = next((v for k, v in frames.items() if "vacancy_skill" in k or "vacancyskill" in k), None)
    if vacancy is None or skills is None or links is None:
        raise ValueError("Expected vacancies_rows.csv, skills_rows.csv and vacancy_skills_rows.csv in data/raw/.")
    vid_v = _find_col(vacancy, ["vacancy_id", "id"])
    vid_l = _find_col(links, ["vacancy_id"])
    sid_s = _find_col(skills, ["skill_id", "id"])
    sid_l = _find_col(links, ["skill_id"])
    skill_name = _find_col(skills, ["skill_name", "name", "skill"])
    title = _find_col(vacancy, ["job_title", "title", "position", "vacancy_title"])
    if not all([vid_v, vid_l, sid_s, sid_l, skill_name, title]):
        raise ValueError("Could not identify required ID/title/skill columns. Inspect Kaggle CSV headers and update src/data_pipeline.py.")
    merged = links.merge(vacancy, left_on=vid_l, right_on=vid_v, how="inner").merge(skills, left_on=sid_l, right_on=sid_s, how="inner")
    return pd.DataFrame({
        "role": merged[title].fillna("Data Analyst").astype(str),
        "skill": merged[skill_name].fillna("").astype(str),
        "vacancy_id": merged[vid_l].astype(str)
    }).query("skill != ''").drop_duplicates()


def load_skill_data():
    """Prefer Kaggle vacancies; fall back to included demo profiles for immediate run."""
    normalized = load_kaggle_tables()
    if normalized is not None and not normalized.empty:
        return normalized, "Kaggle Data Analyst Skills Evolution dataset"
    profiles = pd.read_csv(SAMPLE)
    rows = []
    for i, row in profiles.iterrows():
        for skill in str(row.skills).split(","):
            rows.append({"role": row.role, "skill": skill.strip(), "vacancy_id": f"sample-{i}"})
    return pd.DataFrame(rows), "included demo profiles (Kaggle data not installed)"
