import csv
from datetime import date
from pathlib import Path

start = date(2018, 1, 1)
end = date(2018, 4, 1)

# 1. Load the customer ID → destination state lookup.
state_by_customer = {}
with open("data/raw/olist_customers_dataset.csv", encoding="utf-8-sig", newline="") as file:
    for customer in csv.DictReader(file):
        state_by_customer[customer["customer_id"]] = customer["customer_state"].strip()

eligible_count = 0
missing_state = 0
state_counts = {}

# 2. Check each order's dates and count delays by destination.
with open("data/raw/olist_orders_dataset.csv", encoding="utf-8-sig", newline="") as file:
    for order in csv.DictReader(file):
        if order["order_status"] != "delivered":
            continue

        try:
            purchased = date.fromisoformat(order["order_purchase_timestamp"][:10])
            delivered = date.fromisoformat(order["order_delivered_customer_date"][:10])
            promised = date.fromisoformat(order["order_estimated_delivery_date"][:10])
        except ValueError:
            continue

        if not (start <= purchased < end):
            continue

        days_late = (delivered - promised).days
        eligible_count += 1

        if eligible_count <= 3:
            print(order["order_id"], purchased, promised, delivered, days_late)

        state = state_by_customer.get(order["customer_id"])
        if not state:
            missing_state += 1
            continue

        counts = state_counts.setdefault(
            state,
            {"eligible_orders": 0, "late_orders": 0, "severely_late_orders": 0},
        )
        counts["eligible_orders"] += 1

        if days_late > 0:
            counts["late_orders"] += 1
        if days_late >= 3:
            counts["severely_late_orders"] += 1

# 3. Rank the states and export one row per state for Tableau.
ranked_states = sorted(
    state_counts.items(),
    key=lambda item: (
        -item[1]["severely_late_orders"],
        -item[1]["late_orders"],
        item[0],
    ),
)

output = Path("data/processed/delivery_by_state.csv")
output.parent.mkdir(parents=True, exist_ok=True)

fields = [
    "customer_state",
    "eligible_orders",
    "late_orders",
    "late_rate_pct",
    "severely_late_orders",
]

with output.open("w", encoding="utf-8", newline="") as file:
    writer = csv.DictWriter(file, fieldnames=fields)
    writer.writeheader()

    for state, counts in ranked_states:
        late_rate = 100 * counts["late_orders"] / counts["eligible_orders"]
        writer.writerow({
            "customer_state": state,
            **counts,
            "late_rate_pct": round(late_rate, 2),
        })

print("Eligible orders:", eligible_count)
print("Orders with no usable state:", missing_state)
print(f"Wrote {len(ranked_states)} states to {output}")