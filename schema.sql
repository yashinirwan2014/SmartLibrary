CREATE DATABASE IF NOT EXISTS smart_library;
USE smart_library;

CREATE TABLE Books (
    BookID INT PRIMARY KEY,
    Title VARCHAR(100),
    Author VARCHAR(60),
    Copies INT
);

CREATE TABLE Members (
    MemberID INT PRIMARY KEY,
    MemberName VARCHAR(60)
);

CREATE TABLE IssueRecords (
    IssueID INT PRIMARY KEY,
    BookID INT,
    MemberID INT,
    IssueDate DATE,
    ReturnDate DATE
);

INSERT INTO Books VALUES
(1, 'Mathematics', 'R D Sharma', 4),
(2, 'Physics', 'H C Verma', 3),
(3, 'Chemistry', 'Modern ABC', 5);

INSERT INTO Members VALUES
(101, 'Aarav'),
(102, 'Diya');

SELECT * FROM Books;
SELECT Title, Author FROM Books;
SELECT * FROM Books WHERE Copies > 2;
SELECT * FROM Books ORDER BY Title;
