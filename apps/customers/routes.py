from flask import render_template, request, redirect, url_for, flash
from apps.customers import bp
from apps import db
from apps.customers.models import Customer

# Main route to display customers page
@bp.route('/')
@bp.route('/customers')
@bp.route('/view_customers')
def view_customers():
    try:
        customers = Customer.query.all()
        print(f"Found {len(customers)} customers")  # Debug print
        # Using the correct template file name
        return render_template('dyn_dt/customers.html', customers=customers, segment='customers')
    except Exception as e:
        print(f"Error: {e}")
        return f"Error loading customers: {e}"

# Route to show add customer form
@bp.route('/add_customer', methods=['GET', 'POST'])
def add_customer():
    if request.method == 'POST':
        try:
            customer = Customer(
                Name=request.form['name'],
                Email=request.form['email'],
                Phone=request.form['phone'],
                CustomerType=request.form['type']
            )
            db.session.add(customer)
            db.session.commit()
            flash('Customer added successfully!', 'success')
            return redirect(url_for('customers.view_customers'))
        except Exception as e:
            flash(f'Error adding customer: {e}', 'error')
            return redirect(url_for('customers.view_customers'))

    return render_template('dyn_dt/add_customer.html', segment='customers')

# Edit customer route
@bp.route('/edit_customer/<int:id>', methods=['POST'])
def edit_customer(id):
    try:
        customer = Customer.query.filter_by(CustomerID=id).first_or_404()
        customer.Name = request.form['name']
        customer.Email = request.form['email']
        customer.Phone = request.form['phone']
        customer.CustomerType = request.form['type']
        db.session.commit()
        flash('Customer updated successfully!', 'success')
    except Exception as e:
        flash(f'Error updating customer: {e}', 'error')
    return redirect(url_for('customers.view_customers'))


# Delete customer route
@bp.route('/delete_customer/<int:id>')
def delete_customer(id):
    try:
        customer = Customer.query.filter_by(CustomerID=id).first_or_404()
        db.session.delete(customer)
        db.session.commit()
        flash('Customer deleted successfully!', 'warning')
    except Exception as e:
        flash(f'Error deleting customer: {e}', 'error')
    return redirect(url_for('customers.view_customers'))
