
import csv

def read_csv(path):
    with open(path, "r", newline="", encoding="utf-8-sig") as file:
        return list(csv.DictReader(file))


transactions = read_csv("working/transactions_working.csv")
audited = read_csv("working/transactions_audited.csv")
reports = read_csv("working/daily_reports_working.csv")

print("RETAILBRAIN AI - DATA VALIDATION")
print("--------------------------------")

checks = []

checks.append(("Raw transaction rows", len(transactions) == 28))
checks.append(("Audited rows preserved", len(audited) == 28))

duplicates = [
    row for row in audited
    if row["cleaning_status"] == "DUPLICATE_EXCLUDED"
]
checks.append(("One duplicate excluded", len(duplicates) == 1))

contributing = [
    row for row in audited
    if row["cleaning_status"] != "DUPLICATE_EXCLUDED"
]
checks.append(("27 contributing transactions", len(contributing) == 27))

missing = [
    row for row in reports
    if row["report_status"] == "MISSING"
]
checks.append(("One missing report", len(missing) == 1))

confirmed_zero = [
    row for row in reports
    if row["report_status"] == "CONFIRMED_ZERO"
]
checks.append(("One confirmed-zero report", len(confirmed_zero) == 1))

checks.append((
    "Missing report has no sales value",
    len(missing) == 1 and
    missing[0]["reported_sales_inr"].strip() == ""
))

for name, passed in checks:
    print(("PASS" if passed else "FAIL") + " - " + name)

print("--------------------------------")
print("All checks passed:", all(passed for _, passed in checks))
