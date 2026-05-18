CREATE DATABASE university;
USE university;
CREATE TABLE student(name VARCHAR(10),
                     student_number INT PRIMARY KEY,
                     class INT,
                     major VARCHAR(10));
CREATE TABLE course(course_name VARCHAR(30),
                     course_number VARCHAR(20) PRIMARY KEY,
                     credit_hours INT,
                     department VARCHAR(15));
CREATE TABLE section(section_identifier INT PRIMARY KEY,
					 course_number VARCHAR(20),
                     semester VARCHAR(10),year INT,
                     instructor VARCHAR(15),
                     FOREIGN KEY(course_number) REFERENCES course(course_number));
CREATE TABLE gradereport( student_number INT,
                          section_identifier INT,
                          grade VARCHAR(2),
                          FOREIGN KEY(student_number) REFERENCES student(student_number),
                          FOREIGN KEY(section_identifier) REFERENCES section(section_identifier));
CREATE TABLE prerequisite(course_number VARCHAR(20),
                           prerequisite_number VARCHAR(20) PRIMARY KEY,
						   FOREIGN KEY(course_number) REFERENCES course(course_number));
INSERT INTO student VALUES('Smith',17,1,'CS');
INSERT INTO student VALUES('Brown',8,2,'CS');
INSERT INTO gradereport VALUES(17,112,'B');
INSERT INTO gradereport VALUES(17,119,'C');
INSERT INTO gradereport VALUES(8,85,'A');
INSERT INTO gradereport VALUES(8,92,'A');
INSERT INTO gradereport VALUES(8,102,'B');
INSERT INTO gradereport VALUES(8,135,'A');
INSERT INTO course VALUES('intro to computerscience','CS1310',4,'CS');
INSERT INTO course VALUES('data structures','CS3320',4,'CS');
INSERT INTO course VALUES('discrete mathematics','MATH2410',3,'MATH');
INSERT INTO course VALUES('database','CS3380',3,'CS');
INSERT INTO prerequisite VALUES('CS3380','CS3320');
INSERT INTO prerequisite VALUES('CS3380','MATH2410');
INSERT INTO prerequisite VALUES('CS3320','CS1310');
INSERT INTO section VALUES(85,'MATH2410','fall',07,'king');
INSERT INTO section VALUES(92,'CS1310','fall',07,'anderson');
INSERT INTO section VALUES(102,'CS3320','spring',08,'knuth');
INSERT INTO section VALUES(112,'MATH2410','fall',08,'chang');
INSERT INTO section VALUES(119,'CS1310','fall',08,'anderson');
INSERT INTO section VALUES(135,'CS3380','fall',08,'stone');
SELECT * FROM student;
SELECT * FROM course;
SELECT * FROM gradereport;
SELECT * FROM section;
SELECT * FROM prerequisite;
SELECT c.course_name,g.grade FROM gradereport g JOIN student s ON g.student_number=s.student_number
JOIN section se ON se.section_identifier=g.section_identifier
JOIN course c ON c.course_number=se.course_number WHERE s.name='smith'; 
SELECT s.name,g.grade FROM student s JOIN gradereport g ON s.student_number=g.student_number
JOIN section se ON se.section_identifier=g.section_identifier
JOIN  course c ON c.course_number=se.course_number WHERE c.course_name='database'AND se.semester='fall' AND se.year=08;
SELECT p.prerequisite_number,c.course_name FROM prerequisite p JOIN course c ON p.course_number=c.course_number
WHERE c.course_name='database';
INSERT INTO student VALUES('Jhonson',25,1,'MATH');
SELECT * FROM student WHERE student_number=25;
UPDATE  student 
SET class=2 WHERE student_number=17; #always use proimary key while updating;
INSERT INTO course VALUES('knowledge Engineering','CS4390',3,'CS');
DELETE FROM student WHERE student_number=17;
DELETE FROM gradereport WHERE student_number=17;





