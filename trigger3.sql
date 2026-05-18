USE company;
DELIMITER //
CREATE TRIGGER salaryupdate
BEFORE INSERT ON employees
FOR EACH ROW
BEGIN
    IF NEW.salary<0
    THEN
       SET new.salary=0;
	END IF;
END //
DELIMITER ;
SELECT * FROM employees;
INSERT INTO employees VALUES (116,'Soorya','Nandan','ssoorya@gmail.com','902.673.99','1997-09-30',6,-9000,108,3,NULL);