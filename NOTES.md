# NOTES (Backend track)
- **Broke:** experience parsing, city-alias matching, and duplicate keys were inconsistent for case and formatting.
- **Changed:** first-number experience parsing; case/whitespace-insensitive city aliases and duplicate keys; missing fields are handled safely.
- **Added:** `search(jobs, city=None, role_contains=None, fresher_only=True)` and `GET /jobs?city=&q=&fresher_only=`, sorted newest first.
- **Data check:** 325 raw posts, 231 unique posts, and 164 fresher-eligible posts; Pune + analyst returns 1 result.
- **Data packaging:** original dataset is preserved losslessly as `data/jobs.json.gz`; `load()` also supports plain JSON input paths.
- **Tests:** original `tests/test_feed.py` is unchanged; 8 feed/edge tests pass with `PYTHONPATH=.`.
- **Environment limit:** Flask is unavailable and package installation failed due DNS/network, so API tests could not be collected here.
- **Threw away:** frontend work (backend track), fuzzy title matching, and URL rewriting; original URLs remain unchanged.
- **Deployment:** Gunicorn is included; Render service and live endpoint checks are still pending.
