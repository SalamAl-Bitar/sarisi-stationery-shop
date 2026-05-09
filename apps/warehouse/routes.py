# apps/warehouse/routes.py
from flask import render_template, request, redirect, url_for, flash
from apps import db
from apps.warehouse import bp
from apps.warehouse.models import Warehouse

@bp.route('/warehouses')
def view_warehouses():
    warehouses = Warehouse.query.all()
    return render_template('dyn_dt/warehouse.html', warehouses=warehouses, segment='warehouse')


@bp.route('/add_warehouse', methods=['GET', 'POST'])
def add_warehouse():
    if request.method == 'POST':
        new_warehouse = Warehouse(
            Name=request.form['name'],
            Location=request.form['location']
        )
        db.session.add(new_warehouse)
        db.session.commit()
        flash('Warehouse added successfully!', 'success')
        return redirect(url_for('warehouse.view_warehouses'))

    return render_template('dyn_dt/add_warehouse.html', segment='warehouse')


@bp.route('/edit_warehouse/<int:id>', methods=['POST'])
def edit_warehouse(id):
    warehouse = Warehouse.query.get_or_404(id)
    warehouse.Name = request.form['name']
    warehouse.Location = request.form['location']
    db.session.commit()
    flash('Warehouse updated successfully!', 'success')
    return redirect(url_for('warehouse.view_warehouses'))

@bp.route('/delete_warehouse/<int:id>')
def delete_warehouse(id):
    warehouse = Warehouse.query.get_or_404(id)
    db.session.delete(warehouse)
    db.session.commit()
    flash('Warehouse deleted.', 'warning')
    return redirect(url_for('warehouse.view_warehouses'))