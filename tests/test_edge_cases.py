from jobfeed.feed import dedupe, is_fresher, load, normalize_city, search


def test_blank_filters_behave_like_no_filters():
    jobs = load()
    assert search(jobs, city="   ", role_contains="   ") == search(jobs)


def test_none_and_unknown_city_are_safe():
    assert normalize_city(None) == ""
    assert search(load(), city=None) == search(load())
    assert search(load(), city="Atlantis") == []


def test_missing_experience_is_not_fresher():
    assert not is_fresher({})


def test_incomplete_records_do_not_raise_or_all_collapse():
    records = [{}, {}]
    assert len(dedupe(records)) == 2
    assert search(records, fresher_only=False) == [{"city": ""}, {"city": ""}]


def test_bundled_gzip_dataset_loads():
    assert len(load()) == 325
