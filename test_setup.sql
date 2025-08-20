CREATE DATABASE my_db;

USE my_db;

CREATE TABLE users (
    id INT PRIMARY KEY AUTO_INCREMENT,
    username VARCHAR(50) NOT NULL UNIQUE,
    email VARCHAR(100) NOT NULL UNIQUE,
    password_hash VARCHAR(255) NOT NULL,
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    last_login TIMESTAMP
);


INSERT INTO users (username, email, password_hash)
VALUES ("1234", "test@example.com", "yxb");


INSERT INTO users (username, email, password_hash)
VALUES ("1235", "test_a@example.com", "yxb");
