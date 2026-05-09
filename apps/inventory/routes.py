from flask import render_template, request, redirect, url_for, flash
from apps.inventory import bp
from apps import db
from apps.inventory.models import Inventory
from apps.Product.models import Product
from apps.warehouse.models import Warehouse
from datetime import date

# View all inventory entries
@bp.route('/inventory')
def view_inventory():
    inventory = Inventory.query.all()
    return render_template('dyn_dt/inventory.html', inventory=inventory, segment='inventory')

# Add a new inventory entry
@bp.route('/add', methods=['GET', 'POST'])
def add_inventory():
    if request.method == 'POST':
        try:
            product_id = int(request.form['product_id'])
            warehouse_id = int(request.form['warehouse_id'])
            quantity = int(request.form['quantity'])
            entry_date = date.today()

            new_entry = Inventory(
                ProductID=product_id,
                WarehouseID=warehouse_id,
                Quantity=quantity,
                EntryDate=entry_date
            )
            db.session.add(new_entry)
            db.session.commit()
            flash('Inventory entry added successfully!', 'success')
        except Exception as e:
            db.session.rollback()
            flash(f'Error adding inventory: {e}', 'danger')
        return redirect(url_for('inventory.view_inventory'))

    products = Product.query.all()
    warehouses = Warehouse.query.all()
    return render_template('dyn_dt/add_inventory.html', products=products, warehouses=warehouses, segment='inventory')

# View inventory entry (optional detail view)
@bp.route('/details/<int:product_id>/<int:warehouse_id>')
def inventory_details(product_id, warehouse_id):
    entry = Inventory.query.get_or_404((product_id, warehouse_id))
    return render_template('dyn_dt/inventory_details.html', entry=entry, segment='inventory')

# Delete an inventory entry
@bp.route('/delete/<int:product_id>/<int:warehouse_id>')
def delete_inventory(product_id, warehouse_id):
    entry = Inventory.query.get_or_404((product_id, warehouse_id))
    db.session.delete(entry)
    db.session.commit()
    flash("Inventory entry deleted.", "warning")
    return redirect(url_for('inventory.view_inventory'))
@bp.route('/edit_inventory/<int:product_id>/<int:warehouse_id>', methods=['POST'])
def edit_inventory(product_id, warehouse_id):
    inventory_item = Inventory.query.filter_by(ProductID=product_id, WarehouseID=warehouse_id).first_or_404()

    # Update fields from form
    inventory_item.Quantity = request.form['quantity']
    inventory_item.EntryDate = request.form['entry_date']

    db.session.commit()
    flash('Inventory updated successfully!', 'success')
    return redirect(url_for('inventory.view_inventory'))
