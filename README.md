# AI-Powered Career Recommendation and Skill Gap Analysis Platform

A GitHub-ready Flask project that accepts a user's skills, interests and education, ranks suitable career paths, and explains matched and missing skills. It uses **Pandas**, **scikit-learn TF-IDF/cosine similarity**, and **Flask**.

## Dataset (Kaggle)

Primary source: [Data Analyst Skills Evolution (2022–2026)](https://www.kaggle.com/datasets/bohdandanoi/data-analyst-skills-evolution-2022-2026) by Bohdan Danoi. The Kaggle dataset is made of `vacancies_rows.csv`, `skills_rows.csv`, and `vacancy_skills_rows.csv`; the published project description reports 2,154 vacancies and 13,032 vacancy-skill relationships. The source data is not bundled in this ZIP. Download it using the instructions below. Kaggle may require a free account and API token.

**Important scope note:** this Kaggle dataset is specifically about Data Analyst vacancies, not a labeled dataset of every career. Therefore, the app uses the Kaggle vacancy/skill data for dataset-level skill-demand summaries, while its seven career pathway templates (BI Analyst, Data Analyst, Product Analyst, Analytics Engineer, Data Engineer, Data Scientist, Machine Learning Engineer) are a transparent, editable starter taxonomy in `data/sample/career_profiles.csv`. The role templates are not claimed to be Kaggle labels. Edit that CSV to customize pathways.

## Features

- Career recommendations ranked using skill coverage, interest alignment and education fit.
- Per-role matched skills and missing-skill gap list.
- Dataset skill-demand summary when Kaggle CSVs are present.
- Included demo profiles so the app and tests run immediately without Kaggle credentials.
- `/health` endpoint and repeatable command-line evaluation outputs.

## Project structure

```text
career_project/
├── app.py
├── train.py
├── requirements.txt
├── README.md
├── app/                    # reserved for future Flask blueprints
├── src/
│   ├── data_pipeline.py
│   └── recommender.py
├── data/
│   ├── raw/                 # Kaggle CSVs go here (not committed)
│   └── sample/career_profiles.csv
├── scripts/download_kaggle_data.py
├── templates/index.html
├── tests/test_recommender.py
└── outputs/                 # generated evaluation files
```

## GitHub upload (credential-safe)

This project includes a `.gitignore` that excludes Kaggle credentials, virtual environments,
local environment files, and downloaded raw Kaggle CSVs. Keep your Kaggle token outside this
project folder at the standard user location:

- Windows: `%USERPROFILE%\.kaggle\kaggle.json`
- macOS/Linux: `~/.kaggle/kaggle.json`

Do **not** copy `kaggle.json` into this repository. Do not paste your API key into source code,
README files, screenshots, or GitHub issues. The downloader uses the Kaggle CLI, which reads
the token from the standard user location.

Before your first push, run these commands from the project directory:

```bash
git init
git status --short
git check-ignore -v kaggle.json .kaggle/kaggle.json data/raw/vacancies_rows.csv
git add .
git status
git commit -m "Initial career recommendation project"
git branch -M main
git remote add origin https://github.com/YOUR-USERNAME/YOUR-REPOSITORY.git
git push -u origin main
```

The `git check-ignore` command should report that the example credential/data paths are ignored.
If you have already staged a secret file, unstage it with `git rm --cached kaggle.json` before
committing. If a token was ever pushed to GitHub, deleting the file is not enough: revoke that
token in Kaggle and create a new one. Also review the Kaggle dataset's license before sharing
any downloaded data; raw data is intentionally excluded from this ZIP.

## Run on Windows (PowerShell)

```powershell
# 1. Extract ZIP and enter the folder
cd career_project

# 2. Create and activate virtual environment
py -m venv .venv
.\.venv\Scripts\Activate.ps1

# 3. Install dependencies
python -m pip install --upgrade pip
pip install -r requirements.txt

# 4. (Optional but recommended) Configure Kaggle API
# Download kaggle.json from Kaggle > Account > API > Create New Token
# Put it at: %USERPROFILE%\.kaggle\kaggle.json
# Keep this token private; never commit it to GitHub.
python scripts/download_kaggle_data.py

# 5. Run offline evaluation and create output files
python train.py

# 6. Start web application
python app.py
```

Open **http://127.0.0.1:5000** in your browser. If you skip Kaggle setup, the included demo data is used and the interface still runs. If Kaggle data is installed, the app uses it for the dataset skill-demand summary.

## Run on macOS / Linux

```bash
cd career_project
python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
# Optional Kaggle setup: place kaggle.json at ~/.kaggle/kaggle.json
python scripts/download_kaggle_data.py   # optional
python train.py
python app.py
```

## Expected demonstration

With input skills `Python, SQL, Excel, Pandas, statistics` and interests `analysis, business`, the included demo taxonomy should rank **Data Analyst** near the top. Exact scores are calculated by the code at runtime and can change if you edit the profiles. Each result includes a percentage score, matched skills, and missing skills. This is a working demonstration, not a claim of validated employment prediction accuracy.

## Tests

```bash
python -m unittest discover -s tests -v
```

## Troubleshooting

- **Kaggle 401/403:** check that your Kaggle API token is installed at the correct path, has valid permissions, and that you have accepted any dataset terms.
- **Missing CSV files:** confirm all three source CSVs are directly inside `data/raw/` after download.
- **Column identification error:** Kaggle may revise its schema. Inspect the CSV headers and update candidate column names in `src/data_pipeline.py`.
- **PowerShell activation blocked:** run `Set-ExecutionPolicy -Scope Process -ExecutionPolicy Bypass` in that terminal, then activate again.
- **Port already in use:** stop the other process or change the port in `app.py`.

## Methodology

1. Load and join vacancy, skill, and vacancy-skill bridge tables.
2. Normalize skill strings and remove empty/duplicate links.
3. Convert the user's comma-separated skill input into a set.
4. Compute skill coverage for each role template and combine it with interest and education fit.
5. Sort role templates by score and display matched/missing skills.

Score formula:

`100 × (0.80 × skill_coverage + 0.15 × interest_alignment + 0.05 × education_fit)`

This is an interpretable heuristic recommender, not a trained supervised classifier. Career recommendations should be treated as decision support, not guarantees.

## License and attribution

Code in this project is provided for educational use. Review the Kaggle dataset's current license and terms on its [Kaggle page](https://www.kaggle.com/datasets/bohdandanoi/data-analyst-skills-evolution-2022-2026) before redistributing the downloaded CSV files. The raw Kaggle data is intentionally excluded from this repository ZIP.
