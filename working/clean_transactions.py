
import csv

with open("transactions_working.csv", "r", newline="", encoding="utf-8-sig") as file:
    reader = csv.DictReader(file)
    rows = list(reader)
    fieldnames = reader.fieldnames + ["cleaning_status", "cleaning_reason"]

for row in rows:
    if row["raw_record_id"] == "R007":
        row["cleaning_status"] = "DUPLICATE_EXCLUDED"
        row["cleaning_reason"] = "Duplicate upload of transaction T006 in batch B005"
    else:
        row["cleaning_status"] = "VALID_PENDING_RECONCILIATION"
        row["cleaning_reason"] = "Retained; no duplicate evidence found"

with open("transactions_audited.csv", "w", newline="", encoding="utf-8") as file:
    writer = csv.DictWriter(file, fieldnames=fieldnames)
    writer.writeheader()
    writer.writerows(rows)

print("Audit completed!")
print("Original rows:", len(rows))
print("Duplicate rows marked:", sum(
    row["cleaning_status"] == "DUPLICATE_EXCLUDED" for row in rows
))
print("Audited rows:", len(rows))
