from flask import render_template, request
from apps.reports import bp
from apps import db


@bp.route('/')
def index():
    return render_template('reports/index.html', segment='reports')
@bp.route('/branch', methods=['GET', 'POST'])
def branch_report():
    city = request.args.get('city', 'Nablus')
    branch_id = request.args.get('branch_id', type=int)
    branch_name = request.args.get('branch_name')
    category = request.args.get('category', '').strip()

    def row_to_dict(row):
        return dict(row._mapping)

    # Get list of branches by city
    branches_raw = db.session.execute(
        text("SELECT * FROM Branch WHERE City = :city"), {'city': city}
    ).fetchall()
    branches = [row_to_dict(row) for row in branches_raw]

    # Set default branch_id if not provided
    if branch_id is None and branches:
        branch_id = branches[0]['BranchID']

    # Get managers for all branches
    managers_raw = db.session.execute(text("""
        SELECT 
            Branch.BranchID,
            Branch.BranchName,
            Staff.Name AS ManagerName,
            Manager.StartDate,
            Manager.EndDate
        FROM Branch
        JOIN Manager ON Branch.ManagerID = Manager.ManagerID
        JOIN Staff ON Manager.ManagerID = Staff.StaffID
        ORDER BY Branch.BranchID
    """)).fetchall()
    managers = [row_to_dict(row) for row in managers_raw]
    manager_branch = request.args.get('manager_branch', '').strip()

    if manager_branch:
        managers = [m for m in managers if manager_branch.lower() in m['BranchName'].lower()]

    product_summary = []
    if branch_id or branch_name:
        if branch_id:
            if category:
                query = text("""
                    SELECT s.SupplierID, o.BranchID, SUM(od.Quantity) AS TotalBooks
                    FROM OrderDetails od
                    JOIN `order` o ON od.OrderID = o.OrderID
                    JOIN Product p ON od.ProductID = p.ProductID
                    JOIN Category c ON p.CategoryID = c.CategoryID
                    JOIN PurchaseDetails pd ON p.ProductID = pd.ProductID
                    JOIN Purchase pur ON pd.PurchaseID = pur.PurchaseID
                    JOIN Supplier s ON pur.SupplierID = s.SupplierID
                    WHERE o.BranchID = :branch_id AND c.CategoryName = :category
                    GROUP BY s.SupplierID, o.BranchID
                    ORDER BY s.SupplierID
                """)
                params = {'branch_id': branch_id, 'category': category}
            else:
                query = text("""
                    SELECT s.SupplierID, o.BranchID, SUM(od.Quantity) AS TotalBooks
                    FROM OrderDetails od
                    JOIN `order` o ON od.OrderID = o.OrderID
                    JOIN Product p ON od.ProductID = p.ProductID
                    JOIN Category c ON p.CategoryID = c.CategoryID
                    JOIN PurchaseDetails pd ON p.ProductID = pd.ProductID
                    JOIN Purchase pur ON pd.PurchaseID = pur.PurchaseID
                    JOIN Supplier s ON pur.SupplierID = s.SupplierID
                    WHERE o.BranchID = :branch_id
                    GROUP BY s.SupplierID, o.BranchID
                    ORDER BY s.SupplierID
                """)
                params = {'branch_id': branch_id}
        else:
            query = text("""
                SELECT 
                    s.Name AS SupplierName,
                    b.BranchName,
                    c.CategoryName,
                    SUM(pd.Quantity) AS TotalSupplied
                FROM 
                    PurchaseDetails pd
                JOIN Product p ON pd.ProductID = p.ProductID
                JOIN Category c ON p.CategoryID = c.CategoryID
                JOIN Purchase pur ON pd.PurchaseID = pur.PurchaseID
                JOIN Supplier s ON pur.SupplierID = s.SupplierID
                JOIN Branch b ON pur.BranchID = b.BranchID
                WHERE b.BranchName = :branch_name
                  AND (:category IS NULL OR c.CategoryName = :category)
                GROUP BY s.Name, b.BranchName, c.CategoryName
                ORDER BY s.Name
            """)
            params = {'branch_name': branch_name, 'category': category or None}

        product_summary_raw = db.session.execute(query, params).fetchall()
        product_summary = [row_to_dict(row) for row in product_summary_raw]

    # Handle optional reports via POST
    categories_raw = db.session.execute(
        text("SELECT DISTINCT CategoryID, CategoryName FROM Category ORDER BY CategoryName")).fetchall()
    branches_dropdown_raw = db.session.execute(
        text("SELECT BranchID, BranchName FROM Branch")).fetchall()

    categories = [row_to_dict(row) for row in categories_raw]
    branches_dropdown = [row_to_dict(row) for row in branches_dropdown_raw]

    products = []
    branch_sales = []
    branch_avg_orders = []
    selected_category = None
    selected_branch = None

    if request.method == 'POST':
        query_type = request.form.get('query_type')

        if query_type == 'products_by_category':
            selected_category = request.form.get('category_id')
            if selected_category:
                query = text("""
                    SELECT Product.Name, Category.CategoryName
                    FROM Product
                    JOIN Category ON Product.CategoryID = Category.CategoryID
                    WHERE Product.CategoryID = :category_id
                    ORDER BY Category.CategoryName
                """)
                products_raw = db.session.execute(query, {'category_id': selected_category}).fetchall()
                products = [row_to_dict(row) for row in products_raw]

        elif query_type == 'branch_sales':
            selected_branch = request.form.get('branch_id')
            if selected_branch:
                query = text("""
                    SELECT b.BranchID, b.BranchName, SUM(s.SalePrice * s.Quantity) AS TotalSales
                    FROM Sales s
                    JOIN `order` o ON s.OrderID = o.OrderID
                    JOIN Branch b ON o.BranchID = b.BranchID
                    WHERE o.OrderDate >= CURDATE() - INTERVAL 3 MONTH AND b.BranchID = :branch_id
                    GROUP BY b.BranchID, b.BranchName
                """)
                params = {'branch_id': selected_branch}
            else:
                query = text("""
                    SELECT b.BranchID, b.BranchName, SUM(s.SalePrice * s.Quantity) AS TotalSales
                    FROM Sales s
                    JOIN `order` o ON s.OrderID = o.OrderID
                    JOIN Branch b ON o.BranchID = b.BranchID
                    WHERE o.OrderDate >= CURDATE() - INTERVAL 3 MONTH
                    GROUP BY b.BranchID, b.BranchName
                    ORDER BY TotalSales DESC
                """)
                params = {}
            branch_sales_raw = db.session.execute(query, params).fetchall()
            branch_sales = [row_to_dict(row) for row in branch_sales_raw]

        elif query_type == 'avg_order_value':
            selected_branch = request.form.get('branch_id')
            if selected_branch:
                query = text("""
                    SELECT b.BranchName, AVG(od.Quantity * od.UnitPrice) AS AvgOrderValue
                    FROM `order` o
                    JOIN OrderDetails od ON o.OrderID = od.OrderID
                    JOIN Branch b ON o.BranchID = b.BranchID
                    WHERE o.OrderDate >= CURDATE() - INTERVAL 3 MONTH AND b.BranchID = :branch_id
                    GROUP BY o.BranchID, b.BranchName
                """)
                params = {'branch_id': selected_branch}
            else:
                query = text("""
                    SELECT b.BranchName, AVG(od.Quantity * od.UnitPrice) AS AvgOrderValue
                    FROM `order` o
                    JOIN OrderDetails od ON o.OrderID = od.OrderID
                    JOIN Branch b ON o.BranchID = b.BranchID
                    WHERE o.OrderDate >= CURDATE() - INTERVAL 3 MONTH
                    GROUP BY o.BranchID, b.BranchName
                    ORDER BY AvgOrderValue DESC
                """)
                params = {}
            branch_avg_orders_raw = db.session.execute(query, params).fetchall()
            branch_avg_orders = [row_to_dict(row) for row in branch_avg_orders_raw]

    return render_template(
        'reports/branch_reports.html',
        branches=branches,
        branches_dropdown=branches_dropdown,
        city=city,
        managers=managers,
        product_summary=product_summary,
        category=category,
        branch_id=branch_id,
        selected_category=selected_category,
        selected_branch=selected_branch,
        categories=categories,
        products=products,
        branch_sales=branch_sales,
        branch_avg_orders=branch_avg_orders,
        segment='reports'
    )

from flask import render_template

@bp.route('/sales', methods=['GET', 'POST'])
def sales_report():
    # Sales by Branch (last 3 months)
    branch_sales_query = text("""
        SELECT 
            b.BranchID, 
            b.BranchName,
            SUM(s.SalePrice * s.Quantity) AS TotalSales
        FROM 
            Sales s
        JOIN 
            `order` o ON s.OrderID = o.OrderID
        JOIN 
            Branch b ON o.BranchID = b.BranchID
        WHERE 
            o.OrderDate >= CURDATE() - INTERVAL 3 MONTH
        GROUP BY 
            b.BranchID, b.BranchName
        ORDER BY 
            TotalSales DESC;
    """)
    branch_sales = db.session.execute(branch_sales_query).fetchall()


    low_selling_query = text("""
        SELECT p.ProductID, p.Name, SUM(s.Quantity) AS TotalSold
        FROM Sales s
        JOIN Product p ON s.ProductID = p.ProductID
        JOIN Category c ON p.CategoryID = c.CategoryID
        WHERE c.CategoryName = 'Books'
        GROUP BY p.ProductID
        HAVING SUM(s.Quantity) < 10;
    """)
    low_selling = db.session.execute(low_selling_query).fetchall()

    # Monthly Sales (Last 6 months)
    monthly_sales_query = text("""
        SELECT 
            MONTH(OrderDate) AS SaleMonth, 
            SUM(Quantity * SalePrice) AS Revenue
        FROM 
            Sales
        JOIN 
            `Order` ON Sales.OrderID = `Order`.OrderID
        WHERE 
            OrderDate >= CURDATE() - INTERVAL 6 MONTH
        GROUP BY 
            MONTH(OrderDate)
        ORDER BY 
            SaleMonth;
    """)
    monthly_sales = db.session.execute(monthly_sales_query).fetchall()

    # Get dropdown values for branches and categories using SQLAlchemy
    branches = db.session.execute(text("SELECT BranchID, BranchName FROM Branch ORDER BY BranchName")).fetchall()
    categories = db.session.execute(text("SELECT CategoryID, CategoryName FROM Category ORDER BY CategoryName")).fetchall()

    sales_results = []
    selected_branch = None
    selected_category = None
    if request.method == 'POST':
        selected_branch = request.form.get('branch_id')
        selected_category = request.form.get('category_id')

        if selected_branch and selected_category:
            filtered_sales_query = text("""
                SELECT s.SaleID, o.OrderDate, p.Name AS ProductName, s.Quantity, s.SalePrice, o.BranchID
                FROM Sales s
                JOIN `order` o ON s.OrderID = o.OrderID
                JOIN Product p ON s.ProductID = p.ProductID
                JOIN Category c ON p.CategoryID = c.CategoryID
                WHERE o.BranchID = :branch_id AND c.CategoryID = :category_id
                ORDER BY o.OrderDate DESC
                LIMIT 10
            """)
            sales_results = db.session.execute(filtered_sales_query, {
                'branch_id': int(selected_branch),
                'category_id': int(selected_category)
            }).fetchall()

    return render_template(
        'reports/sales_reports.html',
        branch_sales=branch_sales,
        low_selling=low_selling,
        monthly_sales=monthly_sales,
        branches=branches,
        categories=categories,
        sales_results=sales_results,
        selected_branch=selected_branch,
        selected_category=selected_category
    )



from apps.reports import bp

@bp.route('/supplier')
def supplier_report():

    supplier_name = request.args.get('supplier_name', '').strip()

    sql = text(f"""
        SELECT 
            s.SupplierID,
            s.Name AS SupplierName,
            SUM(pd.Quantity) AS TotalDelivered
        FROM Supplier s
        JOIN Purchase p ON s.SupplierID = p.SupplierID
        JOIN PurchaseDetails pd ON p.PurchaseID = pd.PurchaseID
        WHERE (:supplier_name = '' OR s.Name LIKE :like_name)
        GROUP BY s.SupplierID, s.Name
        ORDER BY TotalDelivered DESC;
    """)
    params = {
        'supplier_name': supplier_name,
        'like_name': f'%{supplier_name}%'
    }
    suppliers = db.session.execute(sql, params).fetchall()


    return render_template(
        'reports/supplier_reports.html',
        suppliers=suppliers,
        supplier_name=supplier_name,
        segment='reports'
    )

@bp.route('/inventory', methods=['GET', 'POST'])
def inventory_report():
    category = request.args.get('category', '').strip()
    low_stock_results = []

    # Always run the low stock query (filtered if category is provided)
    if request.method == 'POST' or category:
        query_stock = """
            SELECT 
                P.ProductID, 
                P.Name AS ProductName, 
                C.CategoryName,
                I.WarehouseID, 
                SUM(I.Quantity) AS TotalQuantity
            FROM Product P 
            JOIN Inventory I ON P.ProductID = I.ProductID 
            JOIN Category C ON P.CategoryID = C.CategoryID
        """
        conditions = []
        params = {}

        if category:
            conditions.append("C.CategoryName LIKE :category")
            params["category"] = f"%{category}%"

        query_stock += " WHERE " + " AND ".join(conditions) if conditions else ""
        query_stock += """
            GROUP BY P.ProductID, I.WarehouseID
            HAVING SUM(I.Quantity) < 15
            ORDER BY TotalQuantity ASC
        """

        low_stock_results = db.session.execute(text(query_stock), params).fetchall()

    return render_template(
        'reports/inventory_reports.html',
        low_stock_results=low_stock_results,
        category=category,
        segment='reports'
    )


@bp.route('/refunds')
def refund_report():
    search = request.args.get('search', '').strip()

    query = """
        SELECT 
            b.BranchName,
            o.BranchID, 
            COUNT(DISTINCT r.RefundID) AS TotalRefunds
        FROM 
            Refund r
        JOIN 
            Sales s ON r.SaleID = s.SaleID
        JOIN 
            `order` o ON s.OrderID = o.OrderID
        JOIN 
            Branch b ON o.BranchID = b.BranchID
        WHERE 
            r.RefundDate >= CURDATE() - INTERVAL 6 MONTH
    """

    params = {}

    if search:
        query += " AND b.BranchName LIKE :search"
        params['search'] = f"%{search}%"

    query += """
        GROUP BY 
            o.BranchID, b.BranchName
        ORDER BY 
            o.BranchID;
    """

    result_proxy = db.session.execute(text(query), params).fetchall()
    result = [dict(row._mapping) for row in result_proxy]

    return render_template('reports/refund_reports.html', result=result, segment='reports')



@bp.route('/product', methods=['GET', 'POST'])
def product_report():
    # Zero inventory products
    zero_inventory_query = text("""
        SELECT p.ProductID, p.Name
        FROM Product p
        JOIN Inventory i ON p.ProductID = i.ProductID
        WHERE i.Quantity = 0
    """)
    zero_inventory_products = db.session.execute(zero_inventory_query).fetchall()

    # Category dropdown
    categories_query = text("SELECT CategoryID, CategoryName FROM Category ORDER BY CategoryName")
    categories = db.session.execute(categories_query).fetchall()

    # Initialize report variables
    bestselling_products = []
    top_category_sales = []
    selected_category = None
    selected_time_period = None

    if request.method == 'POST':
        query_type = request.form.get('query_type')
        selected_time_period = request.form.get('time_period', '1')

        if query_type == 'bestselling':
            bestselling_query = text("""
                SELECT p.Name, SUM(s.Quantity) AS TotalSold
                FROM Sales s
                JOIN Product p ON s.ProductID = p.ProductID
                JOIN `Order` o ON s.OrderID = o.OrderID
                WHERE o.OrderDate >= CURDATE() - INTERVAL :months MONTH
                GROUP BY s.ProductID, p.Name
                ORDER BY TotalSold DESC
                LIMIT 5
            """)
            bestselling_products = db.session.execute(
                bestselling_query, {'months': selected_time_period}
            ).fetchall()

        elif query_type == 'top_category':
            selected_category = request.form.get('category_id')
            selected_time_period = request.form.get('time_period', '12')

            if selected_category:
                top_category_query = text("""
                    SELECT c.CategoryName, SUM(s.Quantity * s.SalePrice) AS TotalSales
                    FROM Sales s
                    JOIN Product p ON s.ProductID = p.ProductID
                    JOIN Category c ON p.CategoryID = c.CategoryID
                    JOIN `Order` o ON s.OrderID = o.OrderID
                    WHERE o.OrderDate >= CURDATE() - INTERVAL :months MONTH AND c.CategoryID = :cat_id
                    GROUP BY c.CategoryID, c.CategoryName
                """)
                top_category_sales = db.session.execute(
                    top_category_query, {'months': selected_time_period, 'cat_id': selected_category}
                ).fetchall()
            else:
                top_category_query = text("""
                    SELECT c.CategoryName, SUM(s.Quantity * s.SalePrice) AS TotalSales
                    FROM Sales s
                    JOIN Product p ON s.ProductID = p.ProductID
                    JOIN Category c ON p.CategoryID = c.CategoryID
                    JOIN `Order` o ON s.OrderID = o.OrderID
                    WHERE o.OrderDate >= CURDATE() - INTERVAL :months MONTH
                    GROUP BY c.CategoryID, c.CategoryName
                    ORDER BY TotalSales DESC
                    LIMIT 5
                """)
                top_category_sales = db.session.execute(
                    top_category_query, {'months': selected_time_period}
                ).fetchall()

    return render_template(
        'reports/product_reports.html',
        zero_inventory_products=zero_inventory_products,
        categories=categories,
        bestselling_products=bestselling_products,
        top_category_sales=top_category_sales,
        selected_category=selected_category,
        selected_time_period=selected_time_period,
        segment='reports'
    )



@bp.route('/staff', methods=['GET', 'POST'])
def staff_report():
    # Get branches for dropdown
    branches = db.session.execute(
        text("SELECT BranchID, BranchName FROM Branch ORDER BY BranchName")
    ).fetchall()

    selected_branch = None
    staff = []

    if request.method == 'POST':
        selected_branch = request.form.get('branch_id')
        if selected_branch:
            staff = db.session.execute(
                text("SELECT * FROM Staff WHERE BranchID = :branch_id"),
                {'branch_id': selected_branch}
            ).fetchall()

    return render_template(
        'reports/staff_reports.html',
        branches=branches,
        staff=staff,
        selected_branch=selected_branch,
        segment='reports'
    )

from sqlalchemy import text

@bp.route('/warehouse', methods=['GET', 'POST'])
def warehouse_report():
    # Dropdown queries
    warehouses = db.session.execute(text("SELECT WarehouseID, Name FROM Warehouse")).fetchall()
    categories = db.session.execute(text("SELECT CategoryID, CategoryName FROM Category ORDER BY CategoryName")).fetchall()
    suppliers = db.session.execute(text("SELECT SupplierID, Name FROM Supplier")).fetchall()

    selected_warehouse = None
    selected_category = None
    selected_supplier = None
    category_stock = []
    supplier_products = []

    if request.method == 'POST':
        query_type = request.form.get('query_type')

        if query_type == 'category_stock':
            selected_warehouse = request.form.get('warehouse_id')
            category_stock_query = text("""
                SELECT c.CategoryName, SUM(i.Quantity) AS TotalStock
                FROM Product p
                JOIN Inventory i ON p.ProductID = i.ProductID
                JOIN Category c ON p.CategoryID = c.CategoryID
                WHERE i.WarehouseID = :warehouse_id
                GROUP BY c.CategoryID, c.CategoryName
                ORDER BY TotalStock DESC
            """)
            category_stock = db.session.execute(category_stock_query, {'warehouse_id': selected_warehouse}).fetchall()

        elif query_type == 'supplier_products':
            selected_category = request.form.get('category_id')
            selected_supplier = request.form.get('supplier_id')
            supplier_products_query = text("""
                SELECT p.ProductID, p.Name, w.Name as WarehouseName, i.EntryDate
                FROM Product p
                JOIN Category c ON p.CategoryID = c.CategoryID
                JOIN Inventory i ON p.ProductID = i.ProductID
                JOIN Warehouse w ON i.WarehouseID = w.WarehouseID
                JOIN PurchaseDetails pd ON p.ProductID = pd.ProductID
                JOIN Purchase pur ON pd.PurchaseID = pur.PurchaseID
                WHERE c.CategoryID = :category_id AND pur.SupplierID = :supplier_id
                ORDER BY i.EntryDate DESC
            """)
            supplier_products = db.session.execute(supplier_products_query, {
                'category_id': selected_category,
                'supplier_id': selected_supplier
            }).fetchall()

    return render_template(
        'reports/warehouse_reports.html',
        warehouses=warehouses,
        categories=categories,
        suppliers=suppliers,
        category_stock=category_stock,
        supplier_products=supplier_products,
        selected_warehouse=selected_warehouse,
        selected_category=selected_category,
        selected_supplier=selected_supplier
    )
@bp.route('/category')
def category_report():
    return render_template('reports/category_reports.html')  # Create this template
@bp.route('/manager')
def manager_report():
    return render_template('reports/manager_reports.html')  # Create this template
