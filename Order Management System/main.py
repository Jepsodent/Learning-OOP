from models import Customer, Item, Order
from payment import PaymentProcessor , CashPayment , EwalletPayment
from order_service import OrderService

service = OrderService()
payment = PaymentProcessor()


customer1 = Customer("Jeff", "123")
fruit = Item("123","mango",10)
pizza = Item("231", "pizza", 20)


log = service.create_order(customer1, [fruit, pizza])

payment.process_payment(CashPayment(), log.calculate_total_price())
payment.process_payment(EwalletPayment(), log.calculate_total_price())

