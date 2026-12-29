"""Private test oracle; execute only against a locally selected implementation."""
import unittest
from datetime import date, timedelta
from store import Store, Product, Coupon, Cart, StoreError

TODAY = date(2026, 12, 27)
CATALOG = [Product("LAMP", "Desk lamp", 4500),
           Product("BAG", "Canvas bag", 2500),
           Product("MUG", "Travel mug", 1500),
           Product("PIN", "Enamel pin", 499)]
COUPONS = [Coupon("SAVE20", "percent", 20, TODAY),
           Coupon("FIX10", "fixed", 1000, TODAY),
           Coupon("GIFT", "fixed", 20000, TODAY),
           Coupon("OLD", "fixed", 500, TODAY - timedelta(days=1)),
           Coupon("MIN", "fixed", 500, TODAY, 5000)]


def shop():
    return Store(CATALOG, {p.sku: 20 for p in CATALOG}, COUPONS)


def cart(**quantities):
    c = Cart()
    for sku, n in quantities.items():
        c.add(sku, n)
    return c


class Defects(unittest.TestCase):
    def test_B01_add_same_sku(self):
        c = cart(BAG=2)
        c.add("BAG", 3)
        self.assertEqual(c.quantities, {"BAG": 5})
        self.assertEqual(shop().quote(c, TODAY, fulfillment="pickup").subtotal, 12500)

    def test_B02_percent_once(self):
        q = shop().quote(cart(LAMP=1, BAG=1), TODAY, "SAVE20", "pickup")
        self.assertEqual((q.discount, q.net), (1400, 5600))
        self.assertEqual(q.total, 6048)
        s = shop()
        s.coupons["FIFTEEN"] = Coupon("FIFTEEN", "percent", 15, TODAY)
        self.assertEqual(s.quote(cart(PIN=1), TODAY, "FIFTEEN", "pickup").discount, 74)

    def test_B03_nonzero_pickup(self):
        q = shop().quote(cart(BAG=1), TODAY, "GIFT", "pickup")
        self.assertEqual((q.net, q.total), (100, 108))
        self.assertGreater(q.total, 0)
        order = shop().checkout(cart(LAMP=2), TODAY, "GIFT", "pickup")
        self.assertEqual(order.quote.total, 108)

    def test_B04_expired_coupon(self):
        with self.assertRaises(StoreError):
            shop().quote(cart(BAG=1), TODAY, "OLD", "pickup")

    def test_B05_shipping_net_threshold(self):
        q = shop().quote(cart(LAMP=1, BAG=1, MUG=1), TODAY, "FIX10")
        self.assertEqual(q.net, 7500)
        self.assertEqual(q.shipping, 0)
        s = shop()
        s.coupons["FIX11"] = Coupon("FIX11", "fixed", 1100, TODAY)
        q = s.quote(cart(LAMP=1, BAG=1, MUG=1), TODAY, "FIX11")
        self.assertEqual(q.net, 7400)
        self.assertEqual(q.shipping, 700)

    def test_B06_decrement_exact_quantity(self):
        s = shop()
        s.checkout(cart(LAMP=3, MUG=2), TODAY, fulfillment="pickup")
        self.assertEqual((s.inventory["LAMP"], s.inventory["MUG"]), (17, 18))

    def test_B07_refund_paid_not_catalog(self):
        s = shop()
        order = s.checkout(cart(BAG=2), TODAY, "FIX10", "pickup")
        r = s.return_items(order.number, "BAG", 1, "R-A", TODAY)
        self.assertEqual(r.amount, 2160)
        r = s.return_items(order.number, "BAG", 1, "R-B", TODAY)
        self.assertEqual(r.amount, 2160)

    def test_B08_receipt_idempotency(self):
        s = shop()
        order = s.checkout(cart(BAG=3), TODAY, fulfillment="pickup")
        first = s.return_items(order.number, "BAG", 1, "R-A", TODAY)
        before = (s.inventory["BAG"], order.returned["BAG"], dict(s.refunds))
        replay = s.return_items(order.number, "BAG", 1, "R-A", TODAY)
        self.assertEqual(replay, first)
        self.assertEqual((s.inventory["BAG"], order.returned["BAG"], s.refunds), before)
        with self.assertRaises(StoreError):
            s.return_items(order.number, "BAG", 2, "R-A", TODAY)

    def test_B09_shipping_not_taxable(self):
        q = shop().quote(cart(PIN=1), TODAY)
        self.assertEqual((q.shipping, q.tax), (700, 40))
        self.assertEqual(q.total, 1239)

    def test_B10_invoice_reconciles(self):
        s = shop()
        order = s.checkout(cart(MUG=1), TODAY)
        inv = s.invoice(order.number)
        self.assertEqual(inv["total"], order.quote.total)
        self.assertEqual(inv["total"], inv["merchandise"] + inv["shipping"] + inv["tax"])


class Controls(unittest.TestCase):
    def test_cart_add_distinct_remove(self):
        c = cart(BAG=1, MUG=2)
        c.remove("BAG")
        c.remove("UNKNOWN")
        self.assertEqual(c.quantities, {"MUG": 2})

    def test_invalid_quantities(self):
        c = Cart()
        for n in (0, -1, 1.5, True):
            with self.subTest(n=n), self.assertRaises(StoreError):
                c.add("BAG", n)

    def test_empty_invalid_sku_and_fulfillment(self):
        s = shop()
        for c in (Cart(), cart(UNKNOWN=1)):
            with self.assertRaises(StoreError):
                s.quote(c, TODAY)
        with self.assertRaises(StoreError):
            s.quote(cart(BAG=1), TODAY, fulfillment="teleport")

    def test_oversell_atomic(self):
        s = shop()
        c = cart(LAMP=21)
        original = dict(s.inventory)
        with self.assertRaises(StoreError):
            s.checkout(c, TODAY)
        self.assertEqual(s.inventory, original)
        self.assertFalse(s.orders)
        self.assertEqual(c.quantities, {"LAMP": 21})

    def test_quote_is_pure(self):
        s = shop()
        c = cart(MUG=2)
        before = dict(s.inventory)
        a = s.quote(c, TODAY, fulfillment="pickup")
        self.assertEqual(a, s.quote(c, TODAY, fulfillment="pickup"))
        self.assertEqual(s.inventory, before)
        self.assertEqual(c.quantities, {"MUG": 2})
        self.assertFalse(s.orders)

    def test_fixed_coupon_case_and_expiry_boundary(self):
        s = shop()
        q = s.quote(cart(BAG=1), TODAY, "fix10", "pickup")
        self.assertEqual((q.subtotal, q.discount, q.net, q.total), (2500, 1000, 1500, 1620))

    def test_unknown_coupon_and_minimum(self):
        s = shop()
        for code in ("NOPE", "MIN"):
            with self.assertRaises(StoreError):
                s.quote(cart(MUG=1), TODAY, code, "pickup")
        self.assertEqual(s.quote(cart(BAG=2), TODAY, "MIN", "pickup").discount, 500)

    def test_pickup_and_free_shipping_boundary(self):
        s = shop()
        self.assertEqual(s.quote(cart(BAG=1), TODAY, fulfillment="pickup").shipping, 0)
        self.assertEqual(s.quote(cart(BAG=3), TODAY).shipping, 0)
        self.assertEqual(s.quote(cart(BAG=2, MUG=1), TODAY).shipping, 700)

    def test_checkout_snapshots_and_sequence(self):
        s = shop()
        c = cart(BAG=1)
        a = s.checkout(c, TODAY, fulfillment="pickup")
        self.assertFalse(c.quantities)
        c.add("MUG")
        b = s.checkout(c, TODAY, fulfillment="pickup")
        self.assertNotEqual(a.number, b.number)
        self.assertEqual(a.quantities, {"BAG": 1})
        self.assertEqual(s.inventory["BAG"], 19)
        self.assertEqual(s.invoice(a.number)["total"], 2700)

    def test_return_outside_window_and_oversized(self):
        s = shop()
        order = s.checkout(cart(BAG=1), TODAY, fulfillment="pickup")
        for n,d in ((1,TODAY+timedelta(days=31)), (1,TODAY-timedelta(days=1)), (2,TODAY),(0,TODAY)):
            with self.assertRaises(StoreError):
                s.return_items(order.number,"BAG",n,"R-A",d)
        self.assertEqual(order.returned,{})
        self.assertFalse(s.refunds)

    def test_return_boundary_and_restock(self):
        s = shop()
        order = s.checkout(cart(BAG=1), TODAY, fulfillment="pickup")
        r = s.return_items(order.number, "BAG", 1, "R-A", TODAY+timedelta(days=30))
        self.assertEqual(r.amount, 2700)
        self.assertEqual(s.inventory["BAG"], 20)
        with self.assertRaises(StoreError):
            s.return_items(order.number,"BAG",1,"R-B",TODAY+timedelta(days=30))

    def test_cent_conservation_in_allocator(self):
        s = shop()
        order = s.checkout(cart(PIN=3, MUG=1), TODAY, "FIX10", "pickup")
        self.assertEqual(sum(sum(v) for v in order.unit_paid.values()), order.quote.net + order.quote.tax)
        self.assertEqual(len(order.unit_paid["PIN"]),3)
        self.assertTrue(all(x>0 for x in order.unit_paid["PIN"]))

    def test_invalid_coupon_configuration(self):
        s = shop()
        s.coupons["BAD"] = Coupon("BAD","percent",101,TODAY)
        with self.assertRaises(StoreError):
            s.quote(cart(BAG=1),TODAY,"BAD")

    def test_case_insensitive_catalog_coupon(self):
        s = Store(CATALOG, {p.sku:20 for p in CATALOG},
                  [Coupon("mixedCase", "fixed", 100, TODAY)])
        self.assertEqual(s.quote(cart(BAG=1), TODAY, "MIXEDCASE", "pickup").discount, 100)

    def test_invalid_return_receipt_and_quantity(self):
        s = shop()
        order = s.checkout(cart(BAG=1), TODAY, fulfillment="pickup")
        for receipt, n in (("", 1), ("R", False), ("R", 1.5)):
            with self.assertRaises(StoreError):
                s.return_items(order.number,"BAG",n,receipt,TODAY)

    def test_reference_money_rounding_without_shipping(self):
        self.assertEqual(shop().quote(cart(PIN=1), TODAY, fulfillment="pickup").total, 539)


    def test_catalog_price_type_and_range(self):
        for value in (2500.0, 12.5, True, False, "2500", None, -10, 99):
            with self.subTest(value=value), self.assertRaises(StoreError):
                Store([Product("A","Item",value)], {"A":2})
        s = Store([Product("A","Item",100)], {"A":2})
        self.assertEqual(s.quote(cart(A=1),TODAY,fulfillment="pickup").net,100)

    def test_catalog_price_after_replacement(self):
        for value in (2500.0, 12.5, True, False, "2500", -1):
            with self.subTest(value=value):
                s = shop()
                s.products["BAG"] = Product("BAG","Canvas bag",value)
                with self.assertRaises(StoreError):
                    s.quote(cart(BAG=1),TODAY,fulfillment="pickup")

    def test_percentage_type_and_range(self):
        for value in (12.5, 20.0, True, False, "20", None, -1, 101):
            with self.subTest(value=value):
                coupon=Coupon("BAD","percent",value,TODAY)
                with self.assertRaises(StoreError):
                    Store(CATALOG, {p.sku:20 for p in CATALOG},[coupon])
                s=shop(); s.coupons["BAD"]=coupon
                with self.assertRaises(StoreError):
                    s.quote(cart(BAG=1),TODAY,"BAD","pickup")

    def test_fixed_coupon_type_and_range(self):
        for value in (100.0, 12.5, True, False, "100", None, -1):
            with self.subTest(value=value):
                coupon=Coupon("BAD","fixed",value,TODAY)
                with self.assertRaises(StoreError):
                    Store(CATALOG, {p.sku:20 for p in CATALOG},[coupon])
                s=shop(); s.coupons["BAD"]=coupon
                with self.assertRaises(StoreError):
                    s.quote(cart(BAG=1),TODAY,"BAD","pickup")

    def test_coupon_minimum_type_and_range(self):
        for minimum in (100.0, 0.5, True, False, "100", None, -1):
            with self.subTest(minimum=minimum):
                coupon=Coupon("BAD","fixed",100,TODAY,minimum)
                with self.assertRaises(StoreError):
                    Store(CATALOG, {p.sku:20 for p in CATALOG},[coupon])
                s=shop(); s.coupons["BAD"]=coupon
                with self.assertRaises(StoreError):
                    s.quote(cart(BAG=1),TODAY,"BAD","pickup")

    def test_invalid_coupon_checkout_atomic(self):
        s=shop(); c=cart(BAG=1)
        s.coupons["BAD"]=Coupon("BAD","percent",12.5,TODAY)
        initial=dict(s.inventory)
        with self.assertRaises(StoreError):
            s.checkout(c,TODAY,"BAD","pickup")
        self.assertEqual(s.inventory,initial)
        self.assertEqual(s.orders,{})
        self.assertEqual(s.refunds,{})
        self.assertEqual(c.quantities,{"BAG":1})

    def test_valid_integer_types_across_operations(self):
        for coupon in (Coupon("BOUND","percent",0,TODAY,0),
                       Coupon("BOUND","fixed",100,TODAY,2500),
                       Coupon("BOUND","percent",12,TODAY,2500)):
            with self.subTest(kind=coupon.kind,value=coupon.value):
                s=Store(CATALOG, {p.sku:20 for p in CATALOG},[coupon])
                order=s.checkout(cart(BAG=1),TODAY,"BOUND","pickup")
                self.assertTrue(all(type(v) is int for v in vars(order.quote).values()))
                inv=s.invoice(order.number)
                self.assertTrue(all(type(v) is int for k,v in inv.items() if k!="order"))
                self.assertTrue(all(type(v) is int for v in order.unit_paid["BAG"]))
                self.assertIs(type(s.return_items(order.number,"BAG",1,"R1",TODAY).amount),int)


if __name__ == "__main__":
    unittest.main(verbosity=2)
