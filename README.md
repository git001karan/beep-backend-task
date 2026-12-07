# Job Feed — Backend Track

A small Python/Flask API that cleans and filters the supplied job dataset for fresher-eligible roles. The source dataset is preserved losslessly as gzip-compressed JSON at `data/jobs.json.gz`. The `load()` helper also accepts regular JSON paths.

## Run locally

```bash
python -m pip install -r requirements.txt
PYTHONPATH=. pytest -q
flask --app app run
```

## API

- `GET /jobs` — fresher-eligible jobs by default
- `GET /jobs?city=Pune&q=analyst` — filter by normalized city and title substring
- `GET /jobs?fresher_only=false` — include all experience levels

Responses use `{ "count": number, "jobs": [...] }` and are sorted newest-first.

## Production start

```bash
gunicorn app:app
```
