-- Q1. All invoices with seller and buyer names (JOIN the same table twice)
SELECT i.invoice_no, s.name AS seller, b.name AS buyer, i.issue_date, i.amount
FROM invoices i
JOIN companies s ON s.company_id = i.seller_id
JOIN companies b ON b.company_id = i.buyer_id
ORDER BY i.issue_date;

-- Q2. Total amount billed by each seller (GROUP BY + aggregate)
SELECT s.name AS seller, COUNT(*) AS invoices, SUM(i.amount) AS total_billed
FROM invoices i JOIN companies s ON s.company_id = i.seller_id
GROUP BY s.name
ORDER BY total_billed DESC;

-- Q3. Outstanding balance per invoice (LEFT JOIN keeps unpaid invoices)
SELECT i.invoice_no, i.amount,
       COALESCE(SUM(p.amount), 0)            AS paid,
       i.amount - COALESCE(SUM(p.amount), 0) AS balance
FROM invoices i LEFT JOIN payments p ON p.invoice_no = i.invoice_no
GROUP BY i.invoice_no, i.amount;

-- Q4. Invoices with no payment at all (subquery with NOT IN)
SELECT invoice_no, amount, due_date
FROM invoices
WHERE invoice_no NOT IN (SELECT invoice_no FROM payments);

-- Q5. Partly paid invoices (HAVING filters groups)
SELECT i.invoice_no, i.amount, SUM(p.amount) AS paid
FROM invoices i JOIN payments p ON p.invoice_no = i.invoice_no
GROUP BY i.invoice_no, i.amount
HAVING SUM(p.amount) < i.amount;

-- Q6. Payments made after the due date (comparing ISO dates)
SELECT p.receipt_no, p.invoice_no, i.due_date, p.paid_date
FROM payments p JOIN invoices i ON i.invoice_no = p.invoice_no
WHERE p.paid_date > i.due_date;

-- Q7. Buyers ranked by how much they owe (CTE + window function)
WITH owed AS (
    SELECT i.buyer_id,
           SUM(i.amount) - COALESCE((SELECT SUM(p.amount) FROM payments p
                                     JOIN invoices x ON x.invoice_no = p.invoice_no
                                     WHERE x.buyer_id = i.buyer_id), 0) AS balance
    FROM invoices i GROUP BY i.buyer_id
)
SELECT c.name AS buyer, o.balance,
       RANK() OVER (ORDER BY o.balance DESC) AS rank_by_balance
FROM owed o JOIN companies c ON c.company_id = o.buyer_id;

-- Q8. Monthly billing totals (string functions on dates)
SELECT substr(issue_date, 1, 7) AS month, SUM(amount) AS billed
FROM invoices
GROUP BY month
ORDER BY month;

-- Q9. GST collected by each seller and effective tax rate
SELECT s.name AS seller, SUM(i.gst) AS total_gst,
       ROUND(100.0 * SUM(i.gst) / SUM(i.amount), 2) AS gst_rate_pct
FROM invoices i JOIN companies s ON s.company_id = i.seller_id
GROUP BY s.name
ORDER BY total_gst DESC;
