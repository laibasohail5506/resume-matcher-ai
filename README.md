# resume-matcher-ai

Seeded synthetic data for a resume-to-job matcher. Runs on a laptop CPU, no API keys.

## Setup
1. `python -m venv .venv`, then activate it (Windows: `.venv\Scripts\activate`, Mac/Linux: `source .venv/bin/activate`)
2. `pip install -r requirements.txt`
3. `python src/matcher/data_gen.py`, then `pytest`

## Output counts (seed=42)
- candidates: 300
- jobs: 60
- outcomes: 1200
