# Resume Matcher AI

Reproducible Python ML project repository with a deterministic synthetic dataset generator (`seed=42`).

## Project Structure
- `src/matcher/data_gen.py` — Deterministic generator for synthetic candidates, jobs, and application outcomes
- `tests/test_data_gen.py` — `pytest` suite verifying byte-identical outputs across consecutive runs
- `data/synthetic/` — Generated JSONL datasets (`candidates.jsonl`, `jobs.jsonl`, `outcomes.jsonl`)
- `.env.example` — Environment variable template (no real secrets)

## Quick Start (3 Steps)

1. **Create a virtual environment & install dependencies**
   ```bash
   python -m venv .venv
   .venv\Scripts\activate
   pip install -r requirements.txt