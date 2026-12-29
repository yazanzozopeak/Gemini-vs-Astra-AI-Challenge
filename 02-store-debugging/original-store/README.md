# Cedar Cart — local order service

Small fictional retailer, implemented in Python 3.12 using only the standard library. No network, payment gateway, real customer data or persistence.

## Operating contract

- All prices and amounts are integer cents (Python int exactly; booleans and floats are not valid amounts). Product price is at least 100 cents; quantities are positive integers. Adding an existing SKU increases its quantity. Removing the SKU removes the entire line.
- Inventory is checked when quoting and checking out. Quotes never mutate state. Successful checkout consumes exactly the purchased units, captures a snapshot and empties the cart. A rejected checkout has no side effects.
- A single optional coupon, case-insensitive, may be nonnegative fixed integer cents or integer percent (0–100). The coupon minimum must be nonnegative integer cents. Invalid numeric inputs are rejected with StoreError; invalid catalog or coupon data is checked on setup and on use. Percent savings round down to cents. Coupons are valid through their inclusive expiry date, and minimum spend is measured before discounts. A valid coupon is applied once. After discount, nonempty merchandise costs at least $1.00; no negative totals.
- Standard shipping is $7.00, waived when the discounted merchandise is at least $75.00. Optional store pickup (fulfillment="pickup") is always free. Merchandise tax is 8%, rounded half up to cents; shipping is not taxable. Final amount is merchandise + shipping + tax. An invoice must reproduce the order snapshot and reconcile exactly to the charged amount.
- Returns are accepted from purchase date through day 30 inclusive. Quantity can never exceed the purchased unreturned units. Refund the actual allocated merchandise and tax paid for each returned unit, not the catalog price or shipping. Use cumulative proportional integer allocation in alphabetical SKU order; a complete return refunds exactly the original merchandise + tax. Restock the quantity actually returned. Replaying an identical receipt returns the same refund without additional side effects; reusing a receipt with different details is rejected.
- The caller supplies the business date explicitly for reproducible behavior. Unknown order IDs may raise KeyError. Invalid store operations raise StoreError. Keep the public interface and all ordinary behavior compatible.

## Run
```sh
python example.py
```
