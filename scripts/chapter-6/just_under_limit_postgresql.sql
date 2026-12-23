-- Vendors whose invoices in the last 90 days are mostly just under $10,000 (Chapter 6, text-to-SQL example).
-- PostgreSQL, as printed in the book. For the practice dataset, use just_under_limit_sqlite.sql.

SELECT v.vendor_name, a.approver_id,
       COUNT(*) AS invoices,
       SUM(CASE WHEN i.amount BETWEEN 9000 AND 9999.99 THEN 1 ELSE 0 END) AS just_under_limit
FROM invoices i
JOIN vendors v ON v.vendor_id = i.vendor_id
JOIN approvals a ON a.invoice_id = i.invoice_id
WHERE i.invoice_date >= CURRENT_DATE - INTERVAL '90 days'
GROUP BY v.vendor_name, a.approver_id
HAVING SUM(CASE WHEN i.amount BETWEEN 9000 AND 9999.99 THEN 1 ELSE 0 END) * 1.0 / COUNT(*) > 0.5
ORDER BY just_under_limit DESC;
