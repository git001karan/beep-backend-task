# NOTES (Backend track)
- **Broke:** `min_years` and city-alias matching were case/format-sensitive; duplicate keys did not normalize text consistently.
- **Changed:** `min_years` takes the first experience number; `normalize_city` handles case and whitespace; `dedupe` keys on normalized company, title, and city (URL tracking variants collapse).
- **Added:** `search(jobs, city=None, role_contains=None, fresher_only=True)` and `GET /jobs?city=&q=&fresher_only=`; results are newest-first.
- **Data check:** 325 raw posts, 231 unique posts, 164 fresher-eligible posts; Pune + analyst returns 1 result.
- **Tests:** original `tests/test_feed.py` was not edited; its 3 tests pass. API/search test collection requires Flask, unavailable in this environment.
- **Data packaging:** the supplied JSON dataset is stored losslessly as `data/jobs.json.gz`; `load()` transparently handles gzip and plain JSON paths.
- **Threw away:** frontend work (backend track only), fuzzy title matching, and URL rewriting; source URLs are preserved.
- **Not deployed yet:** code is prepared for Gunicorn (`gunicorn app:app`); live HTTP checks remain pending a successful Render deployment.
