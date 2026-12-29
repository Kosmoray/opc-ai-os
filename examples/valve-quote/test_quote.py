"""Run from this directory with python3 -B -m unittest -v."""
import json
import subprocess
import sys
from decimal import Decimal as D, ROUND_CEILING, ROUND_HALF_UP
import unittest
from pathlib import Path

if __package__:
    from .quote import quote
else:
    from quote import quote

SCRIPT = str(Path(__file__).resolve().with_name("quote.py"))


class TestQuote(unittest.TestCase):
    def test_same_product_smaller_order(self):
        rows = [(15, "80.00", "7401.00", "163.35", "-139.35", "-1.88%", "618.30", "quote_owner"),
                (120, "10.00", "50808.00", "1306.80", "7285.20", "12.26%", "530.58",
                 "pricing_specialist")]
        for n, *expected in rows:
            row = quote(n)
            self.assertEqual([row[k] for k in ("setup_per_unit", "production", "payment_cost",
                                                "balance", "balance_rate", "target_unit", "review")],
                             expected)

    def test_setup_applied_once_even_when_split_is_not_exact(self):
        for n in [1, 7, 13, 15, 120, 9999]:
            row = quote(n)
            self.assertEqual(D(row["production"]), D("413.40") * n + 1200)
            self.assertEqual(row["setup"], "1200.00")

    def test_all_order_sizes_and_one_cent_below_target(self):
        for n in range(1, 10000):
            floor = ((D("413.4") + D(1200) / n) / D("0.798")).quantize(
                D("0.01"), rounding=ROUND_CEILING)
            self.assertEqual(quote(n)["target_unit"], str(floor))
            self.assertEqual(quote(n, str(floor))["review"], "verify_commercial_terms")
            self.assertEqual(quote(n, str(floor - D("0.01")))["review"], "pricing_specialist")

    def test_rounding_cannot_approve_a_quote(self):
        self.assertEqual(quote(120, "530.57")["review"], "pricing_specialist")
        self.assertEqual(quote(120, "530.57")["balance_rate"], "<18.00%")
        self.assertEqual(quote(120, "530.58")["review"], "verify_commercial_terms")
        self.assertEqual(quote(120, "493.47")["review"], "quote_owner")
        self.assertEqual(quote(120, "493.48")["review"], "pricing_specialist")

    def test_decimal_reference_for_costs(self):
        for n in [1, 3, 15, 120, 9999]:
            for p in ["0.01", "2.50", "495.00", "530.57", "530.58", "99999.99"]:
                cost = (D(p) * n * D("0.022")).quantize(D("0.01"), rounding=ROUND_HALF_UP)
                row = quote(n, p)
                self.assertEqual(D(row["payment_cost"]), cost)
                self.assertEqual(D(row["balance"]), D(p)*n - D("413.40")*n - 1200 - cost)

    def test_invalid_values(self):
        for qty in [0, -1, 10000, 1.2, True, None, "12"]:
            with self.assertRaises(ValueError):
                quote(qty)
        for value in ["0", "0.001", "-1", "100000", "1e5", "inf", "NaN", " ", None, 495]:
            with self.assertRaises(ValueError):
                quote(1, value)

    def test_integer_price(self):
        self.assertEqual(quote(15, "495"), quote(15, "495.00"))

    def test_cli(self):
        data = json.loads(subprocess.check_output([sys.executable, "-B", SCRIPT]))
        self.assertEqual(data, [quote(15), quote(120)])
        cmd = [sys.executable, "-B", SCRIPT, "--qty", "1", "0"]
        bad = subprocess.run(cmd, capture_output=True)
        self.assertNotEqual(bad.returncode, 0)
        self.assertFalse(bad.stdout)


if __name__ == "__main__":
    unittest.main()
