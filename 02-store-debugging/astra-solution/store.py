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
        if not isinstance(sku, str):
            raise StoreError("Invalid SKU")
        if type(quantity) is not int or quantity <= 0:
            raise StoreError("Quantity must be a positive integer")

        if sku in self.quantities:
            existing = self.quantities[sku]
            if type(existing) is not int or existing <= 0:
                raise StoreError("Invalid cart item")
            self.quantities[sku] = existing + quantity
        else:
            self.quantities[sku] = quantity

    def remove(self, sku: str) -> None:
        if not isinstance(sku, str):
            raise StoreError("Invalid SKU")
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
        self.products: dict[str, Product] = {}
        self.coupons: dict[str, Coupon] = {}

        for product in products:
            self._validate_product(product)
            self.products[product.sku] = product

        for coupon in coupons:
            self._validate_coupon(coupon)
            self.coupons[coupon.code.upper()] = coupon

        self.inventory = dict(inventory)
        for sku, quantity in self.inventory.items():
            if not isinstance(sku, str):
                raise StoreError("Invalid inventory SKU")
            self._validate_inventory(quantity)

        self.orders: dict[str, Order] = {}
        self.refunds: dict[str, Refund] = {}

        # Public Order objects remain mutable for API compatibility.
        # Business operations use independent, authoritative snapshots.
        self._order_records: dict[str, Order] = {}
        self._next = 1

    @staticmethod
    def _validate_date(value: date) -> None:
        # A business date is a calendar date, not a datetime or a timestamp.
        if type(value) is not date:
            raise StoreError("Invalid business date")

    @staticmethod
    def _validate_inventory(quantity: int) -> None:
        if type(quantity) is not int or quantity < 0:
            raise StoreError("Invalid inventory")

    def _validate_price(self, price: int) -> None:
        if type(price) is not int or price < self.MINIMUM_MERCHANDISE:
            raise StoreError("Invalid product price")

    def _validate_product(self, product: Product) -> None:
        if not isinstance(product, Product):
            raise StoreError("Invalid product")
        if not isinstance(product.sku, str):
            raise StoreError("Invalid product SKU")
        if not isinstance(product.name, str):
            raise StoreError("Invalid product name")
        self._validate_price(product.price)

    @staticmethod
    def _validate_coupon(coupon: Coupon) -> None:
        if not isinstance(coupon, Coupon):
            raise StoreError("Invalid coupon")
        if not isinstance(coupon.code, str):
            raise StoreError("Invalid coupon code")
        if type(coupon.valid_through) is not date:
            raise StoreError("Invalid coupon expiration date")
        if type(coupon.value) is not int or type(coupon.minimum) is not int:
            raise StoreError("Coupon amounts must be integers")
        if coupon.minimum < 0 or coupon.value < 0:
            raise StoreError("Invalid coupon amount")
        if coupon.kind not in ("percent", "fixed"):
            raise StoreError("Invalid coupon kind")
        if coupon.kind == "percent" and coupon.value > 100:
            raise StoreError("Invalid coupon percentage")

    def _subtotal(self, cart: Cart) -> int:
        if not isinstance(cart, Cart) or not isinstance(cart.quantities, dict):
            raise StoreError("Invalid cart")
        if not cart.quantities:
            raise StoreError("Cart is empty")

        total = 0
        for sku, quantity in cart.quantities.items():
            if (
                not isinstance(sku, str)
                or type(quantity) is not int
                or quantity <= 0
            ):
                raise StoreError("Invalid cart item")

            product = self.products.get(sku)
            if product is None:
                raise StoreError("Invalid cart item")

            self._validate_product(product)
            if product.sku != sku:
                raise StoreError("Invalid catalog entry")

            available = self.inventory.get(sku, 0)
            self._validate_inventory(available)
            if quantity > available:
                raise StoreError("Insufficient inventory")

            total += product.price * quantity

        return total

    def _discount(self, code: str | None, subtotal: int, today: date) -> int:
        if code is None:
            return 0
        if not isinstance(code, str):
            raise StoreError("Invalid coupon code")

        # Preserve the existing empty-string convention for no coupon.
        if not code:
            return 0

        key = code.upper()
        coupon = self.coupons.get(key)
        if coupon is None:
            raise StoreError("Coupon unavailable")

        self._validate_coupon(coupon)
        if coupon.code.upper() != key:
            raise StoreError("Invalid coupon entry")
        if today > coupon.valid_through:
            raise StoreError("Coupon expired")
        if subtotal < coupon.minimum:
            raise StoreError("Coupon minimum not met")

        if coupon.kind == "percent":
            return subtotal * coupon.value // 100

        return coupon.value

    def quote(self, cart: Cart, today: date, code: str | None = None,
              fulfillment: str = "shipping") -> Quote:
        self._validate_date(today)

        if fulfillment not in ("shipping", "pickup"):
            raise StoreError("Unknown fulfillment method")

        subtotal = self._subtotal(cart)
        savings = self._discount(code, subtotal, today)

        # A nonempty cart always retains at least $1.00 of merchandise.
        net = max(self.MINIMUM_MERCHANDISE, subtotal - savings)
        discount = subtotal - net

        if fulfillment == "pickup" or net >= self.FREE_SHIPPING:
            shipping = 0
        else:
            shipping = self.STANDARD_SHIPPING

        # Integer half-up rounding. Shipping is not taxable.
        tax = (net * self.TAX_PERCENT + 50) // 100
        total = net + shipping + tax

        return Quote(subtotal, discount, net, shipping, tax, total)

    def _allocate(self, cart: Cart, quote: Quote) -> dict[str, list[int]]:
        # Spread paid merchandise and tax over individual units in SKU order.
        # Differences between cumulative integer allocations preserve every
        # cent, including rounding remainders. Shipping is never refundable.
        paid = quote.net + quote.tax
        allocations: dict[str, list[int]] = {}
        before = 0

        for sku, quantity in sorted(cart.quantities.items()):
            price = self.products[sku].price
            units = []

            for _ in range(quantity):
                after = before + price
                units.append(
                    paid * after // quote.subtotal
                    - paid * before // quote.subtotal
                )
                before = after

            allocations[sku] = units

        return allocations

    @staticmethod
    def _copy_order(order: Order) -> Order:
        # Quote and date are immutable. Copy all mutable order containers,
        # including the individual per-SKU allocation lists.
        return Order(
            number=order.number,
            quantities=dict(order.quantities),
            unit_paid={
                sku: list(units)
                for sku, units in order.unit_paid.items()
            },
            quote=order.quote,
            placed=order.placed,
            returned=dict(order.returned),
        )

    def checkout(self, cart: Cart, today: date, code: str | None = None,
                 fulfillment: str = "shipping") -> Order:
        # Complete validation and snapshot preparation before committing
        # inventory, order numbering, order records or cart changes.
        quote = self.quote(cart, today, code, fulfillment)
        number = f"ORD-{self._next:04d}"

        record = Order(
            number=number,
            quantities=dict(cart.quantities),
            unit_paid=self._allocate(cart, quote),
            quote=quote,
            placed=today,
        )
        public_order = self._copy_order(record)

        remaining = {
            sku: self.inventory[sku] - quantity
            for sku, quantity in record.quantities.items()
        }

        self.inventory.update(remaining)
        self._order_records[number] = record
        self.orders[number] = public_order
        self._next += 1

        # Cart accepts an existing dictionary. Do not clear store inventory
        # if the caller supplied that same dictionary as the cart contents.
        if cart.quantities is self.inventory:
            cart.quantities = {}
        else:
            cart.quantities.clear()

        return public_order

    def invoice(self, number: str) -> dict:
        if not isinstance(number, str):
            raise StoreError("Invalid order number")

        order = self._order_records[number]
        q = order.quote

        return {
            "order": order.number,
            "subtotal": q.subtotal,
            "discount": q.discount,
            "merchandise": q.net,
            "shipping": q.shipping,
            "tax": q.tax,
            "total": q.total,
        }

    def return_items(self, number: str, sku: str, quantity: int,
                     receipt: str, today: date) -> Refund:
        if not isinstance(receipt, str) or not receipt:
            raise StoreError("Receipt required")
        if not isinstance(number, str):
            raise StoreError("Invalid order number")
        if not isinstance(sku, str):
            raise StoreError("Invalid return")
        if type(quantity) is not int or quantity <= 0:
            raise StoreError("Invalid return")

        self._validate_date(today)

        # Receipt identity is global. Replays must work even after all units
        # have been returned or the original return window has closed.
        previous = self.refunds.get(receipt)
        if previous is not None:
            if (
                previous.order != number
                or previous.sku != sku
                or previous.quantity != quantity
            ):
                raise StoreError("Receipt already used")
            return previous

        order = self._order_records[number]
        age = (today - order.placed).days
        if not 0 <= age <= self.RETURN_DAYS:
            raise StoreError("Return window closed")

        if sku not in order.quantities:
            raise StoreError("Invalid return")

        start = order.returned.get(sku, 0)
        end = start + quantity
        if end > order.quantities[sku]:
            raise StoreError("Quantity exceeds purchased items")

        # Refund exactly the next unreturned units from the purchase
        # snapshot, independent of subsequent catalog or price changes.
        amount = sum(order.unit_paid[sku][start:end])

        available = self.inventory.get(sku, 0)
        self._validate_inventory(available)

        refund = Refund(receipt, number, sku, quantity, amount)

        # Commit only after all validation and calculations have succeeded.
        self.inventory[sku] = available + quantity
        order.returned[sku] = end
        self.refunds[receipt] = refund

        # Keep the caller-visible Order's return information current without
        # allowing that mutable object to determine future return eligibility.
        public_order = self.orders.get(number)
        if isinstance(public_order, Order):
            if isinstance(public_order.returned, dict):
                public_order.returned[sku] = end
            else:
                public_order.returned = dict(order.returned)

        return refund
