# SQL Basics

## 1. SELECT

Used to retrieve data from a database table.

```sql
SELECT column_name
FROM table_name;
```

To retrieve all columns:

```sql
SELECT *
FROM employees;
```

## 2. DISTINCT

Used to retrieve unique values and eliminate duplicates.

```sql
SELECT DISTINCT department
FROM employees;
```

## 3. WHERE

Used to filter records based on a condition.

```sql
SELECT *
FROM employees
WHERE salary > 50000;
```

Common operators:
- `=` Equal to
- `!=` Not equal to
- `>` Greater than
- `<` Less than
- `>=` Greater than or equal to
- `<=` Less than or equal to
- `AND`, `OR`, `NOT`

## 4. ORDER BY

Used to sort query results.

Ascending order:

```sql
SELECT *
FROM employees
ORDER BY salary ASC;
```

Descending order:

```sql
SELECT *
FROM employees
ORDER BY salary DESC;
```

## 5. LIMIT

Used to restrict the number of returned rows.

```sql
SELECT *
FROM employees
LIMIT 5;
```

## Key Takeaways

- SELECT retrieves data.
- DISTINCT removes duplicate results.
- WHERE filters records.
- ORDER BY sorts results.
- LIMIT restricts the number of rows.