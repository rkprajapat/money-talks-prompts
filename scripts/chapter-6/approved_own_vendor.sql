-- Did anyone approve an invoice from a vendor they created themselves? (Chapter 6, Prompt 3)
-- The practice dataset has no such case, so an empty result is correct there.

SELECT
    ap.approver_id,
    v.vendor_id,
    v.vendor_name,
    v.created_date,
    i.invoice_id,
    i.amount,
    ap.approval_date
FROM approvals ap
JOIN invoices i ON i.invoice_id = ap.invoice_id
JOIN vendors v  ON v.vendor_id = i.vendor_id
WHERE v.created_by = ap.approver_id
ORDER BY i.amount DESC;
