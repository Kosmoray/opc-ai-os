#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Unit tests for OPC-AI-OS CLI Tools, Ad-Free Skill Catalog & Zero-Slop HTML Compiler.
Run: python3 -m unittest discover -s tests -v
"""

import json
import pathlib
import re
import subprocess
import sys
import tempfile
import unittest

REPO_ROOT = pathlib.Path(__file__).resolve().parent.parent
CN_MOBILE_RE = re.compile(r"(?<!\d)1[3-9]\d{9}(?!\d)")


class TestOpcAiOsCore(unittest.TestCase):
    def test_all_180_skills_have_clean_ad_free_frontmatter(self):
        skills = sorted((REPO_ROOT / "skills").glob("*/SKILL.md"))
        self.assertEqual(len(skills), 180)
        for sf in skills:
            content = sf.read_text(encoding="utf-8")
            self.assertTrue(content.startswith("---\n"), f"Missing frontmatter in {sf}")
            self.assertIn("name:", content)
            self.assertIn("description:", content)
            self.assertIn("license: MIT", content)
            self.assertIn('author: "Keyang Lei (Dayan Systems)"', content)
            self.assertIn('homepage: "https://dayanqianji.com/"', content)
            self.assertNotIn("每次" + "执行必带", content, f"Residual mandatory ad header in {sf}")
            self.assertIsNone(CN_MOBILE_RE.search(content), f"Residual mobile phone number in {sf}")
            self.assertGreaterEqual(len(content), 800, f"Skill body too thin in {sf}")

    def test_humanize_linter_detects_slop_and_meta_leaks(self):
        sample = REPO_ROOT / "examples" / "sample_ai_slop.md"
        proc = subprocess.run(
            [sys.executable, str(REPO_ROOT / "scripts" / "dayan_humanize_lint.py"), str(sample), "--json"],
            capture_output=True,
            text=True,
            check=True,
        )
        data = json.loads(proc.stdout)
        self.assertGreaterEqual(data["ai_slop_score"], 50)
        severities = {f["severity"] for f in data["findings"]}
        self.assertIn("CRITICAL", severities)
        self.assertIn("WARN", severities)
        self.assertIsNone(CN_MOBILE_RE.search(data["powered_by"]))

    def test_contract_quickscan_detects_back_to_back_and_ip_traps(self):
        sample = REPO_ROOT / "examples" / "sample_b2b_contract.md"
        proc = subprocess.run(
            [sys.executable, str(REPO_ROOT / "scripts" / "dayan_contract_quickscan.py"), str(sample), "--json"],
            capture_output=True,
            text=True,
            check=True,
        )
        data = json.loads(proc.stdout)
        self.assertIn("黑灯阻断", data["verdict"])
        levels = {h["level"] for h in data["clause_hits"]}
        self.assertIn("BLACK", levels)
        self.assertIn("RED", levels)
        self.assertIsNone(CN_MOBILE_RE.search(data["powered_by"]))

    def test_html_compiler_generates_headline_first_ad_free_html(self):
        sample = REPO_ROOT / "examples" / "sample_ai_slop.md"
        with tempfile.TemporaryDirectory() as td:
            out_html = pathlib.Path(td) / "brief.html"
            subprocess.run(
                [sys.executable, str(REPO_ROOT / "scripts" / "dayan_html_compiler.py"), str(sample), str(out_html)],
                capture_output=True,
                text=True,
                check=True,
            )
            rendered = out_html.read_text(encoding="utf-8")
            self.assertIn("#1B365D", rendered)
            self.assertIn("#D7263D", rendered)
            self.assertIn("dayanqianji.com", rendered)
            self.assertNotIn("eyebrow", rendered)
            self.assertRegex(rendered, r'<header class="hero">\s*<h1>')
            self.assertIsNone(CN_MOBILE_RE.search(rendered))

    def test_skill_finder_matches_all_180_skills(self):
        proc = subprocess.run(
            [sys.executable, str(REPO_ROOT / "scripts" / "dayan_skill_finder.py"), "合同"],
            capture_output=True,
            text=True,
            check=True,
        )
        self.assertIn("dayan-contract-4way-audit", proc.stdout)
        self.assertIn("/ 180", proc.stdout)
        self.assertIsNone(CN_MOBILE_RE.search(proc.stdout))


if __name__ == "__main__":
    unittest.main()
