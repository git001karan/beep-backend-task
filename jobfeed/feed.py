"""Tiny job feed for freshers. Read the bundled jobs dataset and filter it."""
import gzip
import json
import re
from pathlib import Path

DEFAULT_DATA = Path(__file__).resolve().parent.parent / "data" / "jobs.json.gz"

CITY_ALIASES = {
    "bangalore": "Bengaluru",
    "gurgaon": "Gurugram",
    "delhi": "New Delhi",
    "navi mumbai": "Mumbai",
}


def load(path=None):
    """Load jobs from plain JSON or gzip-compressed JSON."""
    source = path or DEFAULT_DATA
    opener = gzip.open if str(source).lower().endswith(".gz") else open
    with opener(source, "rt", encoding="utf-8") as f:
        return json.load(f)


def normalize_city(city):
    """Normalize city whitespace, capitalization, and known aliases."""
    value = " ".join(str(city or "").split())
    return CITY_ALIASES.get(value.casefold(), value.title())


def min_years(experience):
    """Return the first stated experience number; fresher/intern roles are zero."""
    value = str(experience or "").casefold()
    if "fresher" in value or "intern" in value:
        return 0
    numbers = re.findall(r"\d+", value)
    return int(numbers[0]) if numbers else None


def is_fresher(job):
    """A post is fresher-eligible if it accepts zero or one years."""
    years = min_years(job.get("experience"))
    return years is not None and years <= 1


def dedupe(jobs):
    """Remove duplicate posts using normalized company, title, and city."""
    seen = set()
    output = []
    for job in jobs:
        parts = (
            " ".join(str(job.get(field) or "").split()).casefold()
            for field in ("company", "title")
        )
        company, title = parts
        city = normalize_city(job.get("city")).casefold()
        key = (company, title, city)
        # Preserve incomplete records rather than collapsing them together.
        if not any(key):
            output.append(job)
            continue
        if key not in seen:
            seen.add(key)
            output.append(job)
    return output


def fresher_feed(jobs):
    return [
        dict(job, city=normalize_city(job.get("city")))
        for job in dedupe(jobs)
        if is_fresher(job)
    ]


def search(jobs, city=None, role_contains=None, fresher_only=True):
    """Clean, filter and sort jobs, newest first.

    City aliases and case are normalized. Role matching is a case-insensitive
    substring of the job title. Freshers are selected by default.
    """
    city_value = str(city or "").strip()
    wanted_city = normalize_city(city_value) if city_value else None
    query = str(role_contains or "").strip().casefold()
    output = []

    for job in dedupe(jobs):
        clean_job = dict(job, city=normalize_city(job.get("city")))
        if fresher_only and not is_fresher(clean_job):
            continue
        if wanted_city and clean_job["city"] != wanted_city:
            continue
        title = str(clean_job.get("title") or "")
        if query and query not in title.casefold():
            continue
        output.append(clean_job)

    output.sort(key=lambda item: str(item.get("id") or ""))
    output.sort(key=lambda item: str(item.get("posted_on") or ""), reverse=True)
    return output
