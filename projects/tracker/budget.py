# Ahmed Salama | Python Fundamentals & Applied Projects
from decimal import Decimal
from expenses import select


def summary(rows, month):
    limit = Decimal(rows.get("budget-"+month, {}).get("amount", "0"))
    totals = {}
    for r in select(rows, month):
        name = r["category"]
        totals[name] = totals.get(name, 0) + Decimal(r["amount"])
    spent = sum(totals.values(), Decimal(0))
    return totals, spent, limit - spent
