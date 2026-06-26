

SELECT * FROM customers;

SELECT * FROM books;

SELECT * FROM orders;

SELECT *
FROM books
WHERE price > 1000;

SELECT AVG(price)
FROM books;

SELECT COUNT(*)
FROM books;

SELECT
    customers.name,
    books.title
FROM orders
JOIN customers
ON orders.customer_id = customers.id
JOIN books
ON orders.book_id = books.id;