CREATE DATABASE IF NOT EXISTS smart_library;
USE smart_library;
CREATE TABLE IF NOT EXISTS books (
 book_id INT PRIMARY KEY, title VARCHAR(120) NOT NULL,
 author VARCHAR(100) NOT NULL, copies INT NOT NULL DEFAULT 0
);
CREATE TABLE IF NOT EXISTS members (
 member_id INT PRIMARY KEY, member_name VARCHAR(100) NOT NULL
);
CREATE TABLE IF NOT EXISTS issues (
 issue_id INT AUTO_INCREMENT PRIMARY KEY,
 book_id INT NOT NULL, member_id INT NOT NULL,
 issue_date DATE NOT NULL, return_date DATE DEFAULT NULL,
 FOREIGN KEY (book_id) REFERENCES books(book_id),
 FOREIGN KEY (member_id) REFERENCES members(member_id)
);