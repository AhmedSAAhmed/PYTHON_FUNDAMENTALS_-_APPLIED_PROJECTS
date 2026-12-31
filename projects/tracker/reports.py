# Ahmed Salama | Python Fundamentals & Applied Projects
from budget import summary


def report(rows, month):
    totals, spent, left = summary(rows, month)
    label = "Over budget" if left < 0 else "Remaining"
    return "\n".join([f"{k}: AED {v:.2f}" for k,v in totals.items()] +
                     [f"Spent: AED {spent:.2f}", f"{label}: AED {abs(left):.2f}"])
