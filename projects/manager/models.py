# Ahmed Salama | Inventory records
from dataclasses import dataclass
from validation import validate_item, validate_task


@dataclass
class Item:
    id: str
    name: str
    category: str
    quantity: int
    price: str
    reorder: int

    def __post_init__(self):
        self.price = validate_item(self)

    def low(self):
        return self.quantity <= self.reorder


@dataclass
class Task:
    id: str
    title: str
    description: str
    priority: str
    status: str
    due: str
    item_id: str = ""

    def __post_init__(self):
        validate_task(self)
