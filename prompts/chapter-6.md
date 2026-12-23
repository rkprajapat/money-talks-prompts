# Chapter 6: Generative AI: Words and Numbers Together

## Prompt 1: Compare an invoice with a contract

Line-by-line consistency check with quotes.

```text
You are reviewing an invoice against contract clauses. I will paste both. For each invoice line, say whether it is consistent, inconsistent, or cannot be determined. For every inconsistency, quote the exact contract text and the exact invoice text. If the contract does not address the line, say "cannot be determined" and do not guess.
```

## Prompt 2: Extract contract terms into fields

JSON of price caps, retention and exclusions.

```text
Read this subcontract. Return JSON with these fields: vendor_name, effective_date, price_escalation_cap_percent, retention_percent, payment_terms_days, exclusions (list). For each field include the quote it came from. If a field is not in the document, return null.
```

## Prompt 3: Write a text-to-SQL question set

Ten questions and queries with assumptions.

```text
Here is a description of my invoices, vendors and approvals tables. I use [PostgreSQL / SQL Server / SQLite / other]. Write ten plain-English questions a procure-to-pay investigator might ask, and for each, the SQL query that answers it. After each query, state any assumption you made about the columns.
```

## Prompt 4: Read an email for pressure tactics

Urgency, secrecy and bypass signals.

```text
Here is an email sent to Accounts Payable: "This is confidential and must be paid by end of day or we face legal action. Do not discuss with procurement." List signs of manufactured urgency, secrecy, or requests to bypass controls, quoting the words. Then rate the risk as low, medium or high.
```
