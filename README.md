# Sarisi Stationery Shop — Database Management System

A full-stack web application for managing a multi-branch stationery shop chain. Built as a course project for COMP333: Database Systems at Birzeit University.

---

## Overview

The system manages all operations of the **Sarisi Stationery Shop** chain across multiple branches and warehouses, including inventory tracking, sales processing, supplier management, staff records, customer orders, and refund handling.

---

## Features

- **Multi-branch inventory management** — track stock across branches and warehouses
- **Order & sales processing** — create and manage customer orders with payment tracking
- **Supplier management** — handle purchase orders and supplier relationships
- **Staff management** — assign staff to branches with role-based records
- **Refund & return processing** — full refund workflow with reason tracking
- **Sales reporting** — branch performance, top products, low-stock alerts
- **Fully normalized database** — schema normalized to 3NF (16 tables)

---

## Database Schema (16 Tables)

```
Warehouse, Branch, Staff, Manager, Supplier, Category,
Product, Customer, Order, OrderDetails, Purchase,
PurchaseDetails, Inventory, Sales, Refund, RefundDetails
```

Key design decisions:
- Auto-increment primary keys on all main entity tables
- Foreign key constraints with CASCADE and RESTRICT options
- Composite primary keys on associative tables (OrderDetails, Inventory, etc.)
- ENUM types for standardized fields (PaymentMethod)
- Full normalization from 1NF → 3NF eliminating all partial and transitive dependencies

---

## Tech Stack

| Layer | Technology |
|---|---|
| Backend | Python (Flask) |
| Database | MySQL |
| Frontend | HTML, CSS, JavaScript |
| DB Design Tool | MySQL Workbench |
| Query Language | SQL |

---

## Project Structure

```
sarisi-stationery-shop/
│
├── app/
│   ├── __init__.py
│   ├── routes.py
│   └── models.py
├── templates/          # HTML pages
├── static/             # CSS, JS, images
├── database/
│   └── schema.sql      # Full database schema with sample data
├── .env.example        # Environment variable template
├── requirements.txt
└── README.md
```

---

## Setup & Installation

### 1. Clone the repository
```bash
git clone https://github.com/SalamAl-Bitar/sarisi-stationery-shop.git
cd sarisi-stationery-shop
```

### 2. Install Python dependencies
```bash
pip install -r requirements.txt
```

### 3. Set up the database
```bash
# Create the database in MySQL
mysql -u root -p
CREATE DATABASE sarisi_db;
exit

# Import the schema
mysql -u root -p sarisi_db < database/schema.sql
```

### 4. Configure environment variables
```bash
cp .env.example .env
# Edit .env with your MySQL credentials
```

### 5. Run the app
```bash
flask run
```

---

## Environment Variables

Create a `.env` file based on `.env.example`:

```
DB_HOST=localhost
DB_USER=root
DB_PASSWORD=your_password
DB_NAME=sarisi_db
SECRET_KEY=your_secret_key
```

---

## Sample Queries

**Total sales per branch (last quarter)**
```sql
SELECT b.BranchID, SUM(s.SalePrice * s.Quantity) AS TotalSales
FROM Sales s
JOIN `order` o ON s.OrderID = o.OrderID
JOIN Branch b ON o.BranchID = b.BranchID
WHERE o.OrderDate >= CURDATE() - INTERVAL 3 MONTH
GROUP BY b.BranchID
ORDER BY TotalSales DESC;
```

**Products nearing out-of-stock**
```sql
SELECT P.ProductID, P.Name, SUM(I.Quantity) AS TotalQuantity
FROM Product P
JOIN Inventory I ON P.ProductID = I.ProductID
GROUP BY P.ProductID
HAVING TotalQuantity < 15
ORDER BY TotalQuantity ASC;
```

---

## Authors

- **Salam Al-Bitar** — [github.com/SalamAl-Bitar](https://github.com/SalamAl-Bitar)
- **Layan Seyam**

Birzeit University — COMP333 Database Systems, 2024/25
