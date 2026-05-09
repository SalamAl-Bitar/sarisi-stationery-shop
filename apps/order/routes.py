# apps/order/routes.py
from flask import render_template, request, redirect, url_for, flash
from apps import db
from apps.order import bp
from apps.order.models import Order  # ✅ Use the proper model
from apps.order_details.models import OrderDetails
from apps.customers.models import Customer
from apps.Branch.models import Branch
from apps.Product.models import Product
from datetime import date
@bp.route('/orders')
def view_orders():
    orders = Order.query.all()
    for o in orders:
        for item in o.order_details:
            print(item.product.Name)  # ✅ Now works
    return render_template('dyn_dt/orders.html', orders=orders)

@bp.route('/add_order', methods=['GET', 'POST'])
def add_order():
    if request.method == 'POST':
        customer_id = request.form['customer_id']
        branch_id = request.form['branch_id']
        order_date = request.form['order_date']
        status = request.form['status']

        order = Order(
            CustomerID=customer_id,
            BranchID=branch_id,
            OrderDate=order_date,
            Status=status
        )

        db.session.add(order)
        db.session.commit()

        # Add order items
        product_ids = request.form.getlist('product_ids[]')
        quantities = request.form.getlist('quantities[]')
        for pid, qty in zip(product_ids, quantities):
            detail = OrderDetails(OrderID=order.OrderID, ProductID=pid, Quantity=int(qty))
            db.session.add(detail)

        db.session.commit()
        flash('Order created successfully!', 'success')
        return redirect(url_for('order.view_orders'))

    customers = Customer.query.all()
    branches = Branch.query.all()
    products = Product.query.all()
    return render_template('dyn_dt/add_order.html', customers=customers, branches=branches, products=products, segment='order')

@bp.route('/mark_done/<int:id>')
def mark_done(id):
    order = Order.query.get_or_404(id)
    order.Status = 'Done'
    db.session.commit()
    flash('Order marked as done!', 'info')
    return redirect(url_for('order.view_orders'))

@bp.route('/order/<int:id>')
def view_order_details(id):
    order = Order.query.get_or_404(id)
    details = OrderDetails.query.filter_by(OrderID=id).all()
    return render_template('dyn_dt/order_details.html', order=order, details=details, segment='order')

# ✅ Edit Order Route
@bp.route('/edit_order/<int:id>', methods=['GET', 'POST'])
def edit_order(id):
    order = Order.query.get_or_404(id)

    if request.method == 'POST':
        order.CustomerID = request.form['customer_id']
        order.BranchID = request.form['branch_id']

        # Clear old order details
        OrderDetails.query.filter_by(OrderID=order.OrderID).delete()

        # Add updated order items
        product_ids = request.form.getlist('product_ids[]')
        quantities = request.form.getlist('quantities[]')
        for pid, qty in zip(product_ids, quantities):
            detail = OrderDetails(OrderID=order.OrderID, ProductID=pid, Quantity=int(qty))
            db.session.add(detail)

        db.session.commit()
        flash('Order updated successfully!', 'info')
        return redirect(url_for('order.view_orders'))

    customers = Customer.query.all()
    branches = Branch.query.all()
    products = Product.query.all()
    existing_details = OrderDetails.query.filter_by(OrderID=id).all()

    return render_template('dyn_dt/edit_order.html',
                           order=order,
                           customers=customers,
                           branches=branches,
                           products=products,
                           details=existing_details)

# ✅ Delete Order Route
@bp.route('/delete_order/<int:id>', methods=['GET'])
def delete_order(id):
    order = Order.query.get_or_404(id)

    # Delete order details first
    OrderDetails.query.filter_by(OrderID=id).delete()

    # Then delete the order
    db.session.delete(order)
    db.session.commit()

    flash('Order deleted successfully!', 'warning')
    return redirect(url_for('order.view_orders'))

    customers = Customer.query.all()
    branches = Branch.query.all()
    products = Product.query.all()
    existing_details = OrderDetails.query.filter_by(OrderID=id).all()
    return render_template('dyn_dt/edit_order.html', order=order, customers=customers, branches=branches, products=products, details=existing_details)
