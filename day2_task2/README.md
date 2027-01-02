# Day 2 - Relational Joins Queries

## Project Overview
This project demonstrates SQL INNER JOIN, LEFT JOIN, RIGHT JOIN and FULL OUTER JOIN queries using MySQL.

## Technologies Used
- MySQL 8.0
- Python
- Visual Studio Code

## SQL Queries Implemented
1. INNER JOIN
2. LEFT OUTER JOIN
3. RIGHT OUTER JOIN
4. FULL OUTER JOIN using UNION
5. WHERE clause
6. ORDER BY
7. GROUP BY
8. Aggregate functions: COUNT, AVG, MAX, MIN, SUM

## Input Validation
Created a Python program to validate Department ID input.

- Invalid text input displays a clear error message.
- Zero or negative values are rejected.
- Valid positive numeric input is accepted.

## Testing
- `abc` - Invalid input
- `0` - Invalid Department ID
- `101` - Valid Department ID
## Performance Testing

- Created a separate employees_test table.
- Inserted 10,000 sample employee records.
- Tested INNER JOIN, LEFT JOIN and RIGHT JOIN.
- Used EXPLAIN to analyze query execution plans.
- Created an index on department_id.
- Verified index usage in JOIN execution plans.

## Testing Result

Total test records: 10,000

All tested JOIN queries executed successfully.

## Conclusion
Successfully practiced relational joins, SQL filtering, sorting, grouping, aggregate functions and Python input validation using MySQL.