# Ahmed Salama | Python Fundamentals & Applied Projects
from pathlib import Path
from storage import FileManager, Item, Task, load, save, export
from prompts import ask, counter
import logging


def main(path=Path("stock.json")):
    logging.basicConfig(filename="errors.log",level=logging.ERROR)
    store = FileManager(path)
    saved = counter()
    while True:
        try:
            m = store.read()
            cmd = input("item/task/edit/list/search/low/value/complete/delete/export/quit > ")
            if cmd == "quit":
                print("Changes saved this session:", saved(0))
                return
            if cmd in ("item","task","edit"):
                key = input("ID: ")
                kind = type(m.records[key]) if cmd=="edit" else Item if cmd=="item" else Task
                values = {k:ask(k+": ",t) for k,t in kind.__annotations__.items() if k!="id"}
                m.put(kind(key,**values),cmd=="edit")
            elif cmd in ("delete","complete"):
                getattr(m,cmd)(input("ID: "))
            elif cmd in ("list","search","low","value","export"):
                if cmd=="export":
                    export(m)
                elif cmd=="value":
                    print(f"AED {m.value():.2f}")
                else:
                    for row in m.low() if cmd=="low" else m.search(input("Find: ") if cmd=="search" else ""):
                        print(row)
                continue
            else:
                continue
            store.write(m)
            saved()
        except (OSError,ValueError,TypeError,KeyError) as e:
            logging.exception("Operation rejected")
            print("Check fields or restore a verified .bak copy.",e)
            try:
                load(path)
            except (OSError,ValueError,TypeError,KeyError):
                return


if __name__ == "__main__":
    main()

