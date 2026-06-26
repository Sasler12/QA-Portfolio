

INSERT INTO customers (name, email)
VALUES
('Иван Петров', 'ivan@mail.ru'),
('Мария Сидорова', 'maria@mail.ru'),
('Алексей Иванов', 'alex@mail.ru');

INSERT INTO books (title, author, price)
VALUES
('Мастер и Маргарита', 'Булгаков', 800),
('Евгений Онегин', 'Пушкин', 1200),
('Преступление и наказание', 'Достоевский', 1500),
('Пикник на обочине', 'Стругацкие', 900);

INSERT INTO orders (customer_id, book_id)
VALUES
(1,1),
(1,2),
(2,3),
(3,4);