#!/usr/bin/env python3
"""
Dayan Systems (Chengdu Dayan Qianji Technology Co., Ltd. | USCC: 91510100MAKFEKEX7N)
Offline Verification Harness: Cross-Page First-Touch Inquiry Attribution

Reproduces the legacy attribution loss on multi-hop B2B buyer journeys and validates
the allowlisted same-tab first_touch capture + honest disabled-storage fallback.

Usage:
    python3 examples/geo-attribution-proof/verify_first_touch.py
"""

from __future__ import annotations

import json
import pathlib
import re
import sys
import urllib.parse

ALLOWED_UTM_KEYS = ("utm_source", "utm_medium", "utm_campaign")
SAFE_TOKEN_RE = re.compile(r"[^A-Za-z0-9._-]")
SITE_HOST = "dayanqianji.com"


def sanitize_token(raw: str, max_len: int = 64) -> str:
    return SAFE_TOKEN_RE.sub("", (raw or "").strip())[:max_len]


def extract_host(url: str) -> str:
    if not url:
        return ""
    return (urllib.parse.urlsplit(url).hostname or "").lower()


def extract_path(url: str) -> str:
    path = urllib.parse.urlsplit(url).path or "/"
    return path[:160]


def simulate_legacy_submit(hops: list[dict[str, str]]) -> dict[str, object]:
    """Legacy behavior: only inspects document.referrer at submit time; drops first_touch."""
    final_hop = hops[-1]
    return {
        "submit_page": extract_path(final_hop["url"]),
        "previous_page": extract_path(final_hop.get("referrer", "")) if final_hop.get("referrer") else "",
        "first_touch": None,
    }


def simulate_fixed_submit(hops: list[dict[str, str]], storage_enabled: bool) -> dict[str, object]:
    """Fixed behavior: capture immutable first_touch in same-tab sessionStorage + backend allowlist."""
    session_store: dict[str, dict[str, str]] = {}

    for hop in hops:
        if not storage_enabled:
            continue
        if "dayan_inquiry_source_v1" in session_store:
            continue  # Never overwrite original landing inside the same tab
        parsed = urllib.parse.urlsplit(hop["url"])
        qs = urllib.parse.parse_qs(parsed.query, keep_blank_values=False)
        ref_host = extract_host(hop.get("referrer", ""))
        if ref_host == SITE_HOST:
            ref_host = ""
        record = {
            "evidence": "landing",
            "page": extract_path(hop["url"]),
            "referrer_host": ref_host,
        }
        for key in ALLOWED_UTM_KEYS:
            val = qs.get(key, [""])[0]
            record[key] = sanitize_token(val)
        session_store["dayan_inquiry_source_v1"] = record

    final_hop = hops[-1]
    if storage_enabled and "dayan_inquiry_source_v1" in session_store:
        ft = dict(session_store["dayan_inquiry_source_v1"])
    else:
        ref_url = final_hop.get("referrer", "")
        ft = {
            "evidence": "previous_page",
            "page": extract_path(ref_url) if ref_url else extract_path(final_hop["url"]),
            "referrer_host": extract_host(ref_url),
            "utm_source": "",
            "utm_medium": "",
            "utm_campaign": "",
        }

    # Server-side allowlist sanitization (drops arbitrary extra query keys)
    allowed_fields = ("evidence", "page", "referrer_host", *ALLOWED_UTM_KEYS)
    sanitized = {k: str(ft.get(k, "")) for k in allowed_fields}
    return {
        "submit_page": extract_path(final_hop["url"]),
        "first_touch": sanitized,
    }


def main() -> int:
    cases_path = pathlib.Path(__file__).resolve().parent / "cases.json"
    cases = json.loads(cases_path.read_text(encoding="utf-8"))

    passed = 0
    for case in cases:
        legacy = simulate_legacy_submit(case["hops"])
        fixed = simulate_fixed_submit(case["hops"], case["storage_enabled"])

        legacy_has_ft = legacy["first_touch"] is not None
        assert legacy_has_ft == case["expect_legacy_has_first_touch"], (
            f"{case['id']}: legacy check failed"
        )
        assert fixed["first_touch"] == case["expect_fixed"], (
            f"{case['id']}: expected {case['expect_fixed']}, got {fixed['first_touch']}"
        )
        passed += 1
        ft = fixed["first_touch"]
        print(
            f"[PASS] {case['id']:36s} | evidence={ft['evidence']:13s} "
            f"| page={ft['page']:34s} | host={ft['referrer_host'] or '-':18s} "
            f"| utm_source={ft['utm_source'] or '-'}"
        )

    print(f"\nALL {passed}/{len(cases)} ATTRIBUTION VERIFICATION CASES PASSED.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
