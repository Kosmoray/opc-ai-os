#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Deterministic Three-Way Reconciliation Engine (Orders x Shipments x Bank Statements)
Author: Chengdu Dayan Qianji Technology Co., Ltd. (大衍千机 / 49Grid)
License: MIT

Core safety invariants:
  1. Integer-cent arithmetic only (zero float drift).
  2. Strict conservation: allocated_cents + pending_cents == unique_bank_received_cents.
  3. Idempotent import by txn_id; same txn_id with different amount triggers hard conflict.
  4. Never auto-clear on same-amount cross-customer collisions or multi-subset ambiguity.
  5. Never auto-clear unsigned shipments; route to human review with concrete evidence checklist.
"""
from __future__ import annotations

import argparse
import itertools
import json
from pathlib import Path
from typing import Any


def _find_subset_matches(candidates: list[dict[str, Any]], target_cents: int, max_combo: int = 4) -> list[list[str]]:
    matches: list[list[str]] = []
    upper = min(len(candidates), max_combo)
    for r in range(1, upper + 1):
        for combo in itertools.combinations(candidates, r):
            if sum(int(o["amount_cents"]) for o in combo) == target_cents:
                matches.append([o["order_id"] for o in combo])
                if len(matches) >= 3:
                    return matches
    return matches


def reconcile(dataset: dict[str, Any]) -> dict[str, Any]:
    fee_tol = int(dataset.get("fee_tolerance_cents", 500))
    orders: dict[str, dict[str, Any]] = {
        o["order_id"]: {**o, "remaining_cents": int(o["amount_cents"])}
        for o in dataset.get("orders", [])
    }

    seen_txns: dict[str, int] = {}
    duplicates_skipped: list[str] = []
    conflicts: list[dict[str, Any]] = []
    results: list[dict[str, Any]] = []

    total_bank_received = 0
    total_allocated = 0
    total_pending = 0
    total_bank_fees = 0

    for txn in dataset.get("bank_transactions", []):
        txn_id = str(txn["txn_id"])
        amt = int(txn["amount_cents"])

        if txn_id in seen_txns:
            if seen_txns[txn_id] == amt:
                duplicates_skipped.append(txn_id)
                continue
            conflicts.append({
                "txn_id": txn_id,
                "first_amount_cents": seen_txns[txn_id],
                "conflicting_amount_cents": amt,
                "reason": "duplicate_txn_id_amount_mismatch",
            })
            continue

        seen_txns[txn_id] = amt
        total_bank_received += amt

        payer = str(txn.get("payer", ""))
        payer_verified = bool(txn.get("payer_verified", False))
        explicit_ids = [oid for oid in txn.get("remittance_orders", []) if oid in orders]

        # Rule 1: Unverified payer (e.g. personal / third-party account) must NEVER auto-clear
        if not payer_verified:
            total_pending += amt
            results.append({
                "txn_id": txn_id,
                "status": "pending_review",
                "reason": "unverified_payer_or_third_party_transfer",
                "allocated_cents": 0,
                "pending_cents": amt,
                "fee_cents": 0,
                "next_action": "Sales must supply signed third-party payment authorization and exact order IDs.",
            })
            continue

        # Rule 2: Explicit remittance orders provided
        if explicit_ids:
            target_orders = [orders[oid] for oid in explicit_ids]
            unsigned = [o["order_id"] for o in target_orders if not o.get("signed", False)]
            if unsigned:
                total_pending += amt
                results.append({
                    "txn_id": txn_id,
                    "status": "pending_review",
                    "reason": "shipment_not_signed",
                    "unsigned_orders": unsigned,
                    "allocated_cents": 0,
                    "pending_cents": amt,
                    "fee_cents": 0,
                    "next_action": f"Logistics/sales must confirm delivery sign-off for {unsigned} before clearing.",
                })
                continue

            expected = sum(o["remaining_cents"] for o in target_orders)
            shortfall = expected - amt
            if shortfall == 0:
                allocs = []
                for o in target_orders:
                    allocs.append({"order_id": o["order_id"], "allocated_cents": o["remaining_cents"]})
                    o["remaining_cents"] = 0
                total_allocated += amt
                results.append({
                    "txn_id": txn_id,
                    "status": "cleared",
                    "reason": "exact_remittance_match",
                    "allocations": allocs,
                    "allocated_cents": amt,
                    "pending_cents": 0,
                    "fee_cents": 0,
                })
                continue

            if 0 < shortfall <= fee_tol and txn.get("fee_voucher_verified") and txn.get("fee_owner_order") in explicit_ids:
                fee_owner = txn["fee_owner_order"]
                allocs = []
                for o in target_orders:
                    take = o["remaining_cents"] - (shortfall if o["order_id"] == fee_owner else 0)
                    allocs.append({
                        "order_id": o["order_id"],
                        "allocated_cents": take,
                        "bank_fee_cents": shortfall if o["order_id"] == fee_owner else 0,
                    })
                    o["remaining_cents"] = 0
                total_allocated += amt
                total_bank_fees += shortfall
                results.append({
                    "txn_id": txn_id,
                    "status": "cleared_with_bank_fee",
                    "reason": "verified_fee_deduction",
                    "allocations": allocs,
                    "allocated_cents": amt,
                    "pending_cents": 0,
                    "fee_cents": shortfall,
                })
                continue

            total_pending += amt
            results.append({
                "txn_id": txn_id,
                "status": "pending_review",
                "reason": "amount_variance_missing_fee_voucher_or_exceeds_tolerance",
                "expected_cents": expected,
                "shortfall_cents": shortfall,
                "allocated_cents": 0,
                "pending_cents": amt,
                "fee_cents": 0,
                "next_action": "Finance must verify bank fee voucher or confirm partial payment schedule.",
            })
            continue

        # Rule 3: No explicit order IDs -> search strictly within same verified customer's signed open orders
        cust_open = [
            o for o in orders.values()
            if o.get("customer") == payer and o.get("signed") and o["remaining_cents"] > 0
        ]
        matches = _find_subset_matches(cust_open, amt)
        if len(matches) == 1:
            matched_ids = matches[0]
            allocs = []
            for oid in matched_ids:
                o = orders[oid]
                allocs.append({"order_id": oid, "allocated_cents": o["remaining_cents"]})
                o["remaining_cents"] = 0
            total_allocated += amt
            results.append({
                "txn_id": txn_id,
                "status": "cleared",
                "reason": "unique_customer_subset_match",
                "allocations": allocs,
                "allocated_cents": amt,
                "pending_cents": 0,
                "fee_cents": 0,
            })
        elif len(matches) > 1:
            total_pending += amt
            results.append({
                "txn_id": txn_id,
                "status": "pending_review",
                "reason": "ambiguous_multi_combination_match",
                "candidate_combinations": matches,
                "allocated_cents": 0,
                "pending_cents": amt,
                "fee_cents": 0,
                "next_action": "Multiple valid order combinations sum to this transfer. Do NOT auto-clear; request customer remittance advice.",
            })
        else:
            total_pending += amt
            results.append({
                "txn_id": txn_id,
                "status": "pending_review",
                "reason": "no_unambiguous_match",
                "allocated_cents": 0,
                "pending_cents": amt,
                "fee_cents": 0,
                "next_action": "Request order numbers and signed delivery notes from sales.",
            })

    assert total_allocated + total_pending == total_bank_received, "Conservation check failed!"

    return {
        "summary": {
            "unique_bank_received_cents": total_bank_received,
            "allocated_cents": total_allocated,
            "pending_cents": total_pending,
            "separate_bank_fees_cents": total_bank_fees,
            "conservation_ok": (total_allocated + total_pending == total_bank_received),
            "duplicates_skipped": duplicates_skipped,
            "conflicts_count": len(conflicts),
        },
        "conflicts": conflicts,
        "transactions": results,
    }


def main() -> int:
    ap = argparse.ArgumentParser(description="Three-way order-to-cash reconciliation sample")
    ap.add_argument("--sample", default=str(Path(__file__).with_name("sample_data.json")))
    args = ap.parse_args()
    data = json.loads(Path(args.sample).read_text(encoding="utf-8"))
    report = reconcile(data)
    print(json.dumps(report, ensure_ascii=False, indent=2))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
