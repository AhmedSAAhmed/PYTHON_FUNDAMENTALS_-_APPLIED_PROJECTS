# Ahmed Salama | Inventory and related work
from models import Item, Task
from decimal import Decimal
from dataclasses import replace


class InventoryManager:
    def __init__(self,records):
        self.records = records

    def items(self):
        return [r for r in self.records.values() if isinstance(r,Item)]

    def value(self):
        return sum(i.quantity*Decimal(i.price) for i in self.items())

    def low(self):
        return [i for i in self.items() if i.low()]


class TaskManager:
    def __init__(self,records):
        self.records = records

    def check_reference(self,task):
        if task.item_id and not isinstance(self.records.get(task.item_id),Item):
            raise ValueError("Unknown item")

    def complete(self,key):
        if not isinstance(self.records[key],Task):
            raise ValueError("Enter a task ID")
        self.records[key] = replace(self.records[key],status="done")


class Manager:
    def __init__(self):
        self.records = {}
        self.inventory = InventoryManager(self.records)
        self.tasks = TaskManager(self.records)

    def put(self, obj, edit=False):
        if (obj.id in self.records) != edit:
            raise ValueError("Duplicate or missing ID")
        if edit and type(self.records[obj.id]) != type(obj):
            raise ValueError("Record type mismatch")
        if isinstance(obj,Task):
            self.tasks.check_reference(obj)
        self.records[obj.id] = obj

    def delete(self,key):
        if any(t.item_id == key for t in self.of(Task)):
            raise ValueError("Item has tasks")
        del self.records[key]

    def complete(self,key):
        self.tasks.complete(key)

    def search(self,text):
        return [r for r in self.records.values() if text.casefold() in str(r).casefold()]

    def of(self,kind):
        return [r for r in self.records.values() if isinstance(r,kind)]

    def value(self):
        return self.inventory.value()

    def low(self):
        return self.inventory.low()
