from jobfeed.feed import normalize_city, min_years, is_fresher, dedupe, search


def test_city_aliases_ignore_case():
    assert normalize_city("bangalore") == "Bengaluru"
    assert normalize_city("Bangalore") == "Bengaluru"
    assert normalize_city("PUNE") == "Pune"


def test_min_years_takes_the_lowest_number():
    assert min_years("0-2 yrs") == 0
    assert min_years("1-3 years") == 1
    assert min_years("5+ years") == 5


def test_dedupe_ignores_case_and_tracking_params():
    a = {"company": "Acme Labs", "title": "Data Analyst", "city": "Pune", "url": "https://x/1"}
    b = {"company": "Acme Labs", "title": "DATA ANALYST", "city": "pune", "url": "https://x/1?utm_source=feed"}
    assert len(dedupe([a, b])) == 1


def test_search_city_role_and_fresher_filters():
    jobs = [
        {"id": "1", "company": "A", "title": "Data Analyst", "city": "PUNE", "experience": "0-2 yrs", "posted_on": "2026-11-01"},
        {"id": "2", "company": "B", "title": "Data Analyst", "city": "Pune", "experience": "3-5 years", "posted_on": "2026-11-03"},
        {"id": "3", "company": "C", "title": "Backend Engineer", "city": "Pune", "experience": "Fresher", "posted_on": "2026-11-02"},
    ]
    result = search(jobs, city="pune", role_contains="analyst")
    assert [job["id"] for job in result] == ["1"]


def test_search_sorts_newest_first():
    jobs = [
        {"company": "A", "title": "Analyst", "city": "Pune", "experience": "Fresher", "posted_on": "2026-11-01"},
        {"company": "B", "title": "Analyst", "city": "Mumbai", "experience": "Fresher", "posted_on": "2026-11-03"},
    ]
    assert [j["posted_on"] for j in search(jobs)] == ["2026-11-03", "2026-11-01"]
