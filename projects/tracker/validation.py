# Ahmed Salama | Python Fundamentals & Applied Projects
from datetime import date
from decimal import Decimal, InvalidOperation
import re


def amount(value):
    try:
        n = Decimal(str(value))
        if n.is_finite() and 0 < n < 10**12 and n == n.quantize(Decimal(".01")):
            return n.quantize(Decimal(".01"))
    except InvalidOperation:
        pass
    raise ValueError("Use a positive amount with at most two decimals")


def validate(row):
    if not all(isinstance(s, str) and s.strip() for s in row.values()):
        raise ValueError("Missing text")
    if not re.fullmatch(r"[A-Za-z0-9_-]+", row["id"]):
        raise ValueError("Bad ID")
    budget = row["category"] == "@budget"
    day = row["date"] + ("-01" if budget else "")
    if date.fromisoformat(day).isoformat() != day:
        raise ValueError("Use ISO dates")
    amount(row["amount"])
    return row
