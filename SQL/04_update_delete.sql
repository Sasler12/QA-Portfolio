

-- Изменение цены книги

UPDATE books
SET price = 1000
WHERE title = 'Мастер и Маргарита';


-- Удаление заказа

DELETE FROM orders
WHERE id = 1;


-- Проверка результата

SELECT * FROM books;
SELECT * FROM orders;


-- Самая дорогая книга

SELECT *
FROM books
ORDER BY price DESC
LIMIT 1;


-- Книги дороже средней цены

SELECT *
FROM books
WHERE price > (
    SELECT AVG(price)
    FROM books
);