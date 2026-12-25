
import csv
from collections import defaultdict

transaction_totals = defaultdict(float)

with open("transactions_audited.csv", "r", newline="", encoding="utf-8-sig") as file:
    reader = csv.DictReader(file)

    for row in reader:
        if row["cleaning_status"] == "DUPLICATE_EXCLUDED":
            continue

        key = (row["store_id"], row["sale_date"])

        quantity = int(row["quantity"])
        price = float(row["unit_price_inr"])
        discount = float(row["discount_percent"])

        sales = quantity * price * (1 - discount / 100)
        transaction_totals[key] += sales

with open("daily_reports_working.csv", "r", newline="", encoding="utf-8-sig") as file:
    reader = csv.DictReader(file)

    print("RECONCILIATION AFTER DUPLICATE EXCLUSION")
    print("----------------------------------------")

    for row in reader:
        key = (row["store_id"], row["report_date"])
        status = row["report_status"]

        if status == "MISSING":
            print(key, "MISSING REPORT")
            continue

        reported = float(row["reported_sales_inr"])
        actual = transaction_totals[key]

        result = "MATCH" if actual == reported else "MISMATCH"

        print(key, "Transactions:", actual,
              "Reported:", reported, result)
