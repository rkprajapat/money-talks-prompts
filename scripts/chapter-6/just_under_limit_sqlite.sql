-- Vendors whose invoices in a 90-day period are mostly just under $10,000 (Chapter 6, text-to-SQL example).
-- SQLite version. It counts back from the latest invoice in the data, because the practice data ends in the past.
-- Change '-90 days' to '-730 days' to cover both years and bring the five planted vendors to the top.

SELECT v.vendor_name, a.approver_id,
       COUNT(*) AS invoices,
       SUM(CASE WHEN i.amount BETWEEN 9000 AND 9999.99 THEN 1 ELSE 0 END) AS just_under_limit
FROM invoices i
JOIN vendors v ON v.vendor_id = i.vendor_id
JOIN approvals a ON a.invoice_id = i.invoice_id
WHERE i.invoice_date >= (SELECT DATE(MAX(invoice_date), '-90 days') FROM invoices)
GROUP BY v.vendor_name, a.approver_id
HAVING SUM(CASE WHEN i.amount BETWEEN 9000 AND 9999.99 THEN 1 ELSE 0 END) * 1.0 / COUNT(*) > 0.5
ORDER BY just_under_limit DESC;
