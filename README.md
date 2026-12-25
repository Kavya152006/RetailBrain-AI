# RetailBrain AI – Retail Sales Data Engineering

## 1. Project Overview
RetailBrain AI is a retail sales data engineering project designed for a fictional bread business called Nisha's Daily Loaf.

The business operates two stores and sells White Bread and Whole-Wheat Bread through Counter and Online channels.

The project focuses on preparing reliable sales data for future retail analytics and AI applications.

## 2. Problem Statement
Retail businesses may face:
- Duplicate transaction uploads.
- Differences between transaction records and daily sales reports.
- Missing daily reports.
- Large event orders that need separate attention.
- Inconsistent sales information.

This project identifies and documents these data-quality problems.

## 3. Dataset Information
- Business: Nisha's Daily Loaf
- Stores: 2
- Products: 2
- Sales channels: 2
- Reporting period: 1–14 December 2026
- Currency: INR
- Dataset: Synthetic data

## 4. Methodology
1. Created store and product master data.
2. Prepared raw transaction records and daily reports.
3. Created working copies without modifying raw files.
4. Generated preliminary sales summaries using Python.
5. Identified duplicate and similar transactions.
6. Compared transaction totals with daily reports.
7. Recorded missing reports and unresolved discrepancies.
8. Created an audited transaction dataset.
9. Independently recalculated weekly totals.
10. Prepared business questions and proposed improvement tests.

## 5. Tools and Technologies
- Python
- CSV
- Visual Studio Code
- Git and GitHub (for version control and submission)

## 6. Current Data Quality Findings
- Original transaction rows: 28
- Duplicate upload identified: 1
- Rows preserved in audited dataset: 28
- Rows included in adjusted transaction totals: 27
- Confirmed-zero reports: 1
- Missing reports: 1
- Remaining unresolved daily mismatches: 6

## 7. Weekly Preliminary Results

| Store | Week | Transaction Sales |
|---|---|---:|
| S001 | Week 1 | ₹840 |
| S002 | Week 1 | ₹595 |
| S001 | Week 2 | ₹4,260 |
| S002 | Week 2 | ₹992 |

These are duplicate-adjusted transaction totals, not fully verified final business sales.

## 8. Limitations
Six daily mismatches and one missing report remain unresolved because supporting business evidence has not been supplied.

The dataset is synthetic. Proposed business changes have not yet been tested with real business operations.

## 9. Conclusion
RetailBrain AI demonstrates how data cleaning, duplicate detection, reconciliation, independent verification, and documentation can improve the reliability of retail sales data.

The project preserves original records and makes unresolved issues visible instead of assuming missing or conflicting information is correct.