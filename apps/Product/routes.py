from flask import render_template, request, redirect, url_for, flash
from apps import db
from apps.Product import bp
from apps.Product.models import Product

@bp.route('/products')
def view_products():
    products = Product.query.all()
    return render_template('dyn_dt/product.html', products=products, segment='product')

@bp.route('/add_product', methods=['GET', 'POST'])
def add_product():
    if request.method == 'POST':
        new_product = Product(
            Name=request.form['name'],
            Description=request.form['description'],
            UnitPrice=request.form['unit_price'],
            CategoryID=request.form['category_id'],
            Type=request.form['type']
        )
        db.session.add(new_product)
        db.session.commit()
        flash('✅ Product added successfully!', 'success')
        return redirect(url_for('product.view_products'))
    return render_template('dyn_dt/add_product.html', segment='product')

@bp.route('/edit_product/<int:id>', methods=['POST'])
def edit_product(id):
    product = Product.query.get_or_404(id)
    product.Name = request.form['name']
    product.Description = request.form['description']
    product.UnitPrice = request.form['unit_price']
    product.CategoryID = request.form['category_id']
    product.Type = request.form['type']
    db.session.commit()
    flash('✅ Product updated successfully!', 'success')
    return redirect(url_for('product.view_products'))

@bp.route('/delete_product/<int:id>')
def delete_product(id):
    product = Product.query.get_or_404(id)
    db.session.delete(product)
    db.session.commit()
    flash('🗑️ Product deleted.', 'warning')
    return redirect(url_for('product.view_products'))
