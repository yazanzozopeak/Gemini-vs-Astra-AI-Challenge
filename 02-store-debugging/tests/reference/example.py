from datetime import date
from store import Cart, Product, Store

shop = Store([Product("DESK", "Desk lamp", 4500)], {"DESK": 12})
cart = Cart()
cart.add("DESK", 2)
order = shop.checkout(cart, date(2026, 12, 27))
print(shop.invoice(order.number))
