# Chapter 1: Introduction

## Generate the dataset

Build the synthetic GlobalCorp practice dataset with an answer key.

```text
Write a Python script, using only pandas, numpy and the standard library, that generates a synthetic procure-to-pay dataset for a fictional manufacturer called GlobalCorp and saves each table as a CSV file. Use a fixed random seed so results are repeatable.

Tables and sizes:
- vendors (500): vendor_id, vendor_name, country, tax_id, bank_account, created_by, created_date, category
- employees (300): employee_id, name, department, bank_account, home_address
- purchase_orders (8,000): po_id, vendor_id, requester_id, amount, po_date
- goods_receipts (7,500): receipt_id, po_id, received_value, receipt_date
- invoices (12,000): invoice_id, vendor_id, po_id (blank for about 5%), invoice_number, amount, invoice_date
- approvals (12,000): invoice_id, approver_id, approval_date
- payments (11,500): payment_id, invoice_id, amount, payment_date, bank_account_paid
- bank_changes (200): vendor_id, change_date, changed_by, old_account, new_account

Make the normal data realistic: invoice amounts roughly log-normal, most invoices paid in 30 to 45 days, most invoices with a matching purchase order and receipt. Make the table sizes exact, and count the planted rows as part of them.

Then plant these problems and write an answer key file, answer_key.csv, with the columns case_type, vendor_id, invoice_id and payment_id, listing each planted case:
1. 40 duplicate invoices (same vendor, amount and date, with a slightly changed invoice number)
2. 5 vendors with 20 to 30 invoices each between $9,500 and $9,990, all approved by one approver
3. 3 vendors whose bank_account matches an employee's bank_account
4. 15 payments made 1 to 7 days after a bank change, 3 of which exceed the purchase order value
5. 10 vendors paid in under 7 days, with at least 75% round-number invoices (a round number is a multiple of $1,000)
6. 30 invoices with no purchase order and amounts above $50,000
7. 6 vendor names that appear in 2 to 3 spelling variants with different bank accounts (variants have a name similarity of at least 0.85 after removing legal suffixes such as Ltd)

Make sure no normal row also matches any of these seven tests, except where unavoidable, and say where that happens. Do not mention the answer key in any column of the data tables themselves. At the end, print a self-check that confirms the table sizes and the number of planted cases of each type.
```

## Prompt 1: Explain the process to a new colleague

P2P steps, schemes and controls.

```text
Explain the procure-to-pay process to a new internal auditor in six steps. For each step, name one fraud scheme that can occur there and one control that should stop it. Use a table.
```

## Prompt 2: Stress-test your understanding

Quiz on rules, models, generative AI and agents.

```text
I work in compliance and know little about data science. Ask me five questions to test whether I understand the difference between a rule, a statistical test, a machine learning model, a generative AI tool and an agent. After each answer, correct me and explain in one sentence.
```

## Prompt 3: Find the gap between your two teams

What compliance and data teams each know, and a joint question.

```text
I will describe one problem from compliance and one from the data team. Say what each team knows that the other does not, and propose one question they should answer together. Compliance: "We found a vendor with no purchase orders." Data team: "Our dashboard shows 70% of one vendor's invoices have no PO."
```
