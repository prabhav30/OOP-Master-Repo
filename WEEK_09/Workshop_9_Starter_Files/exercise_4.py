from icontract import require, ensure, snapshot, invariant

# TODO: Add the contracts described in the handout.

class Product:
    def __init__(self, name, quantity):
        self.name = name
        self.quantity = quantity

    def add_stock(self, amount):
        self.quantity += amount

    def remove_stock(self, amount):
        self.quantity -= amount

p1 = Product("Keyboard", 20)
p1.add_stock(10)
print(p1.quantity)
p1.remove_stock(15)
print(p1.quantity)
# p1.remove_stock(20)
