# apps/staff/__init__.py
from flask import Blueprint
from apps import db

bp = Blueprint('staff', __name__, template_folder='templates')


from flask import render_template, request, redirect, url_for, flash
from apps import db
from apps.staff import bp
from apps.staff.models import Staff

@bp.route('/staff')
def view_staff():
    staff_list = Staff.query.all()
    return render_template('dyn_dt/staff.html', staff_list=staff_list, segment='staff')

@bp.route('/add_staff', methods=['GET', 'POST'])
def add_staff():
    if request.method == 'POST':
        new_staff = Staff(
            Name=request.form['name'],
            Position=request.form['position'],
            BranchID=request.form['branch_id']
        )
        db.session.add(new_staff)
        db.session.commit()
        flash('Staff added successfully!', 'success')
        return redirect(url_for('staff.view_staff'))
    return render_template('dyn_dt/add_staff.html', segment='staff')

@bp.route('/edit_staff/<int:id>', methods=['POST'])
def edit_staff(id):
    staff = Staff.query.get_or_404(id)
    staff.Name = request.form['name']
    staff.Position = request.form['position']
    staff.BranchID = request.form['branch_id']
    db.session.commit()
    flash('Staff updated successfully!', 'success')
    return redirect(url_for('staff.view_staff'))

@bp.route('/delete_staff/<int:id>')
def delete_staff(id):
    staff = Staff.query.get_or_404(id)
    db.session.delete(staff)
    db.session.commit()
    flash('Staff deleted.', 'warning')
    return redirect(url_for('staff.view_staff'))
