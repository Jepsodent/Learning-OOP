from abc import ABC, abstractmethod

# konsep DIP dan LIP akan terpenuhi , juga Polymorphism.
class PaymentMethod(ABC):
    @abstractmethod
    def pay(self, amount):
        pass

class CashPayment(PaymentMethod):
    def pay(self, amount):
        return f"{amount} berhasil dibayar cash!"        


class EwalletPayment(PaymentMethod):
    def pay(self, amount):
        return f"{amount} berhasil dibayar ewallet!"        
        
    
