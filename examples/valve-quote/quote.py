"""Valve quotation example. Integer fen, CNY. Python 3.9+, standard library only."""
import argparse
import json
import re

SETUP_FEN = 120000
MATERIAL_FEN = 26000
MATERIAL_LOSS_PERCENT = 4
MACHINING_FEN = 11500
SEAL_FEN = 2800
PAYMENT_BPS = 220
OWNER_BPS = 1200
TARGET_BPS = 1800
ONE = 10000


def as_fen(text):
    if not isinstance(text, str) or not re.fullmatch(r"[0-9]{1,5}(?:\.[0-9]{1,2})?", text):
        raise ValueError("Expected 0.01 through 99999.99, at most two decimal places.")
    whole, _, fraction = text.partition(".")
    value = int(whole) * 100 + int(fraction.ljust(2, "0"))
    if not 1 <= value <= 9999999:
        raise ValueError("Unit price is out of range.")
    return value


def money(fen):
    return f"{'-' if fen < 0 else ''}{abs(fen)//100}.{abs(fen)%100:02d}"


def rounded(n, d):
    """Nearest integer, ties away from zero. d is positive."""
    units, residual = divmod(abs(n), d)
    return (-1 if n < 0 else 1) * (units + int(2 * residual >= d))


def quote(qty, price="495.00"):
    """Return a reproducible quote review. No external data or approval calls."""
    if type(qty) is not int or not 1 <= qty <= 9999:
        raise ValueError("Quantity must be an integer from 1 to 9999.")
    unit = as_fen(price)
    sales = qty * unit
    materials = rounded(qty * MATERIAL_FEN * (100 + MATERIAL_LOSS_PERCENT), 100)
    production = materials + qty * (MACHINING_FEN + SEAL_FEN) + SETUP_FEN
    term = rounded(sales * PAYMENT_BPS, ONE)
    net = sales - production - term
    # Compare before rounding the payment charge or the displayed percentage.
    weighted = sales * (ONE - PAYMENT_BPS) - production * ONE
    if weighted < sales * OWNER_BPS:
        review = "quote_owner"
    elif weighted < sales * TARGET_BPS:
        review = "pricing_specialist"
    else:
        review = "verify_commercial_terms"
    ticks = rounded(weighted, sales)
    rate = money(ticks) + "%"
    if 0 < weighted < OWNER_BPS * sales and ticks == OWNER_BPS:
        rate = "<12.00%"
    elif weighted < TARGET_BPS * sales and ticks == TARGET_BPS:
        rate = "<18.00%"
    elif weighted and ticks == 0:
        rate = "<0.00%" if weighted < 0 else ">0.00%"
    denominator = qty * (ONE - TARGET_BPS - PAYMENT_BPS)
    target = (production * ONE + denominator - 1) // denominator
    values = {"unit": unit, "sales": sales, "materials": materials,
              "machining": qty * MACHINING_FEN, "seals": qty * SEAL_FEN,
              "setup": SETUP_FEN, "setup_per_unit": rounded(SETUP_FEN, qty),
              "production": production, "payment_cost": term, "balance": net,
              "target_unit": target}
    return {"currency": "CNY", "qty": qty, **{k: money(v) for k, v in values.items()},
            "balance_rate": rate, "review": review}


def main():
    cli = argparse.ArgumentParser(description="Compare batch quotes for DN80 valves in CNY.")
    cli.add_argument("--qty", type=int, nargs="+", default=[15, 120])
    cli.add_argument("--price", default="495.00", help="Unit price, e.g. 530.58")
    args = cli.parse_args()
    try:
        results = [quote(n, args.price) for n in args.qty]
    except ValueError as exc:
        cli.error(str(exc))
    print(json.dumps(results, indent=2))


if __name__ == "__main__":
    main()
