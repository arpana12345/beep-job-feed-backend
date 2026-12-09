"""Tiny job feed for freshers. Read data/jobs.json, clean it, and filter it."""
from __future__ import annotations

import json
import re
from pathlib import Path
from typing import Iterable

CITY_ALIASES = {
    "bangalore": "Bengaluru",
    "gurgaon": "Gurugram",
    "delhi": "New Delhi",
    "navi mumbai": "Mumbai",
}


def load(path="data/jobs.json"):
    """Load the job list from a JSON file."""
    with open(path, encoding="utf-8") as f:
        return json.load(f)


def normalize_city(city):
    """Normalize city spelling, aliases, and capitalization."""
    c = str(city).strip()
    if not c:
        return c
    return CITY_ALIASES.get(c.casefold(), c.title())


def min_years(experience):
    """Smallest number of years a post accepts. Fresher/Internship = 0."""
    e = str(experience or "").strip().casefold()
    if "fresher" in e or "intern" in e:
        return 0
    nums = re.findall(r"\d+", e)
    return int(nums[0]) if nums else None


def is_fresher(job):
    """A post is for freshers if it accepts 0 or 1 years."""
    y = min_years(job.get("experience", ""))
    return y is not None and y <= 1


def dedupe(jobs):
    """Remove duplicate posts using case-insensitive company/title/city keys."""
    seen, out = set(), []
    for job in jobs:
        key = (
            str(job.get("company", "")).strip().casefold(),
            str(job.get("title", "")).strip().casefold(),
            normalize_city(job.get("city", "")).casefold(),
        )
        if key not in seen:
            seen.add(key)
            out.append(job)
    return out


def fresher_feed(jobs):
    """Return unique fresher-eligible jobs with normalized city names."""
    return [
        dict(job, city=normalize_city(job.get("city", "")))
        for job in dedupe(jobs)
        if is_fresher(job)
    ]


def search(jobs, city=None, role_contains=None, fresher_only=True):
    """Filter jobs by city and title text; sort matching posts newest first.

    City aliases and title matching are case-insensitive. By default, only
    posts accepting zero or one years of experience are returned.
    """
    results = fresher_feed(jobs) if fresher_only else [
        dict(job, city=normalize_city(job.get("city", "")))
        for job in dedupe(jobs)
    ]

    if city and str(city).strip():
        wanted_city = normalize_city(city).casefold()
        results = [job for job in results if job["city"].casefold() == wanted_city]

    if role_contains and str(role_contains).strip():
        needle = str(role_contains).strip().casefold()
        results = [job for job in results if needle in str(job.get("title", "")).casefold()]

    return sorted(results, key=lambda job: str(job.get("posted_on", "")), reverse=True)
