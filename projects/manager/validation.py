# Ahmed Salama | Inventory field validation
from decimal import Decimal, InvalidOperation
from datetime import date
import re


def identifier(s):
    if not isinstance(s,str) or not re.fullmatch(r"[A-Za-z0-9_-]+",s):
        raise ValueError("Use letters, digits, underscore or dash")


def validate_item(item):
    identifier(item.id)
    if not all(type(n) is int and n>=0 for n in (item.quantity,item.reorder)):
        raise ValueError("Expected nonnegative counts")
    if not all(isinstance(s,str) and s.strip() for s in (item.name,item.category)):
        raise ValueError("Name and category required")
    try:
        n = Decimal(str(item.price))
        if n.is_finite() and 0 <= n < 10**12 and n == n.quantize(Decimal(".01")):
            return format(n,".2f")
    except InvalidOperation:
        pass
    raise ValueError("Invalid AED price")


def validate_task(task):
    identifier(task.id)
    if task.item_id != "":
        identifier(task.item_id)
    if not all(isinstance(s,str) and s.strip() for s in (task.title,task.description,task.due)):
        raise ValueError("Fill all task fields")
    date.fromisoformat(task.due)
    if task.priority not in ("low","normal","high") or task.status not in ("open","done"):
        raise ValueError("Invalid priority or status")
