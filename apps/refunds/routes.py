# apps/refund/routes.py
from flask import render_template, request, redirect, url_for, flash
from apps import db
from apps.refunds import bp
from apps.refunds.models import Refund, RefundDetails
from apps.sales.models import Sales
from apps.Product.models import Product
from datetime import date
print("💡 Defining refunds routes...")

@bp.route('/refunds')
def view_refunds():
    refunds = Refund.query.all()
    sales = Sales.query.all()
    for r in refunds:
        for item in r.refund_details:
            print(item.product.Name)  # Access related product info
    return render_template('dyn_dt/refunds.html', refunds=refunds, sales=sales, segment='refund')
@bp.route('/add_refund', methods=['GET', 'POST'])
def add_refund():
    if request.method == 'POST':
        sale_id = request.form['sale_id']
        refund = Refund(
            SaleID=sale_id,
            RefundDate=date.today()
        )
        db.session.add(refund)
        db.session.commit()

        # Add refund items
        product_ids = request.form.getlist('product_ids[]')
        quantities = request.form.getlist('quantities[]')
        for pid, qty in zip(product_ids, quantities):
            detail = RefundDetails(RefundID=refund.RefundID, ProductID=pid, Quantity=int(qty))
            db.session.add(detail)

        db.session.commit()
        flash('Refund created successfully!', 'success')
        return redirect(url_for('refunds.view_refunds'))

    sales = Sales.query.all()
    products = Product.query.all()
    return render_template('dyn_dt/add_refund.html', sales=sales, products=products, segment='refund')

@bp.route('/edit/<int:id>', methods=['GET', 'POST'])
def edit_refund(id):
    refund = Refund.query.get_or_404(id)
    details = RefundDetails.query.filter_by(RefundID=id).all()

    if request.method == 'POST':
        try:
            refund.SaleID = request.form['sale_id']
            db.session.query(RefundDetails).filter_by(RefundID=id).delete()

            product_ids = request.form.getlist('product_ids[]')
            quantities = request.form.getlist('quantities[]')
            for pid, qty in zip(product_ids, quantities):
                detail = RefundDetails(
                    RefundID=id,
                    ProductID=pid,
                    Quantity=int(qty)
                )
                db.session.add(detail)

            db.session.commit()
            flash('Refund updated.', 'success')
        except Exception as e:
            flash(f'Error: {e}', 'danger')
        return redirect(url_for('refunds.list_refunds'))

    sales = Sales.query.all()
    products = Product.query.all()
    return render_template('dyn_dt/edit_refund.html', refund=refund, details=details, sales=sales, products=products, segment='refund')

@bp.route('/delete/<int:id>')
def delete_refund(id):
    refund = Refund.query.get_or_404(id)
    try:
        db.session.query(RefundDetails).filter_by(RefundID=id).delete()
        db.session.delete(refund)
        db.session.commit()
        flash("Refund deleted.", "warning")
    except Exception as e:
        flash(f"Delete failed: {e}", "danger")
    return redirect(url_for('refunds.list_refunds'))

@bp.route('/details/<int:id>')
def view_refund_details(id):
    refund = Refund.query.get_or_404(id)
    details = RefundDetails.query.filter_by(RefundID=id).all()
    return render_template('dyn_dt/refund_details.html', refund=refund, details=details, segment='refund')