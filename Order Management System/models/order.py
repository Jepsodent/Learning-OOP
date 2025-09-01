from .customer import Customer
from .item import Item

class Order:
    def __init__(self, order_id:int, customer:Customer ,items:list[Item])->None:
        self._order_id = order_id
        self._customer = customer
        self._items = items
        self._total_price = self.calculate_total_price()
        self._status = "Pending"

    def calculate_total_price(self)->int:
        total = 0
        for item in self._items:
            total += item.price
        return total

