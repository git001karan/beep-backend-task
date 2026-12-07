# NOTES (Backend track)
- **Broke:** experience parsing, city-alias matching, and duplicate keys were inconsistent for case and formatting.
- **Changed:** first-number experience parsing; normalized city aliases; case-insensitive duplicate keys; safe handling of missing fields and blank filters.
- **Added:** `search(jobs, city=None, role_contains=None, fresher_only=True)`, `GET /jobs`, and five edge-case tests.
- **Data:** all 325 supplied records are preserved losslessly in `data/jobs.json.gz`; the loader supports gzip and plain JSON paths.
- **Validation:** GitHub Actions full suite: **14 passed**; original `tests/test_feed.py` is unchanged.
- **Live API:** Render free web service is live; GET filters, unknown city, newest-first ordering, 404 path, and 405 POST checks passed externally.
- **Observed counts:** raw 325; unique 231; fresher 164; Pune + analyst 1; Bengaluru 23; all roles 231.
- **Threw away:** frontend work (backend track), fuzzy title matching, and URL rewriting; source URLs are preserved.
- **Deployment:** Gunicorn on Render; deploy and smoke-check run succeeded.
