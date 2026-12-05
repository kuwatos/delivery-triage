import csv
from datetime import date

start = date(2018, 1, 1)  # Q1 2018 window start (inclusive)
end = date(2018, 4, 1)    # Q1 2018 window end (exclusive)
eligible_count = 0

with open("data/raw/olist_orders_dataset.csv", encoding="utf-8-sig", newline="") as file:
    orders = csv.DictReader(file)

    for order in orders:
        if order["order_status"] != "delivered":
            continue

        try:
            # Slice YYYY-MM-DD from timestamp strings
            purchased = date.fromisoformat(order["order_purchase_timestamp"][:10])
            delivered = date.fromisoformat(order["order_delivered_customer_date"][:10])
            promised = date.fromisoformat(order["order_estimated_delivery_date"][:10])
        except ValueError:
            continue  # Skip missing or malformed dates

        if not (start <= purchased < end):
            continue

        days_late = (delivered - promised).days  # Positive = late, negative = early
        eligible_count += 1

        if eligible_count <= 3:  # Preview first three matching orders
            print(order["order_id"], purchased, promised, delivered, days_late)

print("Eligible orders:", eligible_count)