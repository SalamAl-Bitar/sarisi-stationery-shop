from flask import render_template, request, redirect, url_for, flash
from apps import db
from apps.manager import bp
from apps.manager.models import Manager

@bp.route('/managers')
def view_managers():
    managers = Manager.query.join(Manager.staff).all()
    return render_template('dyn_dt/manager.html', managers=managers, segment='manager')

@bp.route('/add_manager', methods=['GET', 'POST'])
def add_manager():
    if request.method == 'POST':
        manager_id = request.form['manager_id']
        start_date = request.form['start_date']
        end_date = request.form.get('end_date')  # optional

        new_manager = Manager(
            ManagerID=manager_id,
            StartDate=start_date,
            EndDate=end_date if end_date else None
        )
        db.session.add(new_manager)
        db.session.commit()
        flash('Manager added successfully!', 'success')
        return redirect(url_for('manager.view_managers'))

    return render_template('dyn_dt/add_manager.html', segment='manager')

@bp.route('/edit_manager/<int:id>', methods=['POST'])
def edit_manager(id):
    manager = Manager.query.get_or_404(id)
    manager.StartDate = request.form['start_date']
    manager.EndDate = request.form.get('end_date')
    db.session.commit()
    flash('Manager updated successfully!', 'success')
    return redirect(url_for('manager.view_managers'))

@bp.route('/delete_manager/<int:id>')
def delete_manager(id):
    manager = Manager.query.get_or_404(id)
    db.session.delete(manager)
    db.session.commit()
    flash('Manager deleted.', 'warning')
    return redirect(url_for('manager.view_managers'))
