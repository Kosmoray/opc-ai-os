#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
B2B Industrial Website AI Crawl & RFQ Field Auditor (v2)
Author: Chengdu Dayan Qianji Technology Co., Ltd. (大衍千机 / 49Grid)
License: MIT

Upgrades:
  - Uses word-boundary regex for ASCII terms so 'export'/'support' never false-match 'port'.
  - Separates static body readability check from actual <form> RFQ input coverage.
  - Sends standard browser User-Agent when auditing live URLs and handles 403/WAF gracefully.
"""
from __future__ import annotations

import argparse
import json
import re
import urllib.error
import urllib.request
from html.parser import HTMLParser
from pathlib import Path
from typing import Any

POLLUTION_TERMS = [
    "lorem ipsum",
    "dolor sit amet",
    "coffee shop",
    "bar stools",
    "outdoor sofa",
    "cafe chair",
    "cozy terrace",
    "示例公司",
    "建站模板",
]

RFQ_CHECKS: list[tuple[str, str, list[str], list[str]]] = [
    ("model_spec", "产品型号/规格 (Model / Spec)", [r"\bmodel\b", r"\bpart number\b", r"\bsku\b", "型号", "规格", "参数"], ["model", "sku", "part", "spec"]),
    ("quantity_moq", "采购数量/起订量 (Quantity / MOQ)", [r"\bquantity\b", r"\bqty\b", r"\bmoq\b", r"\bsets?\b", "数量", "套数", "起订"], ["qty", "quantity", "amount", "sets"]),
    ("process_options", "选配/加工工艺 (Options / Finish)", [r"\bplating\b", r"\bfinish\b", r"\bsleeve\b", r"\bcoating\b", "选配", "工艺", "镀层", "表面处理"], ["process", "finish", "option", "coating"]),
    ("drawing_revision", "图纸编号与版次 (Drawing Rev.)", [r"\bdrawing\b", r"\brev\.?\b", r"\brevision\b", r"\bcad\b", r"\bstep\b", "图纸", "版次", "图号"], ["drawing", "rev", "cad", "file"]),
    ("port_incoterms", "贸易条款/交货港 (Incoterms / Port)", [r"\bfob\b", r"\bcif\b", r"\bexw\b", r"\bincoterms?\b", r"\bport\b", "装运港", "交货港", "贸易条款"], ["port", "incoterm", "destination", "trade"]),
    ("lead_time", "目标交期/装船日 (Lead Time)", [r"\blead time\b", r"\bshipment date\b", r"\bdelivery\b", "交期", "装船", "交付周期"], ["lead", "date", "delivery", "ship"]),
]


class StaticTextExtractor(HTMLParser):
    def __init__(self) -> None:
        super().__init__()
        self._skip = 0
        self._in_form = 0
        self.has_form = False
        self.title_chunks: list[str] = []
        self._in_title = False
        self.text_chunks: list[str] = []
        self.h1_chunks: list[str] = []
        self._in_h1 = False
        self.meta_desc = ""
        self.form_fields: list[str] = []

    def handle_starttag(self, tag: str, attrs: list[tuple[str, str | None]]) -> None:
        t = tag.lower()
        attr_map = {k.lower(): (v or "") for k, v in attrs}
        if t in ("script", "style", "noscript"):
            self._skip += 1
        elif t == "form":
            self._in_form += 1
            self.has_form = True
        elif t == "title":
            self._in_title = True
        elif t == "h1":
            self._in_h1 = True
        elif t == "meta" and attr_map.get("name", "").lower() == "description":
            self.meta_desc = attr_map.get("content", "")
        elif t in ("input", "select", "textarea"):
            token = " ".join(attr_map.get(k, "") for k in ("name", "id", "placeholder", "aria-label")).lower().strip()
            if token:
                self.form_fields.append(token)

    def handle_endtag(self, tag: str) -> None:
        t = tag.lower()
        if t in ("script", "style", "noscript") and self._skip > 0:
            self._skip -= 1
        elif t == "form" and self._in_form > 0:
            self._in_form -= 1
        elif t == "title":
            self._in_title = False
        elif t == "h1":
            self._in_h1 = False

    def handle_data(self, data: str) -> None:
        if self._skip > 0:
            return
        cleaned = re.sub(r"\s+", " ", data).strip()
        if not cleaned:
            return
        if self._in_title:
            self.title_chunks.append(cleaned)
        if self._in_h1:
            self.h1_chunks.append(cleaned)
        self.text_chunks.append(cleaned)


def _matches_any(text_low: str, patterns: list[str]) -> bool:
    for pat in patterns:
        if pat.startswith(r"\b"):
            if re.search(pat, text_low):
                return True
        elif pat in text_low:
            return True
    return False


def audit_html(html_text: str) -> dict[str, Any]:
    parser = StaticTextExtractor()
    parser.feed(html_text)
    full_text = " ".join(parser.text_chunks)
    body_low = (full_text + " " + parser.meta_desc).lower()
    form_blob = " ".join(parser.form_fields).lower()

    pollution_hits = [term for term in POLLUTION_TERMS if term in body_low]
    present_fields: list[str] = []
    missing_fields: list[dict[str, str]] = []
    form_covered: list[str] = []
    for key, label, text_pats, form_hints in RFQ_CHECKS:
        in_body = _matches_any(body_low, text_pats)
        in_form = parser.has_form and any(h in form_blob for h in form_hints)
        if in_form:
            form_covered.append(key)
        if in_body:
            present_fields.append(key)
        else:
            missing_fields.append({"field": key, "label": label})

    body_score = round(70 * len(present_fields) / len(RFQ_CHECKS))
    form_score = round(30 * len(form_covered) / len(RFQ_CHECKS)) if parser.has_form else 0
    penalty = min(40, len(pollution_hits) * 15) + (0 if parser.meta_desc.strip() else 10)
    score = max(0, body_score + form_score - penalty)

    verdict = "PASS" if score >= 80 and not pollution_hits else "NEEDS_FIX"
    recommendations: list[str] = []
    if pollution_hits:
        recommendations.append(f"Remove template/off-topic crawl pollution terms: {', '.join(pollution_hits)}")
    if not parser.has_form:
        recommendations.append("Add a structured RFQ <form> directly on the product page.")
    if not parser.meta_desc.strip():
        recommendations.append("Add a specific <meta name='description'> containing product model, process, and delivery terms.")
    for m in missing_fields:
        recommendations.append(f"Expose {m['label']} in static HTML text and RFQ form fields.")

    return {
        "verdict": verdict,
        "score": score,
        "title": " ".join(parser.title_chunks),
        "h1": " ".join(parser.h1_chunks),
        "has_meta_description": bool(parser.meta_desc.strip()),
        "has_rfq_form": parser.has_form,
        "form_rfq_fields_covered": form_covered,
        "static_word_chars": len(full_text),
        "pollution_hits": pollution_hits,
        "rfq_fields_present": present_fields,
        "rfq_fields_missing": missing_fields,
        "recommendations": recommendations,
    }


def fetch_html(target: str) -> str:
    if target.startswith(("http://", "https://")):
        req = urllib.request.Request(
            target,
            headers={
                "User-Agent": "Mozilla/5.0 (compatible; B2BAICrawlAudit/2.0; +https://dayanqianji.com)",
                "Accept": "text/html,application/xhtml+xml",
            },
        )
        try:
            with urllib.request.urlopen(req, timeout=15) as resp:
                return resp.read().decode("utf-8", errors="ignore")
        except urllib.error.HTTPError as e:
            raise SystemExit(
                f"HTTP {e.code} fetching {target} (site may use WAF/Cloudflare). Save page HTML locally and run with --html <file>."
            )
    return Path(target).read_text(encoding="utf-8")


def main() -> int:
    ap = argparse.ArgumentParser(description="Audit industrial website HTML for AI crawl pollution & RFQ gaps")
    ap.add_argument("--html", required=True, help="Local HTML file path or https:// URL")
    args = ap.parse_args()
    res = audit_html(fetch_html(args.html))
    print(json.dumps(res, ensure_ascii=False, indent=2))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
