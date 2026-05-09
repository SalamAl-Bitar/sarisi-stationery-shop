CREATE DATABASE StationeryShop ;
USE StationeryShop;

CREATE TABLE Warehouse (
    WarehouseID INT PRIMARY KEY,
    Name VARCHAR(100) NOT NULL,
    Location VARCHAR(255),
    Capacity INT,
    ManagerID INT UNIQUE 
);

ALTER TABLE Warehouse DROP PRIMARY KEY;


SHOW KEYS FROM Warehouse WHERE Key_name = 'PRIMARY';

ALTER TABLE Warehouse 
DROP PRIMARY KEY,
MODIFY WarehouseID INT AUTO_INCREMENT,
ADD PRIMARY KEY (WarehouseID);


ALTER TABLE Warehouse
ADD CONSTRAINT fk_warehouse_manager
FOREIGN KEY (ManagerID) REFERENCES Staff(StaffID)
ON DELETE RESTRICT;

CREATE TABLE Branch (
    BranchID INT PRIMARY KEY,
    BranchName VARCHAR(100) NOT NULL,
    City VARCHAR(100) NOT NULL,
    Address VARCHAR(255),
    PhoneNumber VARCHAR(20),
    OperatingHours VARCHAR(50),
    WarehouseID INT,
    ManagerID INT UNIQUE ,
    FOREIGN KEY (WarehouseID) REFERENCES Warehouse(WarehouseID)
);

ALTER TABLE Branch
MODIFY COLUMN ManagerID INT NOT NULL;

ALTER TABLE Branch
ADD CONSTRAINT fk_branch_manager
FOREIGN KEY (ManagerID) REFERENCES Staff(StaffID)
ON DELETE RESTRICT;


CREATE TABLE Staff (
    StaffID INT PRIMARY KEY,
    Name VARCHAR(100) NOT NULL,
    Position VARCHAR(50),
    Salary DECIMAL(10, 2),
    BranchID INT,
    Email VARCHAR(100),
    HireDate DATE,
    FOREIGN KEY (BranchID) REFERENCES Branch(BranchID)
);

CREATE TABLE Manager (
    ManagerID INT PRIMARY KEY,
    StartDate DATE,
    EndDate DATE,
    FOREIGN KEY (ManagerID) REFERENCES Staff(StaffID) 
);

ALTER TABLE Manager
MODIFY COLUMN ManagerID INT NOT NULL;

CREATE TABLE Supplier (
    SupplierID INT PRIMARY KEY,
    Name VARCHAR(100) NOT NULL,
    Country VARCHAR(50),
    Email VARCHAR(100),
    Phone VARCHAR(20),
    PaymentTerms VARCHAR(50)
);

CREATE TABLE Category (
    CategoryID INT PRIMARY KEY,
    CategoryName VARCHAR(100) NOT NULL,
    Description TEXT
);

CREATE TABLE Product (
    ProductID INT PRIMARY KEY,
    Name VARCHAR(100) NOT NULL,
    Description TEXT,
    UnitPrice DECIMAL(10, 2),
    CategoryID INT,
    Type VARCHAR(50),
    FOREIGN KEY (CategoryID) REFERENCES Category(CategoryID)
);
select * from product;
select * from purchase;
CREATE TABLE Customer (
    CustomerID INT PRIMARY KEY,
    Name VARCHAR(100) NOT NULL,
    Email VARCHAR(100),
    Phone VARCHAR(20),
    CustomerType VARCHAR(50)
);

CREATE TABLE `order` (
    OrderID INT PRIMARY KEY,
    CustomerID INT,
    BranchID INT,
    OrderDate DATE,
    PaymentMethod ENUM('Credit Card', 'Cash', 'Bank Transfer'),
    FOREIGN KEY (CustomerID) REFERENCES Customer(CustomerID),
    FOREIGN KEY (BranchID) REFERENCES Branch(BranchID)
);

select * from sales;
select* from `order`;
select* from OrderDetails;

CREATE TABLE OrderDetails (
    OrderID INT,
    ProductID INT,
    Quantity INT,
    UnitPrice DECIMAL(10, 2),
    PRIMARY KEY (OrderID, ProductID),
    FOREIGN KEY (OrderID) REFERENCES `order`(OrderID),
    FOREIGN KEY (ProductID) REFERENCES Product(ProductID)
);

CREATE TABLE Purchase (
    PurchaseID INT PRIMARY KEY,
    SupplierID INT,
    WarehouseID INT,
    PurchaseDate DATE,
    FOREIGN KEY (SupplierID) REFERENCES Supplier(SupplierID),
    FOREIGN KEY (WarehouseID) REFERENCES Warehouse(WarehouseID)
);

CREATE TABLE PurchaseDetails (
    PurchaseID INT,
    ProductID INT,
    Quantity INT,
    UnitCost DECIMAL(10, 2),
    PRIMARY KEY (PurchaseID, ProductID),
    FOREIGN KEY (PurchaseID) REFERENCES Purchase(PurchaseID),
    FOREIGN KEY (ProductID) REFERENCES Product(ProductID)
);

CREATE TABLE Inventory (
    ProductID INT,
    WarehouseID INT,
    Quantity INT,
    EntryDate DATE,
    PRIMARY KEY (ProductID, WarehouseID),
    FOREIGN KEY (ProductID) REFERENCES Product(ProductID),
    FOREIGN KEY (WarehouseID) REFERENCES Warehouse(WarehouseID)
);

CREATE TABLE Sales (
    SaleID INT PRIMARY KEY,
    OrderID INT,
    ProductID INT,
    Quantity INT,
    SalePrice DECIMAL(10, 2),
    FOREIGN KEY (OrderID) REFERENCES `order`(OrderID),
    FOREIGN KEY (ProductID) REFERENCES Product(ProductID)
);

CREATE TABLE Refund (
    RefundID INT PRIMARY KEY,
    SaleID INT,
    RefundDate DATE,
    FOREIGN KEY (SaleID) REFERENCES Sales(SaleID)
);

CREATE TABLE RefundDetails (
    RefundID INT,
    ProductID INT,
    Quantity INT,
    PRIMARY KEY (RefundID, ProductID),
    FOREIGN KEY (RefundID) REFERENCES Refund(RefundID),
    FOREIGN KEY (ProductID) REFERENCES Product(ProductID)
);


ALTER TABLE RefundDetails ADD COLUMN Reason VARCHAR(255);
ALTER TABLE RefundDetails DROP COLUMN Reason;
ALTER TABLE RefundDetails ADD COLUMN Reason VARCHAR(255);

SELECT CONSTRAINT_NAME 
FROM information_schema.KEY_COLUMN_USAGE
WHERE TABLE_NAME = 'Inventory'
  AND REFERENCED_TABLE_NAME = 'Warehouse'
  AND REFERENCED_COLUMN_NAME = 'WarehouseID';
  
  ALTER TABLE Inventory DROP FOREIGN KEY Inventory_ibfk_2;
SELECT CONSTRAINT_NAME
FROM information_schema.KEY_COLUMN_USAGE
WHERE TABLE_NAME = 'Branch'
  AND REFERENCED_TABLE_NAME = 'Warehouse'
  AND REFERENCED_COLUMN_NAME = 'WarehouseID';
ALTER TABLE Branch DROP FOREIGN KEY branch_ibfk_1;
SELECT CONSTRAINT_NAME
FROM information_schema.KEY_COLUMN_USAGE
WHERE TABLE_NAME = 'Purchase'
  AND REFERENCED_TABLE_NAME = 'Warehouse'
  AND REFERENCED_COLUMN_NAME = 'WarehouseID';
ALTER TABLE Purchase DROP FOREIGN KEY purchase_ibfk_2;

SELECT TABLE_NAME, CONSTRAINT_NAME
FROM information_schema.KEY_COLUMN_USAGE
WHERE REFERENCED_TABLE_NAME = 'Warehouse' 
  AND REFERENCED_COLUMN_NAME = 'WarehouseID';

ALTER TABLE Inventory 
ADD CONSTRAINT fk_inventory_warehouse
FOREIGN KEY (WarehouseID) 
REFERENCES Warehouse(WarehouseID)
ON DELETE CASCADE
ON UPDATE CASCADE;
ALTER TABLE Purchase 
ADD CONSTRAINT fk_purchase_warehouse
FOREIGN KEY (WarehouseID) 
REFERENCES Warehouse(WarehouseID)
ON DELETE CASCADE
ON UPDATE CASCADE;

ALTER TABLE Branch 
ADD CONSTRAINT fk_branch_warehouse
FOREIGN KEY (WarehouseID) 
REFERENCES Warehouse(WarehouseID)
ON DELETE SET NULL
ON UPDATE CASCADE;

SELECT TABLE_NAME, CONSTRAINT_NAME
FROM information_schema.KEY_COLUMN_USAGE
WHERE REFERENCED_TABLE_NAME = 'Staff' 
  AND REFERENCED_COLUMN_NAME = 'Staff';

SELECT 
    TABLE_NAME, 
    CONSTRAINT_NAME 
FROM 
    information_schema.KEY_COLUMN_USAGE 
WHERE 
    REFERENCED_TABLE_NAME = 'Staff' 
    AND REFERENCED_COLUMN_NAME = 'StaffID';
ALTER TABLE manager DROP FOREIGN KEY manager_ibfk_1;

ALTER TABLE Staff DROP PRIMARY KEY;
ALTER TABLE Staff MODIFY COLUMN StaffID INT NOT NULL AUTO_INCREMENT;

ALTER TABLE manager 
ADD CONSTRAINT fk_manager_staff
FOREIGN KEY (StaffID) 
REFERENCES Warehouse(StaffID)
ON DELETE CASCADE
ON UPDATE CASCADE;

ALTER TABLE manager ADD COLUMN StaffID INT;

ALTER TABLE manager
ADD CONSTRAINT fk_manager_staff
FOREIGN KEY (StaffID)
REFERENCES Staff(StaffID)
ON DELETE CASCADE
ON UPDATE CASCADE;

SELECT 
    TABLE_NAME, 
    CONSTRAINT_NAME 
FROM 
    information_schema.KEY_COLUMN_USAGE 
WHERE 
    REFERENCED_TABLE_NAME = 'Supplier' 
    AND REFERENCED_COLUMN_NAME = 'SupplierID';
    
    ALTER TABLE purchase DROP FOREIGN KEY purchase_ibfk_1;

ALTER TABLE Supplier DROP PRIMARY KEY;

ALTER TABLE Supplier 
MODIFY COLUMN SupplierID INT NOT NULL AUTO_INCREMENT,
ADD PRIMARY KEY (SupplierID);

ALTER TABLE purchase
ADD CONSTRAINT fk_purchase_Supplier
FOREIGN KEY (SupplierID) REFERENCES Supplier(SupplierID);

SELECT 
    TABLE_NAME, 
    CONSTRAINT_NAME 
FROM 
    information_schema.KEY_COLUMN_USAGE 
WHERE 
    REFERENCED_TABLE_NAME = 'Product' 
    AND REFERENCED_COLUMN_NAME = 'ProductID';

ALTER TABLE order_details DROP FOREIGN KEY order_details_ibfk_2;
ALTER TABLE purchase_details DROP FOREIGN KEY purchase_details_ibfk_2;
ALTER TABLE refunddetails DROP FOREIGN KEY refund_details_ibfk_2;
ALTER TABLE sales DROP FOREIGN KEY sales_ibfk_2;

ALTER TABLE Product DROP PRIMARY KEY;

SELECT 
    TABLE_NAME, 
    CONSTRAINT_NAME 
FROM 
    information_schema.KEY_COLUMN_USAGE 
WHERE 
    REFERENCED_TABLE_NAME = 'Product' 
    AND REFERENCED_COLUMN_NAME = 'ProductID';

ALTER TABLE orderdetails DROP FOREIGN KEY orderdetails_ibfk_2;
ALTER TABLE purchasedetails DROP FOREIGN KEY purchasedetails_ibfk_2;
ALTER TABLE refunddetails DROP FOREIGN KEY refunddetails_ibfk_2;
ALTER TABLE Product DROP PRIMARY KEY;
SELECT 
    TABLE_NAME, 
    CONSTRAINT_NAME 
FROM 
    information_schema.KEY_COLUMN_USAGE 
WHERE 
    REFERENCED_TABLE_NAME = 'Product' 
    AND REFERENCED_COLUMN_NAME = 'ProductID';
ALTER TABLE Product
MODIFY COLUMN ProductID INT NOT NULL AUTO_INCREMENT,
ADD PRIMARY KEY (ProductID);

ALTER TABLE orderdetails 
ADD CONSTRAINT fk_Product_orderdetails 
FOREIGN KEY (ProductID) REFERENCES Product(ProductID);

ALTER TABLE purchasedetails 
ADD CONSTRAINT fk_Product_purchasedetails 
FOREIGN KEY (ProductID) REFERENCES Product(ProductID);

ALTER TABLE refunddetails 
ADD CONSTRAINT fk_Product_refunddetails
FOREIGN KEY (ProductID) REFERENCES Product(ProductID);


ALTER TABLE order_details 
ADD CONSTRAINT fk_Product_order_details
FOREIGN KEY (ProductID) REFERENCES Product(ProductID);

ALTER TABLE purchase_details 
ADD CONSTRAINT fk_Product_purchase_details
FOREIGN KEY (ProductID) REFERENCES Product(ProductID);

ALTER TABLE sales 
ADD CONSTRAINT fk_Product_sales
FOREIGN KEY (ProductID) REFERENCES Product(ProductID);

SELECT 
    TABLE_NAME, 
    CONSTRAINT_NAME 
FROM 
    information_schema.KEY_COLUMN_USAGE 
WHERE 
    REFERENCED_TABLE_NAME = 'Category' 
    AND REFERENCED_COLUMN_NAME = 'CategoryID';


ALTER TABLE product DROP FOREIGN KEY product_ibfk_1;

ALTER TABLE Category DROP PRIMARY KEY;

ALTER TABLE Category 
MODIFY COLUMN CategoryID INT NOT NULL AUTO_INCREMENT,
ADD PRIMARY KEY (CategoryID);

ALTER TABLE product 
ADD CONSTRAINT fk_product_Category 
FOREIGN KEY (CategoryID) REFERENCES Category(CategoryID);

SELECT 
    TABLE_NAME, 
    CONSTRAINT_NAME 
FROM 
    information_schema.KEY_COLUMN_USAGE 
WHERE 
    REFERENCED_TABLE_NAME = 'purchase' 
    AND REFERENCED_COLUMN_NAME = 'purchaseID';

ALTER TABLE purchasedetails DROP FOREIGN KEY purchasedetails_ibfk_1;
   
ALTER TABLE purchase_details DROP FOREIGN KEY purchase_details_ibfk_1;
   
ALTER TABLE purchase DROP PRIMARY KEY;

ALTER TABLE purchase 
MODIFY COLUMN purchaseID INT NOT NULL AUTO_INCREMENT,
ADD PRIMARY KEY (purchaseID);

ALTER TABLE purchase_details 
ADD CONSTRAINT fk_purchase_purchase_details
FOREIGN KEY (purchaseID) REFERENCES purchase(purchaseID);






-- 1-Retrieve a certain category supplied by a specific supplier, sorted by warehouse entry date.
SELECT p.ProductID, p.Name, w.WarehouseID, i.EntryDate
FROM Product p
JOIN Category c ON p.CategoryID = c.CategoryID
JOIN Inventory i ON p.ProductID = i.ProductID
JOIN Warehouse w ON i.WarehouseID = w.WarehouseID
JOIN PurchaseDetails pd ON p.ProductID = pd.ProductID
JOIN Purchase pur ON pd.PurchaseID = pur.PurchaseID
WHERE c.CategoryName = 'Books' AND pur.SupplierID = 1  
ORDER BY i.EntryDate;

-- 2-Retrieve the total number of of products in a given catogery at a given branch, sorted by supplier.
SELECT s.SupplierID, o.BranchID, SUM(od.Quantity) AS TotalBooks
FROM OrderDetails od
JOIN `order` o ON od.OrderID = o.OrderID
JOIN Product p ON od.ProductID = p.ProductID
JOIN Category c ON p.CategoryID = c.CategoryID
JOIN PurchaseDetails pd ON p.ProductID = pd.ProductID
JOIN Purchase pur ON pd.PurchaseID = pur.PurchaseID
JOIN Supplier s ON pur.SupplierID = s.SupplierID
WHERE o.BranchID = 1 AND c.CategoryName = 'Books'
GROUP BY s.SupplierID, c.CategoryName
ORDER BY s.SupplierID;

-- 3- Retrieve all customer orders within the last month.
SELECT * 
FROM `order`
WHERE OrderDate >= CURDATE() - INTERVAL 1 MONTH;

--  4-Retrieve total sales for each branch in the last quarter.
SELECT b.BranchID, SUM(s.SalePrice * s.Quantity) AS TotalSales
FROM Sales s
JOIN `order` o ON s.OrderID = o.OrderID
JOIN Branch b ON o.BranchID = b.BranchID
WHERE o.OrderDate >= CURDATE() - INTERVAL 3 MONTH
GROUP BY b.BranchID, b.BranchName
ORDER BY TotalSales DESC;

-- 5-Retrieve all stationery items currently out of stock in a certain warehouse.
SELECT p.ProductID, p.Name
FROM Product p
JOIN Category c ON p.CategoryID = c.CategoryID
JOIN Inventory i ON p.ProductID = i.ProductID
WHERE c.CategoryName = 'School Supplies' AND i.Quantity = 0 AND i.WarehouseID = 1; 

-- 6-Retrieve the last 10 stationery sales in a certain branch.
SELECT s.SaleID, o.OrderDate, p.Name AS ProductName, s.Quantity, s.SalePrice, o.BranchID
FROM Sales s
JOIN `order` o ON s.OrderID = o.OrderID
JOIN Product p ON s.ProductID = p.ProductID
JOIN Category c ON p.CategoryID = c.CategoryID
WHERE c.CategoryName = 'School Supplies' AND o.BranchID = 1  
ORDER BY o.OrderDate DESC
LIMIT 10;

--  7-Retrieve stationery items with low selling rate (less than 10).
SELECT p.ProductID, p.Name, SUM(s.Quantity) AS TotalSold
FROM Sales s
JOIN Product p ON s.ProductID = p.ProductID
JOIN Category c ON p.CategoryID = c.CategoryID
WHERE c.CategoryName = 'Books'
GROUP BY p.ProductID
HAVING SUM(s.Quantity) < 10;

--  8-Retrieve the average order value for each branch in the last 3 months.
SELECT o.BranchID, AVG(od.Quantity * od.UnitPrice) AS AvgOrderValue
FROM `order` o
JOIN OrderDetails od ON o.OrderID = od.OrderID
WHERE o.OrderDate >= CURDATE() - INTERVAL 3 MONTH
GROUP BY o.BranchID;

select * from branch;
select* from `order`;
-- 9-Retrieve the total number of refunds in the last 6 months, sorted by branch.
SELECT o.BranchID, COUNT(DISTINCT r.RefundID) AS TotalRefunds
FROM Refund r
JOIN Sales s ON r.SaleID = s.SaleID
JOIN `order` o ON s.OrderID = o.OrderID
WHERE r.RefundDate >= CURDATE() - INTERVAL 6 MONTH
GROUP BY o.BranchID
ORDER BY o.BranchID;

SELECT * FROM Customer;

-- 10-Retrieve details of all branches in a specific city
select *
From Branch 
WHERE City ='Nablus';

-- 20-Retrieve staff information at a specific branch
select *
From staff
WHERE BranchID =1;

-- 11-Retrieve all managers at each branch, sorted by branch number
SELECT BranchID, Name AS ManagerName
FROM Staff
WHERE Position = 'Branch Manager'
ORDER BY BranchID;

-- 12-Retrieve all products available at a specific branch, sorted by category
SELECT Product.Name, Category.CategoryName
FROM Product
JOIN Category ON Product.CategoryID = Category.CategoryID
WHERE Category.CategoryName = 'School Supplies'
ORDER BY Category.CategoryName;

-- 13-Retrieve all suppliers and their total delivered products
SELECT s.Name AS SupplierName, SUM(pd.Quantity) AS TotalDelivered
FROM Supplier s
JOIN Purchase p ON s.SupplierID = p.SupplierID
JOIN PurchaseDetails pd ON p.PurchaseID = pd.PurchaseID
GROUP BY s.SupplierID, s.Name;

-- 14-Retrieve the top 5 bestselling products in the last month
SELECT ProductID, SUM(Quantity) AS TotalSold
FROM Sales
GROUP BY ProductID
ORDER BY TotalSold DESC
LIMIT 5;

-- 15-Retrieve all stationery items in a warehouse with low stock
SELECT ProductID, Quantity
FROM Inventory
WHERE Quantity < 10;

-- 16-Retrieve total stock for each category in a specific warehouse
SELECT CategoryID, SUM(Quantity) AS TotalStock
FROM Product
JOIN Inventory ON Product.ProductID = Inventory.ProductID
WHERE WarehouseID = 1
GROUP BY CategoryID;

-- 17-Retrieve monthly sales revenue for the past 6 months
SELECT MONTH(OrderDate) AS SaleMonth, SUM(Quantity * SalePrice) AS Revenue
FROM Sales
JOIN `Order` ON Sales.OrderID = `Order`.OrderID
WHERE OrderDate >= CURDATE() - INTERVAL 6 MONTH
GROUP BY MONTH(OrderDate);

-- 18-Retrieve stationery category with the highest total sales in the last year
SELECT CategoryID, SUM(Quantity * SalePrice) AS TotalSales
FROM Sales
JOIN Product ON Sales.ProductID = Product.ProductID
WHERE Product.CategoryID = 3 
AND Sales.SaleID IN (
    SELECT SaleID FROM `Order` WHERE OrderDate >= CURDATE() - INTERVAL 1 YEAR
)
GROUP BY CategoryID
ORDER BY TotalSales DESC
LIMIT 1;

-- 19-Find products nearing out-of-stock 
SELECT P.ProductID, P.Name AS ProductName, SUM(I.Quantity) AS TotalQuantity
FROM Product P 
JOIN Inventory I ON P.ProductID = I.ProductID 
GROUP BY P.ProductID
HAVING TotalQuantity < 15
ORDER BY TotalQuantity ASC;

INSERT INTO Branch (BranchID, BranchName, City, Address, PhoneNumber, OperatingHours, ManagerID) VALUES
(1, 'Ramallah Main Branch', 'Ramallah', 'Al-Irsal Street, Building 12', '0599000011', '9AM - 6PM', 101),
(2, 'Nablus Branch', 'Nablus', 'Rafidia Street, Near An-Najah', '0599000022', '10AM - 5PM', 102),
(3, 'Hebron Branch', 'Hebron', 'Al-Khalil Road, Building 4', '0599000033', '8AM - 4PM', 103);
select * from branch;

INSERT INTO Staff (StaffID, Name, Position, Salary, BranchID, Email, HireDate) VALUES
(101, 'Ahmad Barakat', 'Manager', 3500.00, 1, 'ahmad@alsarisi.ps', '2021-03-01'),
(102, 'Maha Khoury', 'Manager', 3400.00, 2, 'maha@alsarisi.ps', '2022-01-10'),
(103, 'Yousef Abu Salem', 'Manager', 3200.00, 3, 'yousef@alsarisi.ps', '2020-11-15'),
(201, 'Rami Khalil', 'Warehouse Manager', 2800.00, 1, 'rami@alsarisi.ps', '2021-04-20'),
(202, 'Dina Hammad', 'Warehouse Manager', 2700.00, 2, 'dina@alsarisi.ps', '2022-06-11'),
(301, 'Sara Odeh', 'Cashier', 1600.00, 1, 'sara@alsarisi.ps', '2023-07-01'),
(302, 'Tariq Sbeih', 'Sales Assistant', 1500.00, 2, 'tariq@alsarisi.ps', '2022-08-20');
select * from Staff;

INSERT INTO Manager (ManagerID, StartDate, EndDate) VALUES
(101, '2021-03-01', NULL),
(102, '2022-01-10', NULL),
(103, '2020-11-15', NULL);

INSERT INTO Warehouse (WarehouseID, Name, Location, Capacity, ManagerID) VALUES
(1, 'Central Warehouse', 'Industrial Zone, Ramallah', 10000, 201),
(2, 'North Warehouse', 'Beit Iba, Nablus', 5000, 202);

INSERT INTO Supplier (SupplierID, Name, Country, Email, Phone, PaymentTerms) VALUES
(1, 'Al-Quds Publishing', 'Palestine', 'sales@alquds.ps', '0599234567', 'Net 30'),
(2, 'Cedar Books', 'Lebanon', 'info@cedarbooks.com', '9617654321', 'Advance Payment'),
(3, 'Nashra Distributors', 'Jordan', 'orders@nashra.jo', '9627998877', 'Net 15');

INSERT INTO Category (CategoryID, CategoryName, Description) VALUES
(1, 'Books', 'Novels, textbooks, and educational books'),
(2, 'School Supplies', 'Notebooks, backpacks, and stationery for students'),
(3, 'Office Supplies', 'Folders, staplers, pens, and paper'),
(4, 'Art & Craft', 'Coloring tools, sketchbooks, and creative materials'),
(5, 'Technology Accessories', 'USBs, mouse pads, cables, and basic electronics');

INSERT INTO Product (ProductID, Name, Description, UnitPrice, CategoryID, Type) VALUES
(1, 'The Olive Tree', 'A novel set in Palestine', 35.00, 1, 'Book'),
(2, 'Physics Grade 12', 'High school physics textbook', 22.50, 1, 'Book'),
(3, 'Arabic Coloring Book', 'For kids aged 3-6 to learn Arabic letters', 12.00, 1, 'Book'),
(4, 'Math Workbook 6', 'Practice exercises for 6th grade', 18.00, 1, 'Book'),
(5, 'A4 Spiral Notebook', '100 pages, lined', 5.00, 2, 'Notebook'),
(6, 'Student Backpack - Blue', 'Durable school bag with compartments', 45.00, 2, 'Bag'),
(7, 'HB Pencils (Pack of 12)', 'Classic pencils for school use', 6.50, 2, 'Writing Tool'),
(8, 'Ballpoint Pens (Pack of 10)', 'Black ink pens', 8.00, 3, 'Pen'),
(9, 'Stapler Medium', 'Office stapler with 100 staples', 15.00, 3, 'Stapler'),
(10, 'A4 Copy Paper (500 sheets)', '80gsm white printing paper', 20.00, 3, 'Paper'),
(11, 'Color Pencils (24 pcs)', 'For kids and artists', 14.00, 4, 'Art Tool'),
(12, 'Watercolors Set', '12-color paint set for kids', 18.00, 4, 'Art Tool'),
(13, 'Sketchbook A4', 'Blank pages for drawing', 12.00, 4, 'Sketchbook'),
(14, 'USB Flash Drive 32GB', 'Sandisk USB 3.0', 28.00, 5, 'Electronics'),
(15, 'Mouse Pad - Black', 'Soft surface, anti-slip', 10.00, 5, 'Accessory');

select * from product;

INSERT INTO Customer (CustomerID, Name, Email, Phone, CustomerType) VALUES
(4, 'Mariam Awad', 'mariam.awad@gmail.com', '0599111122', 'Individual'),
(5, 'Ahmad Al-Masri', 'ahmad.masri@gmail.com', '0599222233', 'Individual'),
(6, 'Al-Quds Open University', 'procurement@qou.edu.ps', '022451100', 'Institution'),
(7, 'Nada Khalifeh', 'nada.khalifeh@gmail.com', '0599333344', 'Individual'),
(8, 'Rawan Zahran', 'rawan.zahran@gmail.com', '0599444455', 'Individual'),
(9, 'Ramallah Girls School', 'admin@ramgirls.edu.ps', '022854321', 'Institution'),
(10, 'Mohammad Dweik', 'm.dweik@gmail.com', '0599555566', 'Individual'),
(11, 'Sama Technology Academy', 'contact@samatech.ps', '022441200', 'Institution'),
(12, 'Fadi Sbeih', 'fadi.sbeih@gmail.com', '0599666677', 'Individual');

INSERT INTO Customer (CustomerID, Name, Email, Phone, CustomerType) VALUES
(1, 'Layla Arafat', 'layla@gmail.com', '0599988776', 'Individual'),
(2, 'Birzeit University', 'procurement@birzeit.edu', '022982651', 'Institution'),
(3, 'Hani Odeh', 'hani.odeh@gmail.com', '0599123456', 'Individual');

INSERT INTO `Order` (OrderID, CustomerID, BranchID, OrderDate, PaymentMethod) VALUES
(1, 1, 1, '2024-02-15', 'Credit Card'),
(2, 2, 2, '2024-04-10', 'Bank Transfer'),
(3, 3, 1, '2024-08-22', 'Cash'),
(4, 4, 3, '2024-09-05', 'Credit Card'),
(5, 5, 1, '2024-11-10', 'Credit Card'),
(6, 6, 2, '2024-12-01', 'Bank Transfer'),
(7, 7, 3, '2024-12-20', 'Cash'),
(8, 8, 1, '2025-01-12', 'Cash'),
(9, 9, 2, '2025-03-05', 'Credit Card'),
(10, 10, 3, '2025-04-22', 'Bank Transfer');

INSERT INTO OrderDetails (OrderID, ProductID, Quantity, UnitPrice) VALUES
(1, 1, 3, 15.00),
(1, 2, 2, 25.00),
(2, 3, 1, 12.50),
(2, 4, 5, 30.00),
(3, 5, 4, 8.00),
(4, 6, 2, 45.00),
(5, 7, 10, 3.00),
(5, 1, 1, 15.00),
(6, 8, 6, 20.00),
(7, 9, 2, 18.00),
(7, 10, 1, 22.00),
(8, 3, 3, 12.50),
(9, 4, 2, 30.00),
(9, 5, 5, 8.00),
(10, 2, 1, 25.00),
(10, 7, 6, 3.00);


INSERT INTO Purchase (PurchaseID, SupplierID, WarehouseID, PurchaseDate) VALUES
(1, 1, 1, '2024-03-15'), 
(2, 2, 2, '2025-01-10');  


INSERT INTO PurchaseDetails (PurchaseID, ProductID, Quantity, UnitCost) VALUES
(1, 1,  30, 28.00),  
(1, 3,  50,  4.00),  
(2, 6,  10, 40.00),  
(2, 8,  15, 12.00);  


INSERT INTO Inventory (ProductID, WarehouseID, Quantity, EntryDate) VALUES
(6, 2,  18, '2024-01-10'),
(7, 2,  40, '2024-01-10'),
(8, 2,  22, '2024-01-10'),
(9, 2,   8, '2024-01-10'), 
(10,2,  14, '2024-01-10'),  
(1, 1,  10, '2024-02-01'),
(3, 1,   5, '2024-02-01'), 
(5, 1,  18, '2024-02-01'),
(8, 1,  11, '2024-02-01'),
(10,1,  20, '2024-02-01');


INSERT INTO Sales (SaleID, OrderID, ProductID, Quantity, SalePrice) VALUES
(1,  1, 1,  3,  15.00),
(2,  1, 2,  2,  25.00),
(3,  2, 3,  1,  12.50),
(4,  2, 4,  5,  30.00),
(5,  3, 5,  4,   8.00),
(6,  4, 6,  2,  45.00),
(7,  5, 7, 10,   3.00),
(8,  5, 1,  1,  15.00),
(9,  6, 8,  6,  20.00),
(10, 7, 9,  2,  18.00),
(11, 7, 10, 1,  22.00),
(12, 8, 3,  3,  12.50),
(13, 9, 4,  2,  30.00),
(14, 9, 5,  5,   8.00),
(15, 10, 2, 1,  25.00),
(16, 10, 7, 6,   3.00);


INSERT INTO Refund (RefundID, SaleID, RefundDate) VALUES
(1,  4, '2025-03-10'),  
(2,  7, '2024-11-15'),  
(3, 12, '2025-01-20'),  
(4, 15, '2025-04-25');  


INSERT INTO RefundDetails (RefundID, ProductID, Quantity) VALUES
(1, 4, 2),   
(2, 7, 5),   
(3, 3, 1),   
(4, 2, 1);   

select * from refunddetails;
select * from refund;

select * from staff;
select * from branch;
select * from product;
select * from warehouse;















