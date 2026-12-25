
import csv
from collections import defaultdict

transaction_totals = defaultdict(float)
report_totals = defaultdict(float)

# Verify transaction totals, excluding the identified duplicate
with open("transactions_audited.csv", newline="", encoding="utf-8-sig") as file:
    for row in csv.DictReader(file):
        if row["cleaning_status"] == "DUPLICATE_EXCLUDED":
            continue

        date = row["sale_date"]
        week = "Week 1" if date <= "2026-12-07" else "Week 2"
        key = (row["store_id"], week)

        quantity = int(row["quantity"])
        price = float(row["unit_price_inr"])
        discount = float(row["discount_percent"])

        transaction_totals[key] += quantity * price * (1 - discount / 100)

# Verify daily report totals, excluding missing reports
with open("daily_reports_working.csv", newline="", encoding="utf-8-sig") as file:
    for row in csv.DictReader(file):
        if row["report_status"] == "MISSING":
            continue

        date = row["report_date"]
        week = "Week 1" if date <= "2026-12-07" else "Week 2"
        key = (row["store_id"], week)

        report_totals[key] += float(row["reported_sales_inr"])

# Display independent calculations
print("INDEPENDENT WEEKLY VERIFICATION")
print("--------------------------------")

for store in ["S001", "S002"]:
    for week in ["Week 1", "Week 2"]:
        key = (store, week)
        print(
            store, week,
            "Transactions:", transaction_totals[key],
            "Daily reports:", report_totals[key]
        )
