CREATE DATABASE library;
USE library;
CREATE TABLE book(book_id INT PRIMARY KEY,
                  book_name VARCHAR(30),
                  author VARCHAR(50),
                  price DECIMAL (10,2),
                  qty INT);
CALL InsertBook(1,'Grave of Fireflies','Oman Shane',890,2);
SELECT * FROM book;
CALL InsertBook(2,'Fireflies','Shane',90,2);
