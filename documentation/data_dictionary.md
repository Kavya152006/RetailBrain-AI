# RetailBrain AI - Data Dictionary

## 1. store_products.csv
Contains store and product master information.

- store_id: Unique ID of each store.
- store_name: Name of the store.
- location: Store location.
- product_id: Unique ID of each product.
- product_name: Name of the bread product.
- unit_price: Selling price per unit in INR.

## 2. transactions_raw.csv
Contains individual sales transaction records.

- raw_record_id: Unique ID for each uploaded row.
- transaction_id: Unique ID for each transaction.
- store_id: Store where the sale occurred.
- sale_date: Date of the sale.
- customer_id: Customer identifier.
- product_id: Product sold.
- quantity: Number of units sold.
- unit_price_inr: Price per unit.
- discount_percent: Discount applied.
- sales_channel: Counter or Online.
- order_type: Regular or Event.
- event_reference: Reference for special orders.
- source_file: Original source filename.
- upload_batch_id: Upload batch identifier.

## 3. daily_reports_raw.csv
Contains daily sales reports submitted by each store.

- report_id: Unique report identifier.
- store_id: Store submitting the report.
- report_date: Date covered by the report.
- submitted_at: Date and time the report was submitted.
- reported_sales_inr: Sales amount reported in INR.
- report_status: SUBMITTED, CONFIRMED_ZERO, or MISSING.
- source_file: Original report filename.

## Important Data Rules

1. Raw files must never be modified.
2. Every transaction must be traceable to its source.
3. Duplicate uploads must be investigated before removal.
4. Similar transactions are not automatically duplicates.
5. Missing reports must not be treated as zero sales.
6. All cleaning decisions must be documented.
7. Reported totals must be independently verified.