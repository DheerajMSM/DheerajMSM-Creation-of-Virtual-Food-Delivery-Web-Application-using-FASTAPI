-- Now create your table
-- 1. Create database (only once)
CREATE DATABASE IF NOT EXISTS projectapi;

-- 2. Select database (VERY IMPORTANT)
USE projectapi;

-- 3. Now create tables
CREATE TABLE IF NOT EXISTS orders (
   id CHAR(100) NOT NULL,
   created DATETIME DEFAULT NULL,
   status CHAR(50) DEFAULT NULL,
   UNIQUE KEY id (id)
);

CREATE TABLE IF NOT EXISTS order_items (
   orderitemsid INT NOT NULL AUTO_INCREMENT,
   product CHAR(100) DEFAULT NULL,
   orderid CHAR(40) DEFAULT NULL,
   size CHAR(40) DEFAULT NULL,
   quantity INT DEFAULT NULL,
   PRIMARY KEY (orderitemsid)
);


-- select * from orders;
-- select * from order_items;
-- Check if it worked
-- SHOW TABLES;
-- DESC orders;



INSERT INTO orders (id, created, status)
VALUES
('ORD001', NOW(), 'Pending'),
('ORD002', NOW(), 'Shipped'),
('ORD003', NOW(), 'Delivered'),
('ORD004', NOW(), 'Cancelled'),
('ORD005','2025-08-21','Created');

INSERT INTO order_items (product, orderid, size, quantity)
VALUES
('T-Shirt', 'ORD001', 'M', 2),
('Shoes', 'ORD002', '9', 1),
('Laptop', 'ORD003', '15-inch', 1),
('Headphones', 'ORD004', 'Standard', 2),
('Book', 'ORD005', 'N/A', 3),
('Idly',' ORD006', 'Small',2);

-- drop table orders,order_items;   
-- select * from orders, order_items;   -- CROSS JOIN       
                    
select * from order_items;
SELECT * FROM orders;
 

desc orders;
DESC order_items;


