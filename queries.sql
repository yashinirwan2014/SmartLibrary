USE smart_library;

-- Display all books.
SELECT * FROM Books;

-- Search for a book by title.
SELECT * FROM Books WHERE Title = 'Physics';

-- Display books in alphabetical order.
SELECT * FROM Books ORDER BY Title;

-- Count the number of books.
SELECT COUNT(*) FROM Books;

-- Find the highest number of copies.
SELECT MAX(Copies) FROM Books;

-- Add a new book.
INSERT INTO Books VALUES (4, 'Computer Science', 'Sumita Arora', 2);

-- Change the number of copies.
UPDATE Books SET Copies = 6 WHERE BookID = 1;

-- Delete a book record.
DELETE FROM Books WHERE BookID = 4;
