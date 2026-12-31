# Ahmed Salama | Python Fundamentals & Applied Projects
from validation import validate, amount
from uuid import uuid4


def put(rows, day, description, category, value, key=None):
    if key and key not in rows:
        raise KeyError(key)
    if category == "@budget":
        key = "budget-" + day
    elif key and rows[key]["category"] == "@budget":
        raise ValueError("Use the budget menu")
    key = key or uuid4().hex
    rows[key] = validate(dict(id=key, date=day, description=description,
                              category=category, amount=str(amount(value))))
    return key


def select(rows, month, category=""):
    return [r for r in rows.values() if r["date"][:7] == month
            and r["category"] != "@budget" and (not category or r["category"] == category)]
