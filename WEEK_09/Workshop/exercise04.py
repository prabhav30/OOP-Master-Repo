from icontract import require, ensure, snapshot


class Product:
    @require(lambda quantity: type(quantity) is int and quantity >= 0)
    def __init__(self, name, quantity):
        self.name = name
        self.quantity = quantity

    @require(lambda amount: type(amount) is int and amount > 0)
    @snapshot(lambda self: self.quantity, name="quantity")
    @ensure(lambda OLD, self, amount: self.quantity == OLD.quantity + amount)
    def add_stock(self, amount):
        self.quantity += amount

    @require(lambda amount: type(amount) is int and amount > 0)
    @require(lambda self, amount: amount <= self.quantity)
    @snapshot(lambda self: self.quantity, name="quantity")
    @ensure(lambda OLD, self, amount: self.quantity == OLD.quantity - amount)
    def remove_stock(self, amount):
        self.quantity -= amount


p1 = Product("Keyboard", 20)
p1.add_stock(10)
print(p1.quantity)

p1.remove_stock(15)
print(p1.quantity)