DROP TABLE IF EXISTS returns;
DROP TABLE IF EXISTS orders;
DROP TABLE IF EXISTS products;
DROP TABLE IF EXISTS customers;

CREATE TABLE customers (
    customer_id VARCHAR(10), customer_name VARCHAR(100), email VARCHAR(150)
);
CREATE TABLE products (
    product_id VARCHAR(10), product_name VARCHAR(150),
    category VARCHAR(50), price DECIMAL(10,2)
);
-- One row per product in an order
CREATE TABLE orders (
    order_id VARCHAR(20), customer_id VARCHAR(10), product_id VARCHAR(10),
    quantity INTEGER, order_date DATE, order_status VARCHAR(20), delivery_date DATE
);
CREATE TABLE returns (
    return_id VARCHAR(20), order_id VARCHAR(20), product_id VARCHAR(10),
    customer_id VARCHAR(10), quantity INTEGER, reason VARCHAR(500),
    return_status VARCHAR(20), created_at TIMESTAMP
);
-- Blocks a second return for the same item
CREATE UNIQUE INDEX one_return_per_item ON returns (order_id, product_id);

INSERT INTO customers VALUES
('C001','Aarav Sharma','aarav.sharma@example.com'),
('C002','Priya Nair','priya.nair@example.com'),
('C003','Rohan Mehta','rohan.mehta@example.com'),
('C004','Sneha Iyer','sneha.iyer@example.com'),
('C005','Vikram Singh','vikram.singh@example.com'),
('C006','Ananya Gupta','ananya.gupta@example.com'),
('C007','Karan Patel','karan.patel@example.com'),
('C008','Meera Reddy','meera.reddy@example.com');

INSERT INTO products VALUES
('P101','Nimbus X2 Pro Wireless Earbuds','Electronics',4999.00),
('P102','Volt 65W Fast Charger','Electronics',1499.00),
('P103','Aurora 14 Laptop','Electronics',62999.00),
('P201','Classic Cotton Crew T-Shirt','Clothing',799.00),
('P202','Slim Fit Denim Jeans','Clothing',1999.00),
('P203','Trailrunner Running Shoes','Footwear',3499.00),
('P301','Cotton Briefs (Pack of 3)','Innerwear',599.00),
('P401','The Quiet Algorithm (Paperback)','Books',499.00),
('P501','Nonstick Frying Pan 26cm','Home & Kitchen',1299.00),
('P502','Ceramic Dinner Set (12 Pieces)','Home & Kitchen',2899.00),
('P601','Vitamin C Face Serum 30ml','Beauty',699.00),
('P701','Organic Almonds 500g','Grocery',649.00),
('P801','Oakline Study Desk','Furniture',8999.00);

INSERT INTO orders VALUES
('ORD1001','C001','P101',1,'2026-10-22','DELIVERED','2026-10-24'),
('ORD1001','C001','P301',1,'2026-10-22','DELIVERED','2026-10-24'),
('ORD1002','C001','P202',1,'2026-08-10','DELIVERED','2026-08-14'),
('ORD1003','C002','P102',1,'2026-10-19','DELIVERED','2026-10-21'),
('ORD1004','C002','P103',1,'2026-10-18','DELIVERED','2026-10-20'),
('ORD1005','C003','P201',1,'2026-09-26','DELIVERED','2026-09-30'),
('ORD1005','C003','P203',1,'2026-09-26','DELIVERED','2026-09-30'),
('ORD1006','C003','P202',1,'2026-09-25','DELIVERED','2026-09-29'),
('ORD1007','C004','P501',1,'2026-10-24','SHIPPED',NULL),
('ORD1007','C004','P502',1,'2026-10-24','SHIPPED',NULL),
('ORD1008','C004','P401',1,'2026-10-25','PLACED',NULL),
('ORD1009','C005','P401',1,'2026-10-15','DELIVERED','2026-10-18'),
('ORD1009','C005','P601',1,'2026-10-15','DELIVERED','2026-10-18'),
('ORD1009','C005','P701',2,'2026-10-15','DELIVERED','2026-10-18'),
('ORD1010','C005','P801',1,'2026-10-05','CANCELLED',NULL),
('ORD1011','C006','P203',1,'2026-10-20','DELIVERED','2026-10-23'),
('ORD1012','C006','P801',1,'2026-10-12','DELIVERED','2026-10-16'),
('ORD1013','C007','P201',2,'2026-10-21','DELIVERED','2026-10-25'),
('ORD1013','C007','P202',1,'2026-10-21','DELIVERED','2026-10-25'),
('ORD1014','C008','P501',1,'2026-10-01','DELIVERED','2026-10-05'),
('ORD1014','C008','P101',1,'2026-10-01','DELIVERED','2026-10-05'),
('ORD1015','C008','P502',1,'2026-10-14','DELIVERED','2026-10-17');

INSERT INTO returns VALUES
('RET0001','ORD1011','P203','C006',1,'Size too small','REQUESTED','2026-10-25 14:30:00');