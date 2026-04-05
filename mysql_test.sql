CREATE DATABASE AuditLab;
USE AuditLab;

CREATE TABLE UserRecords (
    id INT PRIMARY KEY,
    username VARCHAR(50),
    balance DECIMAL(10,2)
);

INSERT INTO UserRecords VALUES (1, 'Alice', 1000.00);

SELECT * FROM UserRecords;

UPDATE UserRecords SET balance = 5000.00 WHERE id = 1;

SELECT * FROM UserRecords;
