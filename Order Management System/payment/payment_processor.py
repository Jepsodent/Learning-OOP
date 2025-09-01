from .payment_method import PaymentMethod

# Bergantung pada abstract not the implementation (DIP)
class PaymentProcessor:
    def process_payment(self, method:PaymentMethod, amount:int ):
        print(f"amount nya : {amount}")
        print(method.pay(amount))
        return 