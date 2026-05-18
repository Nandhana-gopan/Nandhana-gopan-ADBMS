CREATE DATABASE college;
USE college;
CREATE TABLE stud(student_id INT PRIMARY KEY,
                  student_name VARCHAR(20),
                  mark INT,
                  attendance VARCHAR(10));
CALL InsertStudent(1,'Anu',89,'70%');
SELECT * FROM stud;