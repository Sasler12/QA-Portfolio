# SQL

Практический проект по работе с базами данных PostgreSQL.

## Используемые технологии

- PostgreSQL 18
- pgAdmin 4
- SQL

---

## Структура проекта

### 01_create_tables.sql

Создание структуры базы данных книжного магазина.

Таблицы:

- customers
- books
- orders

Использованы:

- CREATE TABLE
- PRIMARY KEY
- FOREIGN KEY
- SERIAL
- VARCHAR
- INTEGER

---

### 02_insert_data.sql

Заполнение таблиц тестовыми данными.

Использованы:

- INSERT INTO
- VALUES

Добавлены:

- клиенты
- книги
- заказы

---

### 03_select_queries.sql

Примеры запросов для получения данных.

Использованы:

- SELECT
- WHERE
- COUNT
- AVG
- JOIN

Примеры:

Получение списка клиентов:

```sql
SELECT * FROM customers;
```

Получение книг дороже заданной цены:

```sql
SELECT *
FROM books
WHERE price > 1000;
```

Получение средней стоимости книг:

```sql
SELECT AVG(price)
FROM books;
```

Получение информации о заказах с использованием JOIN:

```sql
SELECT
    customers.name,
    books.title
FROM orders
JOIN customers
ON orders.customer_id = customers.id
JOIN books
ON orders.book_id = books.id;
```

---

### 04_update_delete.sql

Изменение и удаление данных.

Использованы:

- UPDATE
- DELETE

Примеры:

Изменение цены книги:

```sql
UPDATE books
SET price = 1000
WHERE title = 'Мастер и Маргарита';
```

Удаление заказа:

```sql
DELETE FROM orders
WHERE id = 1;
```

---

### 05_advanced_queries.sql

Продвинутые SQL-запросы.

Использованы:

- ORDER BY
- LIMIT
- Подзапросы

Самая дорогая книга:

```sql
SELECT *
FROM books
ORDER BY price DESC
LIMIT 1;
```

Книги дороже средней цены:

```sql
SELECT *
FROM books
WHERE price > (
    SELECT AVG(price)
    FROM books
);
```

---

## Полученные навыки

- Создание структуры базы данных
- Работа со связями между таблицами
- Использование внешних ключей
- Добавление данных в таблицы
- Изменение и удаление данных
- Получение данных с помощью SQL-запросов
- Использование JOIN
- Агрегатные функции COUNT и AVG
- Сортировка результатов
- Работа с подзапросами

---

## Скриншоты

Скриншоты выполнения запросов находятся в папке `screenshots`.