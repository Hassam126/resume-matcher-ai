import json  # Lets us convert Python dictionaries into JSON text
import random  # Lets us generate random choices, numbers, and samples
from datetime import date, timedelta  # Lets us work with dates and add days to them
from pathlib import Path  # Makes creating folders and file paths work on Windows and Linux

SEED = 42  # Fixed seed number so randomness is always the exact same
START_DATE = date(2026, 1, 1)  # Fixed starting date (never use today's date, or output changes daily)

CITIES = ["Lahore", "Karachi", "Islamabad", "Rawalpindi", "Faisalabad"]  # Pool of cities for fake candidates

TITLES = [  # Pool of job titles for fake job postings
    "Backend Engineer",  # Job title option 1
    "ML Engineer",  # Job title option 2
    "Data Analyst",  # Job title option 3
    "Full Stack Developer",  # Job title option 4
    "Python Developer",  # Job title option 5
    "AI Intern",  # Job title option 6
]  # End of job titles list

SKILLS = [  # Clean master list of all possible tech skills
    "Python",  # Skill option 1
    "SQL",  # Skill option 2
    "Node.js",  # Skill option 3
    "FastAPI",  # Skill option 4
    "Docker",  # Skill option 5
    "Git",  # Skill option 6
    "Scikit-Learn",  # Skill option 7
    "Pandas",  # Skill option 8
    "React",  # Skill option 9
    "Linux",  # Skill option 10
]  # End of skills list

ALIASES = {  # Dictionary mapping clean skills to messy real-world variations
    "Node.js": ["Node.js", "NodeJS", "node.js", "nodejs "],  # Different ways people write Node.js
    "Python": ["Python", "python", "PYTHON", "python "],  # Different ways people write Python
    "FastAPI": ["FastAPI", "fastapi", "Fast Api"],  # Different ways people write FastAPI
    "Scikit-Learn": ["Scikit-Learn", "scikit-learn", "sklearn"],  # Different ways people write Scikit-Learn
    "SQL": ["SQL", "sql", "Sql "],  # Different ways people write SQL
}  # End of aliases dictionary


def messify_skill(rng, skill):  # Function that turns a clean skill string into a messy one
    if skill in ALIASES:  # Check if this skill has alternate names defined above
        skill = rng.choice(ALIASES[skill])  # Pick one of its messy alias versions randomly

    choice = rng.random()  # Pick a random decimal number between 0.0 and 1.0
    if choice < 0.25:  # 25% chance:
        return skill.lower()  # Return the skill in all lowercase letters
    elif choice < 0.45:  # Next 20% chance (0.25 to 0.45):
        return skill.upper()  # Return the skill in all UPPERCASE letters
    elif choice < 0.65:  # Next 20% chance (0.45 to 0.65):
        return skill + " "  # Add an extra trailing space at the end
    return skill  # Remaining 35% chance: return the skill as it is


def generate_candidates(rng, count=300):  # Function to create 300 fake candidate records
    candidates = []  # Empty list that will hold all candidate dictionaries
    for i in range(1, count + 1):  # Loop from 1 up to 300
        candidate_id = f"CAND-{i:03d}"  # Create formatted ID like CAND-001, CAND-002, ..., CAND-300
        city = rng.choice(CITIES)  # Pick one random city from the CITIES list

        if rng.random() < 0.25:  # 25% chance to make this person a fresh graduate
            years_exp = rng.choice([0, 1])  # Fresh grad has either 0 or 1 year of experience
            picked_skills = rng.sample(SKILLS, rng.randint(1, 2))  # Pick only 1 or 2 unique skills (sparse profile)
            profile_type = "Fresh graduate"  # Label used inside their resume text
        else:  # Otherwise (75% chance), make them an experienced developer
            years_exp = rng.randint(2, 10)  # Experience between 2 and 10 years
            picked_skills = rng.sample(SKILLS, rng.randint(3, 6))  # Pick 3 to 6 unique skills
            profile_type = "Experienced developer"  # Label used inside their resume text

        raw_skills = [messify_skill(rng, s) for s in picked_skills]  # Make each picked skill messy
        skills_text = ", ".join(s.strip() for s in raw_skills)  # Clean extra spaces and join skills with commas for readable text
        resume_text = (  # Build a short, realistic summary sentence for the resume
            f"{profile_type} based in {city} with {years_exp} years of experience. "  # First sentence of resume
            f"Skills include: {skills_text}."  # Second sentence listing skills
        )  # End of resume text string

        candidates.append({  # Add this candidate's dictionary to our list
            "candidate_id": candidate_id,  # Save candidate ID
            "city": city,  # Save candidate city
            "years_exp": years_exp,  # Save years of experience
            "raw_skills": raw_skills,  # Save the messy skill list
            "resume_text": resume_text,  # Save the resume summary text
        })  # End of candidate dictionary
    return candidates  # Send back the completed list of 300 candidates


def generate_jobs(rng, count=60):  # Function to create 60 fake job postings
    jobs = []  # Empty list that will hold all job dictionaries
    for i in range(1, count + 1):  # Loop from 1 up to 60
        job_id = f"JOB-{i:03d}"  # Create formatted ID like JOB-001, JOB-002, ..., JOB-060
        title = rng.choice(TITLES)  # Pick one random job title

        req_count = rng.randint(2, 4)  # Decide how many required skills (2, 3, or 4)
        required_clean = rng.sample(SKILLS, req_count)  # Pick unique required skills
        remaining_skills = [s for s in SKILLS if s not in required_clean]  # Keep only skills not already picked as required
        preferred_clean = rng.sample(remaining_skills, rng.randint(1, 3))  # Pick 1 to 3 unique preferred skills

        required_skills = [messify_skill(rng, s) for s in required_clean]  # Messify required skills
        preferred_skills = [messify_skill(rng, s) for s in preferred_clean]  # Messify preferred skills

        created_at = START_DATE + timedelta(days=rng.randint(0, 120))  # Pick a posting date between day 0 and day 120

        jobs.append({  # Add this job's dictionary to our list
            "job_id": job_id,  # Save job ID
            "title": title,  # Save job title
            "required_skills": required_skills,  # Save messy required skills
            "preferred_skills": preferred_skills,  # Save messy preferred skills
            "created_at": created_at.isoformat(),  # Save date as YYYY-MM-DD text
        })  # End of job dictionary
    return jobs  # Send back the completed list of 60 jobs


def generate_outcomes(rng, candidates, jobs, count=1200):  # Function to create 1,200 fake job applications
    outcomes = []  # Empty list that will hold all outcome dictionaries
    end_date = START_DATE + timedelta(days=180)  # End of our 6-month (180-day) window

    for _ in range(count):  # Repeat 1,200 times
        cand = rng.choice(candidates)  # Pick one random candidate dictionary
        job = rng.choice(jobs)  # Pick one random job dictionary

        job_date = date.fromisoformat(job["created_at"])  # Convert job's posting date string back into a date object
        max_days_after = (end_date - job_date).days  # Calculate how many days remain until the 6-month end date
        applied_at = job_date + timedelta(days=rng.randint(0, max_days_after))  # Pick an application date on or after the job was posted

        cand_skills = {s.strip().lower() for s in cand["raw_skills"]}  # Normalize candidate skills temporarily to compare them
        job_req = {s.strip().lower() for s in job["required_skills"]}  # Normalize required job skills temporarily to compare them
        overlap = len(cand_skills & job_req)  # Count how many required skills match the candidate's skills

        if overlap >= 2:  # If candidate matches 2 or more required skills:
            shortlisted = 1 if rng.random() < 0.70 else 0  # 70% chance of getting shortlisted (1)
        elif overlap == 1:  # If candidate matches exactly 1 required skill:
            shortlisted = 1 if rng.random() < 0.35 else 0  # 35% chance of getting shortlisted (1)
        else:  # If candidate matches 0 required skills:
            shortlisted = 1 if rng.random() < 0.10 else 0  # 10% chance of getting shortlisted (1)

        outcomes.append({  # Add this application record to our list
            "candidate_id": cand["candidate_id"],  # Save the applying candidate's ID
            "job_id": job["job_id"],  # Save the job ID they applied to
            "applied_at": applied_at.isoformat(),  # Save application date as YYYY-MM-DD text
            "shortlisted": shortlisted,  # Save 1 (shortlisted) or 0 (not shortlisted)
        })  # End of outcome dictionary
    return outcomes  # Send back the completed list of 1,200 outcomes


def write_jsonl(file_path, rows):  # Helper function to save a list of dictionaries as a JSONL file
    file_path.parent.mkdir(parents=True, exist_ok=True)  # Create the folder (e.g., data/synthetic) if it does not exist yet
    with open(file_path, "w", encoding="utf-8", newline="\n") as f:  # Open file for writing with forced Unix line endings (\n)
        for row in rows:  # Loop through each dictionary in the list
            f.write(json.dumps(row, sort_keys=True) + "\n")  # Convert dict to sorted JSON string, add newline, and write it


def generate_all(output_dir="data/synthetic", seed=SEED):  # Main function that runs the whole pipeline
    rng = random.Random(seed)  # Create an isolated random generator locked to our seed
    out = Path(output_dir)  # Turn the folder name string into a Path object

    candidates = generate_candidates(rng, count=300)  # Step 1: Generate 300 candidates
    jobs = generate_jobs(rng, count=60)  # Step 2: Generate 60 jobs
    outcomes = generate_outcomes(rng, candidates, jobs, count=1200)  # Step 3: Generate 1,200 outcomes

    write_jsonl(out / "candidates.jsonl", candidates)  # Save candidates to candidates.jsonl
    write_jsonl(out / "jobs.jsonl", jobs)  # Save jobs to jobs.jsonl
    write_jsonl(out / "outcomes.jsonl", outcomes)  # Save outcomes to outcomes.jsonl

    return len(candidates), len(jobs), len(outcomes)  # Return the counts so tests can verify them


if __name__ == "__main__":  # Only run the lines below when executing this file directly
    c, j, o = generate_all()  # Call generate_all() and store the 3 returned counts
    print(f"Generated {c} candidates, {j} jobs, and {o} outcomes.")  # Print a quick confirmation message