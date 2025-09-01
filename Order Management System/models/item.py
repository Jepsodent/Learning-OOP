class Item:
    def __init__(self, item_id:str, name:str , price:int):
        self._item_id = item_id
        self._name = name
        self._price = price
    
    
    @property
    def item_id(self):
        return self._item_id
    @property
    def name(self):
        return self._name
    @property
    def price(self):
        return self._price
