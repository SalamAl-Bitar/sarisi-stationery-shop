from flask import render_template, request, redirect, url_for, flash
from apps.sales import bp
from apps.sales.models import Sales
from apps import db

@bp.route('/sales')
def view_sales():
    sales = Sales.query.all()
    return render_template('dyn_dt/sales.html', sales=sales, segment='sales')
@bp.route('/add', methods=['GET', 'POST'])
def add_sale():
    if request.method == 'POST':
        try:
            new_sale = Sales(
                SaleID=request.form['SaleID'],
                OrderID=request.form['OrderID'],
                ProductID=request.form['ProductID'],
                Quantity=request.form['Quantity'],
                SalePrice=request.form['SalePrice']
            )
            db.session.add(new_sale)
            db.session.commit()
            flash('Sale added successfully', 'success')
        except Exception as e:
            flash(f'Error: {e}', 'danger')
        return redirect(url_for('sales.view_sales'))

    # Add missing return here:
    return render_template('dyn_dt/add_sales.html', segment='sales')

@bp.route('/edit_sale/<int:id>', methods=['POST'])
def edit_sale(id):
    sale = Sales.query.get_or_404(id)
    sale.OrderID = request.form['OrderID']
    sale.ProductID = request.form['ProductID']
    sale.Quantity = request.form['Quantity']
    sale.SalePrice = request.form['SalePrice']
    db.session.commit()
    flash('Sale updated successfully', 'success')
    return redirect(url_for('sales.list_sales'))

@bp.route('/delete_sale/<int:id>')
def delete_sale(id):
    sale = Sales.query.get_or_404(id)
    db.session.delete(sale)
    db.session.commit()
    flash('Sale deleted successfully', 'warning')
    return redirect(url_for('sales.list_sales'))
