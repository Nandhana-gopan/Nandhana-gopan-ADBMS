USE STORE;
DELIMITER //
CREATE TRIGGER updatequantity
AFTER INSERT ON saleitem
FOR EACH ROW 
BEGIN
     UPDATE product 
     SET qty_in_stock=qty_in_stk - NEW.qty 
     WHERE pdtid=NEW.pdtid;
END //
DELIMITER ;
