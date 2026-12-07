# Job Feed — Backend Track

A small Python/Flask API that cleans and filters the supplied job dataset for fresher-eligible roles. The original JSON dataset is stored losslessly as gzip-compressed JSON at `data/jobs.json.gz`; `load()` also accepts ordinary JSON file paths.

## Run locally

```bash
python -m pip install -r requirements.txt
pytest -q
flask --app app run
```

## API

- `GET /jobs` — fresher-eligible jobs by default
- `GET /jobs?city=Pune&q=analyst` — filter by normalized city and title substring
- `GET /jobs?fresher_only=false` — include all eligible experience levels

Responses use `{ "count": number, "jobs": [...] }` and are sorted newest-first.

## Production start

```bash
gunicorn app:app
```
