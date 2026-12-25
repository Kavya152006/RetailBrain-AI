import csv
from collections import defaultdict

totals = defaultdict(float)
row_counts = defaultdict(int)

with open("transactions_working.csv", "r", newline="") as file:
    reader = csv.DictReader(file)

    for row in reader:
        store = row["store_id"]
        date = row["sale_date"]

        week = "Week 1" if date <= "2026-12-07" else "Week 2"

        quantity = int(row["quantity"])
        price = float(row["unit_price_inr"])
        discount = float(row["discount_percent"])

        sales = quantity * price * (1 - discount / 100)

        key = (store, week)

        totals[key] += sales
        row_counts[key] += 1

print("PRELIMINARY SALES SUMMARY")
print("-------------------------")

for store in ["S001", "S002"]:
    for week in ["Week 1", "Week 2"]:
        key = (store, week)

        print(
            store,
            week,
            "Rows:", row_counts[key],
            "Sales: ₹", round(totals[key], 2)
        )
