from pathlib import Path
from audit import audit_html

SAMPLES = Path(__file__).with_name("sample_pages")


def test_legacy_contaminated_page_flagged():
    res = audit_html((SAMPLES / "legacy_contaminated.html").read_text(encoding="utf-8"))
    assert res["verdict"] == "NEEDS_FIX"
    assert res["score"] < 40
    assert len(res["pollution_hits"]) >= 3
    missing_keys = {m["field"] for m in res["rfq_fields_missing"]}
    assert "drawing_revision" in missing_keys
    assert "port_incoterms" in missing_keys


def test_clean_industrial_rfq_page_passes():
    res = audit_html((SAMPLES / "clean_industrial_rfq.html").read_text(encoding="utf-8"))
    assert res["verdict"] == "PASS"
    assert res["score"] == 100
    assert res["pollution_hits"] == []
    assert res["rfq_fields_missing"] == []


import unittest

class TestAuditStdlib(unittest.TestCase):
    def test_contaminated(self):
        test_legacy_contaminated_page_flagged()
    def test_clean_rfq(self):
        test_clean_industrial_rfq_page_passes()

if __name__ == '__main__':
    unittest.main()
