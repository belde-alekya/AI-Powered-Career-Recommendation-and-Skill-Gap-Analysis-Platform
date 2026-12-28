from flask import Flask, render_template, request
from src.data_pipeline import load_skill_data
from src.recommender import recommend, top_dataset_skills

app = Flask(__name__)
skill_df, data_source = load_skill_data()

@app.route('/', methods=['GET', 'POST'])
def index():
    results = []
    user_skills = ''
    interests = ''
    education = 'Bachelors'
    if request.method == 'POST':
        user_skills = request.form.get('skills', '')
        interests = request.form.get('interests', '')
        education = request.form.get('education', 'Bachelors')
        results = recommend([s.strip() for s in user_skills.split(',')], interests, education)
    popular = top_dataset_skills(skill_df).to_dict('records')
    return render_template('index.html', results=results, user_skills=user_skills,
                           interests=interests, education=education,
                           popular=popular, data_source=data_source,
                           total_rows=len(skill_df))

@app.route('/health')
def health():
    return {"status": "ok", "data_source": data_source, "skill_records": len(skill_df)}

if __name__ == '__main__':
    app.run(debug=True)
