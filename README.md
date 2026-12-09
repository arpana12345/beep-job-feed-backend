# Job Feed Search API

Backend solution for the Beep Engineering hiring task. The project loads 325 fictional job posts from `data/jobs.json`, cleans them, and exposes a searchable fresher feed.

## Setup

```bash
python -m venv .venv
# Windows: .venv\\Scripts\\activate
# macOS/Linux: source .venv/bin/activate
pip install -r requirements.txt
```

## Run tests

```bash
pytest -q
```

## Run the API

```bash
uvicorn main:app --reload
```

Open `http://127.0.0.1:8000/docs` for Swagger UI.

Example request:

```text
GET http://127.0.0.1:8000/jobs?city=Pune&q=analyst
```

Optional `fresher_only=false` includes all experience levels. Results are returned as JSON and sorted by `posted_on` newest first.

## Main functions

- `normalize_city(city)` standardizes city aliases and capitalization.
- `min_years(experience)` returns the smallest year value in an experience string.
- `is_fresher(job)` accepts posts with a minimum requirement of 0 or 1 year.
- `dedupe(jobs)` removes duplicate company/title/city combinations regardless of case.
- `fresher_feed(jobs)` returns the cleaned fresher feed.
- `search(jobs, city=None, role_contains=None, fresher_only=True)` filters and sorts jobs.
