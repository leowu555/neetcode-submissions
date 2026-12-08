-- Write your query below
SELECT C.name
FROM customers C
WHERE C.id not in (
    SELECT customer_id
    FROM orders
    );