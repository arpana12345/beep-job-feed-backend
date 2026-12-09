"""HTTP API for the Beep job-feed backend task."""
from pathlib import Path

from fastapi import FastAPI, Query

from jobfeed.feed import load, search

BASE_DIR = Path(__file__).resolve().parent
JOBS = load(BASE_DIR / "data" / "jobs.json")

app = FastAPI(title="Job Feed Search API", version="1.0.0")


@app.get("/jobs")
def get_jobs(
    city: str | None = Query(default=None, description="City, e.g. Pune"),
    q: str | None = Query(default=None, description="Text contained in the job title"),
    fresher_only: bool = Query(default=True, description="Only jobs accepting 0-1 years"),
):
    """Search the job feed. Results are sorted newest first."""
    return search(JOBS, city=city, role_contains=q, fresher_only=fresher_only)


@app.get("/health")
def health():
    return {"status": "ok", "jobs_loaded": len(JOBS)}
