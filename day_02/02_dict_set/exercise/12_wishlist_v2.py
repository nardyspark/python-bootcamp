def print_order(order):
    print("order")
    for prod, info in order.items():
        print(f"\t {prod}: {info}")

def print_orders(orders):
    for order in orders:
        print_order(order)
wishlist = [
    {
        "product": "corn",
        "Info": "1ha",
        "qty": 10,
        "price":200,
    },
{
    "product": "rice",
    "Info": "2ha",
    "qty": 20,
    "price":300,
},
]
print_orders(wishlist)

