
# TODO: Product(product_code, name, stock=0) stores all three values
# TODO: restock(quantity) adds to stock
# TODO: sell(quantity) takes from stock
# TODO: rename(new_name) raises ValueError for a blank name, then saves the stripped name
# TODO: __str__ returns "P001 Keyboard (10)"

class Product:
    def __init__(self, pcode, name, stock):
        self.pcode=pcode
        self.name = name
        self.stock=stock
    def restock(self, quantity):
        if quantity<=0:
            print("Invalid input")
        else:
            self.stock+=quantity
    def sell(self, quantity):
        if quantity<=0:
            print("Invalid input")
        elif quantity>self.stock:
            print("Insufficient Quantity")
        else:
            self.stock-=quantity
    def rename(self, new_name):
        if new_name=="":
            print("Invalid input")
        else:
            self.name = new_name
    def __str__(self) -> str:
        return f"Account: {self.pcode} Name: {self.name} Quantity: {self.stock}"

    def calculate_fee(self):
        raise NotImplementedError

keyboard = PhysicalProduct(pcode="P001", name="Keyboard", stock=10)  # TODO: Product("P001", "Keyboard", 10)
# mouse = None  # TODO: Product("P002", "Mouse", 25)
class PhysicalProduct(Product):
    def __init__(self, pcode, name, stock, weight):
        super().__init__(pcode, name, stock)



keyboard.sell(30)
keyboard.restock(3)
keyboard.rename(" Mech Minard Keyboard")

print(keyboard)

