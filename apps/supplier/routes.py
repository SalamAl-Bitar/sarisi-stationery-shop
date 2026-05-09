# apps/supplier/routes.py
from flask import render_template, request, redirect, url_for, flash
from apps import db
from apps.supplier import bp
from apps.supplier.models import Supplier

@bp.route('/suppliers')
def view_suppliers():
    suppliers = Supplier.query.all()
    return render_template('dyn_dt/supplier.html', suppliers=suppliers, segment='supplier')

@bp.route('/add_supplier', methods=['GET', 'POST'])
def add_supplier():
    if request.method == 'POST':
        new_supplier = Supplier(
            Name=request.form['name'],
            Phone=request.form['phone'],
            Email=request.form['email']
        )
        db.session.add(new_supplier)
        db.session.commit()
        flash('Supplier added successfully!', 'success')
        return redirect(url_for('supplier.view_suppliers'))
    return render_template('dyn_dt/add_supplier.html', segment='supplier')

@bp.route('/edit_supplier/<int:id>', methods=['POST'])
def edit_supplier(id):
    supplier = Supplier.query.get_or_404(id)
    supplier.Name = request.form['name']
    supplier.Phone = request.form['phone']
    supplier.Email = request.form['email']
    db.session.commit()
    flash('Supplier updated successfully!', 'success')
    return redirect(url_for('supplier.view_suppliers'))

@bp.route('/delete_supplier/<int:id>')
def delete_supplier(id):
    supplier = Supplier.query.get_or_404(id)
    db.session.delete(supplier)
    db.session.commit()
    flash('Supplier deleted.', 'warning')
    return redirect(url_for('supplier.view_suppliers'))
