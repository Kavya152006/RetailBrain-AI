# RetailBrain AI – Technical Documentation

## 1. Project Overview
RetailBrain AI is a retail sales data quality and analytics project developed for Nisha's Daily Loaf, a fictional bread retail business.

The project focuses on identifying data quality issues, cleaning transaction records, reconciling daily sales reports, and producing transparent weekly sales summaries.

## 2. Business Scenario
- Business: Nisha's Daily Loaf
- Stores: College Corner (S001), Greenview Bakery (S002)
- Products: White Bread (P001), Whole-Wheat Bread (P002)
- Sales channels: Counter and Online
- Reporting period: 1 December 2026 to 14 December 2026
- Currency: INR

## 3. Technologies Used
- Python 3
- CSV files
- Python CSV module
- Visual Studio Code
- PowerShell

## 4. Project Methodology
1. Created synthetic store, product, transaction, and daily report datasets.
2. Preserved original files in the raw folder.
3. Created working copies for analysis.
4. Generated a preliminary sales summary.
5. Identified duplicate uploads and similar transactions.
6. Audited records without deleting original rows.
7. Reconciled transaction totals with daily reports.
8. Recorded discrepancies and investigation questions.
9. Independently recalculated weekly totals.
10. Created automated validation checks.

## 5. Data Quality Findings
- Original transaction records: 28
- Duplicate upload identified: R007
- Duplicate excluded from sales totals: 1
- Records preserved in audited file: 28
- Transactions contributing to totals: 27
- Confirmed-zero reports: 1
- Missing reports: 1
- Unresolved daily mismatches: 6

## 6. Weekly Preliminary Sales Summary

| Store | Week | Transaction Sales |
|---|---|---:|
| S001 | Week 1 | ₹840 |
| S002 | Week 1 | ₹595 |
| S001 | Week 2 | ₹4,260 |
| S002 | Week 2 | ₹992 |

These are duplicate-adjusted preliminary transaction totals, not fully verified final business sales.

## 7. Automated Validation
The validation program checks:
- Transaction row counts.
- Preservation of audited records.
- Duplicate exclusion.
- Contributing transaction count.
- Missing report count.
- Confirmed-zero report count.
- Missing report sales value.

All seven validation checks passed.

## 8. Limitations
Six daily sales mismatches remain unresolved, and one daily report is missing. Supporting evidence from the shop owner is required before confirming final sales figures.

The dataset is synthetic and does not represent actual business operations.

## 9. Conclusion
RetailBrain AI demonstrates a reproducible data quality workflow using Python and CSV files. It identifies duplicate uploads, preserves original records, tracks discrepancies, distinguishes missing reports from confirmed zero sales, and independently verifies calculations.