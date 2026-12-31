# Ahmed Salama | Python Fundamentals & Applied Projects
from pathlib import Path
from expenses import put, select
from storage import save, load, csv
from reports import report
from prompts import ask, counter
from validation import amount


def main(path=Path("expenses.csv")):
    saved = counter()
    while True:
        try:
            rows = load(path)
            cmd = input("budget/add/list/report/edit/delete/export/quit > ").strip()
            if cmd == "quit":
                print("Changes saved this session:", saved(0))
                return
            if cmd == "budget":
                put(rows, input("YYYY-MM: "), "Limit", "@budget", ask("AED: ", amount))
            elif cmd in ("edit","add"):
                key = input("ID: ") if cmd == "edit" else None
                put(rows, input("YYYY-MM-DD: "), input("Description: "),
                    input("Category: "), ask("AED: ", amount), key)
            elif cmd == "delete":
                del rows[input("ID: ")]
            elif cmd == "list":
                for r in select(rows, input("Month: "), input("Category or Enter: ")):
                    print(r)
                continue
            elif cmd in ("report","export"):
                result = report(rows, input("Month: "))
                print(result)
                if cmd == "export":
                    Path("report.txt").write_text(result, encoding="utf-8")
                continue
            else:
                continue
            save(path, rows)
            saved()
        except (ValueError, KeyError, csv.Error, OSError) as e:
            print("No write. Check input or restore a verified .bak copy.", e)
            if not path.exists():
                continue
            try:
                load(path)
            except (ValueError, csv.Error, OSError):
                return


if __name__ == "__main__":
    main()
