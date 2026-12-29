"""In-memory retail order service. All money amounts are integer USD cents."""
from dataclasses import dataclass, field
from datetime import date


class StoreError(ValueError):
    pass


@dataclass(frozen=True)
class Product:
    sku: str
    name: str
    price: int


@dataclass(frozen=True)
class Coupon:
    code: str
    kind: str
    value: int
    valid_through: date
    minimum: int = 0


@dataclass
class Cart:
    quantities: dict[str, int] = field(default_factory=dict)

    def add(self, sku: str, quantity: int = 1) -> None:
        if type(quantity) is not int or quantity <= 0:
            raise StoreError("Quantity must be a positive integer")
        self.quantities[sku] = self.quantities.get(sku, 0) + quantity

    def remove(self, sku: str) -> None:
        self.quantities.pop(sku, None)


@dataclass(frozen=True)
class Quote:
    subtotal: int
    discount: int
    net: int
    shipping: int
    tax: int
    total: int


@dataclass
class Order:
    number: str
    quantities: dict[str, int]
    unit_paid: dict[str, list[int]]
    quote: Quote
    placed: date
    returned: dict[str, int] = field(default_factory=dict)


@dataclass(frozen=True)
class Refund:
    receipt: str
    order: str
    sku: str
    quantity: int
    amount: int


class Store:
    STANDARD_SHIPPING = 700
    FREE_SHIPPING = 7500
    MINIMUM_MERCHANDISE = 100
    TAX_PERCENT = 8
    RETURN_DAYS = 30

    def __init__(self, products: list[Product], inventory: dict[str, int],
                 coupons: list[Coupon] = ()):
        self.products = {p.sku: p for p in products}
        self.inventory = dict(inventory)
        self.coupons = {c.code.upper(): c for c in coupons}
        self.orders: dict[str, Order] = {}
        self.refunds: dict[str, Refund] = {}
        self._next = 1
        for product in products:
            self._validate_price(product.price)
        for coupon in coupons:
            self._validate_coupon(coupon)
        if any(type(n) is not int or n < 0 for n in self.inventory.values()):
            raise StoreError("Invalid inventory")

    def _validate_price(self, price: int) -> None:
        if type(price) is not int or price < self.MINIMUM_MERCHANDISE:
            raise StoreError("Invalid product price")

    @staticmethod
    def _validate_coupon(coupon: Coupon) -> None:
        if type(coupon.value) is not int or type(coupon.minimum) is not int:
            raise StoreError("Coupon amounts must be integers")
        if coupon.minimum < 0 or coupon.value < 0:
            raise StoreError("Invalid coupon amount")
        if coupon.kind not in ("percent", "fixed"):
            raise StoreError("Invalid coupon kind")
        if coupon.kind == "percent" and coupon.value > 100:
            raise StoreError("Invalid coupon percentage")

    def _subtotal(self, cart: Cart) -> int:
        if not cart.quantities:
            raise StoreError("Cart is empty")
        total = 0
        for sku, quantity in cart.quantities.items():
            if sku not in self.products or type(quantity) is not int or quantity <= 0:
                raise StoreError("Invalid cart item")
            if quantity > self.inventory.get(sku, 0):
                raise StoreError("Insufficient inventory")
            price = self.products[sku].price
            self._validate_price(price)
            total += price * quantity
        return total

    def _discount(self, code: str | None, subtotal: int, today: date) -> int:
        if not code:
            return 0
        coupon = self.coupons.get(code.upper())
        if coupon is None:
            raise StoreError("Coupon unavailable")
        self._validate_coupon(coupon)
        if today > coupon.valid_through:
            raise StoreError("Coupon expired")
        if subtotal < coupon.minimum:
            raise StoreError("Coupon minimum not met")
        if coupon.kind == "percent" and 0 <= coupon.value <= 100:
            return subtotal * coupon.value // 100
        if coupon.kind == "fixed" and coupon.value >= 0:
            return coupon.value
        raise StoreError("Invalid coupon")

    def quote(self, cart: Cart, today: date, code: str | None = None,
              fulfillment: str = "shipping") -> Quote:
        if fulfillment not in ("shipping", "pickup"):
            raise StoreError("Unknown fulfillment method")
        subtotal = self._subtotal(cart)
        savings = self._discount(code, subtotal, today)
        net = max(self.MINIMUM_MERCHANDISE, subtotal - savings)
        discount = subtotal - net
        shipping = 0 if fulfillment == "pickup" or net >= self.FREE_SHIPPING else self.STANDARD_SHIPPING
        tax = (net * self.TAX_PERCENT + 50) // 100
        return Quote(subtotal, discount, net, shipping, tax, net + shipping + tax)

    def _allocate(self, cart: Cart, quote: Quote) -> dict[str, list[int]]:
        # Spread the paid merchandise and tax over individual units in SKU order.
        # Cumulative integer allocation preserves every cent.
        paid = quote.net + quote.tax
        allocations = {}
        before = 0
        for sku, quantity in sorted(cart.quantities.items()):
            price = self.products[sku].price
            units = []
            for _ in range(quantity):
                after = before + price
                units.append(paid * after // quote.subtotal -
                             paid * before // quote.subtotal)
                before = after
            allocations[sku] = units
        return allocations

    def checkout(self, cart: Cart, today: date, code: str | None = None,
                 fulfillment: str = "shipping") -> Order:
        quote = self.quote(cart, today, code, fulfillment)
        number = f"ORD-{self._next:04d}"
        order = Order(number, dict(cart.quantities), self._allocate(cart, quote),
                      quote, today)
        for sku, quantity in order.quantities.items():
            self.inventory[sku] -= quantity
        self.orders[number] = order
        self._next += 1
        cart.quantities.clear()
        return order

    def invoice(self, number: str) -> dict:
        order = self.orders[number]
        q = order.quote
        return {"order": number, "subtotal": q.subtotal, "discount": q.discount,
                "merchandise": q.net, "shipping": q.shipping, "tax": q.tax,
                "total": q.total}

    def return_items(self, number: str, sku: str, quantity: int,
                     receipt: str, today: date) -> Refund:
        if not receipt:
            raise StoreError("Receipt required")
        if type(quantity) is not int or quantity <= 0:
            raise StoreError("Invalid return")
        previous = self.refunds.get(receipt)
        if previous is not None:
            if (previous.order, previous.sku, previous.quantity) != (number, sku, quantity):
                raise StoreError("Receipt already used")
            return previous
        order = self.orders[number]
        age = (today - order.placed).days
        if not 0 <= age <= self.RETURN_DAYS:
            raise StoreError("Return window closed")
        if sku not in order.quantities:
            raise StoreError("Invalid return")
        start = order.returned.get(sku, 0)
        end = start + quantity
        if end > order.quantities[sku]:
            raise StoreError("Quantity exceeds purchased items")
        amount = sum(order.unit_paid[sku][start:end])
        refund = Refund(receipt, number, sku, quantity, amount)
        self.inventory[sku] += quantity
        order.returned[sku] = end
        self.refunds[receipt] = refund
        return refund
