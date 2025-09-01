class Customer:
    def __init__(self, name, customer_id):
        self._name = name
        self._customer_id = customer_id

    @property
    def name(self):
        return self._name
    
    @property
    def customer_id(self):
        return self._customer_id
    
    
    