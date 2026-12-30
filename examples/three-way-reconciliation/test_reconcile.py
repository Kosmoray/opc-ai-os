import json
from pathlib import Path
from reconcile import reconcile

SAMPLE_PATH = Path(__file__).with_name("sample_data.json")


def test_sample_dataset_conservation_and_guardrails():
    data = json.loads(SAMPLE_PATH.read_text(encoding="utf-8"))
    res = reconcile(data)
    s = res["summary"]
    assert s["conservation_ok"] is True
    assert s["allocated_cents"] + s["pending_cents"] == s["unique_bank_received_cents"]
    assert s["duplicates_skipped"] == ["TXN-A001"]
    assert s["conflicts_count"] == 0

    by_id = {t["txn_id"]: t for t in res["transactions"]}
    # Batch payment with verified ¥3.50 fee voucher clears and books fee separately
    assert by_id["TXN-A001"]["status"] == "cleared_with_bank_fee"
    assert by_id["TXN-A001"]["fee_cents"] == 350
    assert by_id["TXN-A001"]["allocated_cents"] == 4899650

    # Same-amount cross-customer transfer from unverified personal account MUST NOT auto-clear
    assert by_id["TXN-B002"]["status"] == "pending_review"
    assert by_id["TXN-B002"]["reason"] == "unverified_payer_or_third_party_transfer"

    # Multi-combination ambiguity (SO-301+SO-302 == 30k AND SO-303 == 30k) MUST NOT auto-clear
    assert by_id["TXN-C003"]["status"] == "pending_review"
    assert by_id["TXN-C003"]["reason"] == "ambiguous_multi_combination_match"
    assert len(by_id["TXN-C003"]["candidate_combinations"]) >= 2

    # Unsigned shipment MUST NOT auto-clear
    assert by_id["TXN-D004"]["status"] == "pending_review"
    assert by_id["TXN-D004"]["reason"] == "shipment_not_signed"


def test_duplicate_txn_id_with_one_cent_difference_raises_conflict():
    data = {
        "fee_tolerance_cents": 500,
        "orders": [{"order_id": "SO-1", "customer": "C1", "signed": True, "amount_cents": 10000}],
        "bank_transactions": [
            {"txn_id": "T-1", "payer": "C1", "amount_cents": 10000, "remittance_orders": ["SO-1"], "payer_verified": True},
            {"txn_id": "T-1", "payer": "C1", "amount_cents": 10001, "remittance_orders": ["SO-1"], "payer_verified": True},
        ],
    }
    res = reconcile(data)
    assert res["summary"]["conflicts_count"] == 1
    assert res["conflicts"][0]["reason"] == "duplicate_txn_id_amount_mismatch"
    assert res["summary"]["allocated_cents"] == 10000


import unittest

class TestReconcileStdlib(unittest.TestCase):
    def test_conservation_and_guardrails(self):
        test_sample_dataset_conservation_and_guardrails()
    def test_duplicate_conflict(self):
        test_duplicate_txn_id_with_one_cent_difference_raises_conflict()

if __name__ == '__main__':
    unittest.main()
