from models import Item , Customer , Order
from random import randint

class OrderService:
    def create_order(self, customer:Customer, items:list[Item]):
        order_id = int(randint(1, 1000))
        return Order(order_id, customer, items)
    
        

