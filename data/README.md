# GlobalCorp practice dataset

Invented procure-to-pay data for a fictional manufacturer, covering invoices dated 2024 and 2025. No real person, company or account appears in it. You can open the files in Excel or load them with Python or SQL.

To rebuild them, run `python3 scripts/chapter-1/generate_dataset.py` from the top folder.

| File | Rows | Columns |
|---|---|---|
| `vendors.csv` | 500 | vendor_id, vendor_name, country, tax_id, bank_account, created_by, created_date, category |
| `employees.csv` | 300 | employee_id, name, department, bank_account, home_address |
| `purchase_orders.csv` | 8,000 | po_id, vendor_id, requester_id, amount, po_date |
| `goods_receipts.csv` | 7,500 | receipt_id, po_id, received_value, receipt_date |
| `invoices.csv` | 12,000 | invoice_id, vendor_id, po_id, invoice_number, amount, invoice_date |
| `approvals.csv` | 12,000 | invoice_id, approver_id, approval_date |
| `payments.csv` | 11,500 | payment_id, invoice_id, amount, payment_date, bank_account_paid |
| `bank_changes.csv` | 200 | vendor_id, change_date, changed_by, old_account, new_account |
| `answer_key.csv` | see below | case_type, vendor_id, invoice_id, payment_id |

## How the tables connect

- `vendor_id`, `po_id` and `invoice_id` link the tables.
- `created_by`, `requester_id`, `approver_id` and `changed_by` are employee IDs.
- A blank `po_id` means the invoice has no purchase order (about 5% of invoices).
- One purchase order can cover several invoices.
- An invoice with no row in `payments.csv` has not been paid.
- `vendors.bank_account` is the vendor's latest account.

## The answer key

`answer_key.csv` lists the planted problems, so leave it closed until you have looked for them yourself. Vendor-level problems (a bank account shared with an employee, and similar vendor names) have one row per vendor. The others have one row per invoice.
