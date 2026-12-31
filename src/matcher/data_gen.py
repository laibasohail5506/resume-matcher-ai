"""Make fake candidates, jobs and applications. Same seed = same data."""
import json
import random
from datetime import datetime, timedelta
from pathlib import Path

# Each inner list is one skill written in different (messy) ways.
SKILLS = [
    ["Python", "python ", "PYTHON"], ["Node.js", "NodeJS", "node js"],
    ["SQL", "sql"], ["Machine Learning", "ML", "machine-learning"],
    ["JavaScript", "JS", "javascript"], ["FastAPI", "fast api"],
    ["Docker", "docker "], ["Git", "git"], ["React", "ReactJS"],
    ["Pandas", "pandas"],
]
CITIES = ["Islamabad", "Lahore", "Karachi", "Rawalpindi", "Peshawar"]
TITLES = ["ML Engineer", "Data Analyst", "Backend Developer", "AI Intern"]
START = datetime(2026, 1, 1)  # fixed date: never use datetime.now()


def pick_skills(rng, low, high):
    groups = rng.sample(range(len(SKILLS)), rng.randint(low, high))
    return [rng.choice(SKILLS[g]) for g in groups]


def skill_ids(names):
    return {i for i, group in enumerate(SKILLS) for n in names if n in group}


def random_time(rng, start, end):
    seconds = int((end - start).total_seconds())
    return start + timedelta(seconds=rng.randint(0, seconds))


def generate_dataset(seed=42):
    rng = random.Random(seed)

    candidates = []
    for i in range(1, 301):
        years = 0 if rng.random() < 0.25 else rng.randint(1, 10)  # fresh grads
        skills = pick_skills(rng, 1, 2) if years == 0 else pick_skills(rng, 2, 6)
        city = rng.choice(CITIES)
        text = f"{years} years experience. Based in {city}. Skills: {', '.join(skills)}."
        if rng.random() < 0.1:
            text = ""  # sparse profile
        candidates.append({"candidate_id": f"C{i:03d}", "city": city,
                           "years_exp": years, "raw_skills": skills,
                           "resume_text": text})

    jobs = []
    for i in range(1, 61):
        skills = pick_skills(rng, 4, 6)
        created = random_time(rng, START, datetime(2026, 5, 31))
        jobs.append({"job_id": f"J{i:03d}", "title": rng.choice(TITLES),
                     "required_skills": skills[:3], "preferred_skills": skills[3:],
                     "created_at": created.isoformat()})

    outcomes, seen = [], set()
    while len(outcomes) < 1200:
        c, j = rng.choice(candidates), rng.choice(jobs)
        key = (c["candidate_id"], j["job_id"])
        if key in seen:
            continue  # nobody applies to the same job twice
        seen.add(key)
        # More matching skills = better chance of being shortlisted.
        match = len(skill_ids(c["raw_skills"]) & skill_ids(j["required_skills"]))
        applied = random_time(rng, datetime.fromisoformat(j["created_at"]),
                              datetime(2026, 6, 30))
        outcomes.append({"candidate_id": key[0], "job_id": key[1],
                         "applied_at": applied.isoformat(),
                         "shortlisted": int(rng.random() < 0.08 + 0.2 * match)})

    return {"candidates": candidates, "jobs": jobs, "outcomes": outcomes}


def save_dataset(data, folder="data/synthetic"):
    folder = Path(folder)
    folder.mkdir(parents=True, exist_ok=True)
    for name, rows in data.items():
        with open(folder / f"{name}.jsonl", "w", encoding="utf-8", newline="\n") as f:
            for row in rows:
                f.write(json.dumps(row) + "\n")
        print(f"{name}: {len(rows)} rows")


if __name__ == "__main__":
    save_dataset(generate_dataset(seed=42))
