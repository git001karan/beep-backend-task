from jobfeed.feed import load, search, fresher_feed
from app import app

JOBS = load()

def test_search_defaults_match_fresher_feed():
    assert {j["id"] for j in search(JOBS)} == {j["id"] for j in fresher_feed(JOBS)}

def test_city_alias_and_case():
    a = search(JOBS, city="bangalore"); b = search(JOBS, city="BENGALURU")
    assert a == b and a and all(j["city"] == "Bengaluru" for j in a)

def test_role_filter_and_sorted_newest_first():
    r = search(JOBS, city="Pune", role_contains="ANALYST")
    assert r and all("analyst" in j["title"].lower() and j["city"] == "Pune" for j in r)
    dates = [j["posted_on"] for j in r]
    assert dates == sorted(dates, reverse=True)

def test_fresher_only_false_is_superset():
    assert len(search(JOBS, fresher_only=False)) > len(search(JOBS))

def test_no_match_is_empty_list():
    assert search(JOBS, city="Atlantis") == []

def test_http_endpoint():
    r = app.test_client().get("/jobs?city=Pune&q=analyst")
    assert r.status_code == 200
    d = r.get_json()
    assert d["count"] == len(d["jobs"]) > 0
