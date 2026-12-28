"""Run a small offline evaluation and export recommendation examples."""
import json
from pathlib import Path
from src.data_pipeline import load_skill_data
from src.recommender import recommend, top_dataset_skills
ROOT = Path(__file__).resolve().parent
out = ROOT / 'outputs'; out.mkdir(exist_ok=True)
skill_df, source = load_skill_data()
examples = [
    {"skills": ["Python", "SQL", "Excel", "Pandas", "statistics"], "interests": "analysis, business"},
    {"skills": ["SQL", "Excel", "Power BI", "Tableau"], "interests": "business, visualization, reporting"},
    {"skills": ["Python", "SQL", "machine learning", "scikit-learn"], "interests": "AI, prediction, research"}
]
records = []
for i, ex in enumerate(examples, 1):
    records.append({"example": i, "input_skills": ex["skills"], "recommendations": recommend(ex["skills"], ex["interests"])})
(out / 'example_recommendations.json').write_text(json.dumps({"data_source": source, "results": records}, indent=2), encoding='utf-8')
top_dataset_skills(skill_df).to_csv(out / 'top_dataset_skills.csv', index=False)
print(f"Loaded {len(skill_df)} skill records from: {source}")
for rec in records:
    print(f"\nExample {rec['example']} — {', '.join(rec['input_skills'])}")
    for r in rec['recommendations'][:3]:
        print(f"  {r['role']}: {r['score']}% | missing: {', '.join(r['missing'][:5])}")
print('\nSaved outputs/example_recommendations.json and outputs/top_dataset_skills.csv')
