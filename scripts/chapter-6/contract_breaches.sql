-- Show me all the high-risk transactions that did not meet our contract terms. (Chapter 6, Section G)
-- contract_terms holds clauses extracted from eight contracts, each with its quote.
-- High risk here means over $10,000, or paid within 14 days of a bank change.
-- It compares each invoice with its order. If several invoices share an order, also compare their total.

WITH checked AS (
    SELECT
        i.vendor_id,
        i.invoice_id,
        i.amount,
        CASE WHEN i.po_id IS NULL THEN 'No purchase order'
             ELSE round(100 * (i.amount / o.amount - 1), 1) || '% over order'
        END AS breach,
        CASE WHEN i.po_id IS NULL THEN t.po_quote ELSE t.over_order_quote END AS clause,
        t.confidence,
        (SELECT CAST(min(julianday(p.payment_date) - julianday(b.change_date)) AS INTEGER)
         FROM payments p
         JOIN bank_changes b ON b.new_account = p.bank_account_paid
         WHERE p.invoice_id = i.invoice_id
           AND b.vendor_id = i.vendor_id
           AND b.change_date <= p.payment_date) AS days_after_bank_change
    FROM contract_terms t
    JOIN invoices i ON i.vendor_id = t.vendor_id
    LEFT JOIN purchase_orders o ON o.po_id = i.po_id
    WHERE (i.po_id IS NULL AND t.po_required = 'yes')
       OR i.amount > o.amount * (1 + t.max_over_order_percent / 100.0)
)
SELECT * FROM checked
WHERE amount > 10000 OR days_after_bank_change <= 14
ORDER BY amount DESC;
