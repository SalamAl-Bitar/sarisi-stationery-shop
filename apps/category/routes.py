from flask import render_template, request, redirect, url_for, flash
from apps import db
from apps.category import bp
from apps.category.models import Category

@bp.route('/categories')
def view_categories():
    categories = Category.query.all()
    return render_template('dyn_dt/category.html', categories=categories, segment='category')

@bp.route('/add_category', methods=['GET', 'POST'])
def add_category():
    if request.method == 'POST':
        new_category = Category(
            CategoryName=request.form['name'],
            Description=request.form['description']
        )
        db.session.add(new_category)
        db.session.commit()
        flash('Category added successfully!', 'success')
        return redirect(url_for('category.view_categories'))
    return render_template('dyn_dt/add_category.html', segment='category')

@bp.route('/edit_category/<int:id>', methods=['POST'])
def edit_category(id):
    category = Category.query.get_or_404(id)
    category.CategoryName = request.form['name']
    category.Description = request.form['description']
    db.session.commit()
    flash('Category updated successfully!', 'success')
    return redirect(url_for('category.view_categories'))

@bp.route('/delete_category/<int:id>')
def delete_category(id):
    category = Category.query.get_or_404(id)
    db.session.delete(category)
    db.session.commit()
    flash('Category deleted.', 'warning')
    return redirect(url_for('category.view_categories'))