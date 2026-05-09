# apps/purchase/routes.py
from flask import render_template, request, redirect, url_for, flash
from apps import db
from apps.purchase import bp
from apps.purchase.models import Purchase, PurchaseDetails
from apps.supplier.models import Supplier
from apps.warehouse.models import Warehouse
from apps.Product.models import Product
from datetime import date
from sqlalchemy.exc import SQLAlchemyError

@bp.route('/purchases')
def view_purchases():
    purchases = Purchase.query.all()
    # Access details like this: purchase.purchase_details
    return render_template('dyn_dt/purchases.html', purchases=purchases, segment='purchase')


@bp.route('/add_purchase', methods=['GET', 'POST'])
def add_purchase():
    if request.method == 'POST':
        supplier_id = request.form['supplier_id']
        warehouse_id = request.form['warehouse_id']
        purchase = Purchase(
            SupplierID=supplier_id,
            WarehouseID=warehouse_id,
            PurchaseDate=date.today()
        )
        db.session.add(purchase)
        db.session.commit()

        # Add purchase details items
        product_ids = request.form.getlist('Product_ids[]')
        quantities = request.form.getlist('quantities[]')
        unit_costs = request.form.getlist('unit_costs[]')
        for pid, qty, cost in zip(product_ids, quantities, unit_costs):
            detail = PurchaseDetails(
                PurchaseID=purchase.PurchaseID,
                ProductID=pid,
                Quantity=int(qty),
                UnitCost=float(cost)
            )
            db.session.add(detail)

        db.session.commit()
        flash('Purchase created successfully!', 'success')
        return redirect(url_for('purchase.view_purchases'))

    suppliers = Supplier.query.all()
    warehouses = Warehouse.query.all()
    products = Product.query.all()
    return render_template('dyn_dt/add_purchase.html', suppliers=suppliers, warehouses=warehouses, products=products, segment='purchase')


@bp.route('/purchase/<int:id>')
def view_purchase_details(id):
    purchase = Purchase.query.get_or_404(id)
    details = PurchaseDetails.query.filter_by(PurchaseID=id).all()
    return render_template('dyn_dt/purchase_details.html', purchase=purchase, details=details, segment='purchase')

@bp.route('/delete_purchase/<int:id>')
def delete_purchase(id):
    purchase = Purchase.query.get_or_404(id)

    # Delete purchase details first due to foreign key constraint
    PurchaseDetails.query.filter_by(PurchaseID=id).delete()

    db.session.delete(purchase)
    db.session.commit()
    flash('Purchase deleted.', 'warning')
    return redirect(url_for('purchase.view_purchases'))

@bp.route('/edit_purchase/<int:id>', methods=['GET', 'POST'])
def edit_purchase(id):
    purchase = Purchase.query.get_or_404(id)
    suppliers = Supplier.query.all()
    warehouses = Warehouse.query.all()
    products = Product.query.all()
    details = PurchaseDetails.query.filter_by(PurchaseID=id).all()

    if request.method == 'POST':
        try:
            # Update main purchase info
            purchase.SupplierID = request.form['supplier_id']
            purchase.WarehouseID = request.form['warehouse_id']
            db.session.commit()

            # Delete old details
            PurchaseDetails.query.filter_by(PurchaseID=id).delete()

            # Add updated details
            product_ids = request.form.getlist('Product_ids[]')
            quantities = request.form.getlist('quantities[]')
            unit_costs = request.form.getlist('unit_costs[]')

            for pid, qty, cost in zip(product_ids, quantities, unit_costs):
                detail = PurchaseDetails(
                    PurchaseID=id,
                    ProductID=pid,
                    Quantity=int(qty),
                    UnitCost=float(cost)
                )
                db.session.add(detail)

            db.session.commit()
            flash('Purchase updated successfully!', 'success')
        except SQLAlchemyError as e:
            db.session.rollback()
            flash(f"Database error: {str(e)}", "danger")

        return redirect(url_for('purchase.view_purchases'))

    return render_template(
        'dyn_dt/edit_purchase.html',
        purchase=purchase,
        details=details,
        suppliers=suppliers,
        warehouses=warehouses,
        products=products,
        segment='purchase'
    )