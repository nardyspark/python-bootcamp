# TODO: Define a Wallet class
# TODO: Give it an amount attribute that starts at initial_amount (default 0)
class Wallet:
    def __init__(self, init_amount: int=0):
        self.amount = init_amount

transport_wallet = Wallet(500)
print("Transport Budget:", transport_wallet.amount)

food_wallet = Wallet()
food_wallet.amount+=300
print("Food Budget:", food_wallet.amount)
