from app.fallback import heuristic_analyze


def test_heuristic_timeout():
    res = heuristic_analyze("Timeout exceeded waiting for condition")
    assert res["severity"] in {"normal", "critical"}
    assert "timeout" in res["probable_cause"].lower()

