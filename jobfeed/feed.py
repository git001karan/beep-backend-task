"""Tiny job feed for freshers. Read data/jobs.json.gz, clean it, and filter it."""
import gzip, json, re
from pathlib import Path

DEFAULT_DATA = Path(__file__).resolve().parent.parent / "data" / "jobs.json.gz"

CITY_ALIASES = {"bangalore": "Bengaluru", "gurgaon": "Gurugram", "delhi": "New Delhi", "navi mumbai": "Mumbai"}

def load(path=None):
    """Load JSON jobs from a plain JSON file or a gzip-compressed JSON file."""
    source = path or DEFAULT_DATA
    opener = gzip.open if str(source).endswith(".gz") else open
    with opener(source, "rt", encoding="utf-8") as f:
        return json.load(f)

def normalize_city(city):
    c = " ".join((city or "").split())
    return CITY_ALIASES.get(c.lower(), c.title())

def min_years(experience):
    """Smallest number of years a post accepts. 'Fresher'/'Internship' = 0."""
    e = (experience or "").lower()
    if "fresher" in e or "intern" in e:
        return 0
    nums = re.findall(r"\d+", e)
    return int(nums[0]) if nums else None

def is_fresher(job):
    """A post is for freshers if it accepts 0 or 1 years."""
    y = min_years(job["experience"])
    return y is not None and y <= 1

def dedupe(jobs):
    """Remove the same post listed twice (same company + title + city)."""
    seen, out = set(), []
    for j in jobs:
        k = tuple(" ".join(str(x).split()).lower() for x in (j["company"], j["title"], normalize_city(j["city"])))
        if k not in seen:
            seen.add(k)
            out.append(j)
    return out

def fresher_feed(jobs):
    return [dict(j, city=normalize_city(j["city"])) for j in dedupe(jobs) if is_fresher(j)]


def search(jobs, city=None, role_contains=None, fresher_only=True):
    """Clean, filter and sort jobs, newest first.

    city: matched after normalisation, so "bangalore", "Bengaluru" and "BENGALURU" all work.
    role_contains: case-insensitive substring of the job title.
    fresher_only: keep only posts that accept 0 or 1 years (default True).
    Works on raw or already-cleaned jobs (cleaning is idempotent).
    """
    want_city = normalize_city(city) if city and city.strip() else None
    q = role_contains.strip().lower() if role_contains and role_contains.strip() else None
    out = []
    for j in dedupe(jobs):
        j = dict(j, city=normalize_city(j["city"]))
        if fresher_only and not is_fresher(j):
            continue
        if want_city and j["city"] != want_city:
            continue
        if q and q not in j["title"].lower():
            continue
        out.append(j)
    out.sort(key=lambda j: j.get("id", ""))                       # stable tie-break
    out.sort(key=lambda j: j.get("posted_on") or "", reverse=True)  # ISO dates sort as text
    return out
