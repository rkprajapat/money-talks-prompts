-- Data-quality checks for the vendor master (Chapter 3, Prompt 3).
-- Each query returns the rows that fail. The book prints checks 1 to 3.

-- 1. Missing bank account
SELECT * FROM vendors
WHERE bank_account IS NULL OR TRIM(bank_account) = '';

-- 2. Same tax ID used by more than one vendor
SELECT v.* FROM vendors v
WHERE v.tax_id IN (SELECT tax_id FROM vendors WHERE tax_id IS NOT NULL AND TRIM(tax_id) <> ''
                   GROUP BY tax_id HAVING COUNT(*) > 1)
ORDER BY v.tax_id;

-- 3. Same bank account used by more than one vendor
SELECT v.* FROM vendors v
WHERE v.bank_account IN (SELECT bank_account FROM vendors WHERE bank_account IS NOT NULL AND TRIM(bank_account) <> ''
                         GROUP BY bank_account HAVING COUNT(*) > 1)
ORDER BY v.bank_account;

-- 4. Missing or badly formed country code (two letters expected)
SELECT * FROM vendors
WHERE country IS NULL OR LENGTH(TRIM(country)) <> 2;

-- 5. Created by nobody, or by someone who is not in the employee table
SELECT v.* FROM vendors v
LEFT JOIN employees e ON e.employee_id = v.created_by
WHERE e.employee_id IS NULL;
