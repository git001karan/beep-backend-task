# NOTES (Backend track)
- **Broke:** `min_years` used the last number ("0-2 yrs" became 2); city aliases were case-sensitive; dedupe used raw company/title/city strings.
- **Changed:** parse the first experience number; lowercase and normalize city aliases; dedupe on case/space-normalized company, title, and city. First duplicate wins.
- **Added:** `search(jobs, city=None, role_contains=None, fresher_only=True)` and Flask `GET /jobs?city=&q=&fresher_only=`; newest-first with id tie-break.
- **Data:** source has 325 fictional posts; 231 unique and 164 fresher-eligible after cleaning. Original `data/jobs.json` is restored byte-for-byte from the supplied gzip copy.
- **Tests:** 14 tests pass in GitHub Actions; original `tests/test_feed.py` was not edited.
- **API checks:** Pune + analyst=1; Bengaluru=23; all roles=231; unknown city=0; bad path=404; POST /jobs=405.
- **Judgement calls:** Delhi=New Delhi, Gurgaon=Gurugram, Navi Mumbai=Mumbai; "5+ years" means 5; `q` searches title only.
- **Threw away:** frontend page (Backend track); URL stripping and fuzzy title matching; source URLs remain untouched.
- **Deployment:** Gunicorn on the free Render service; GitHub Actions checks the live API.
