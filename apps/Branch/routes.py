from apps.Branch.models import Branch
from flask import render_template, request, redirect, url_for, flash
from apps.Branch import bp
from apps import db

from sqlalchemy import text

@bp.route('/branches')
def view_branches():
    try:
        results = db.session.execute(text("SELECT BranchID, BranchName FROM Branch"))
        branches = results.fetchall()
        return render_template('dyn_dt/Branch.html', branches=branches)
    except Exception as e:
        print(f"Error: {e}")
        return f"Error loading branches: {e}"

@bp.route('/add_branch', methods=['GET', 'POST'])
def add_branch():
    if request.method == 'POST':
        new_branch = Branch(
            BranchName=request.form['branch_name'],
            City=request.form['city']
        )
        db.session.add(new_branch)
        db.session.commit()
        flash('Branch added successfully!', 'success')
        return redirect(url_for('branch.view_branches'))
    return render_template('dyn_dt/addBranch.html', segment='branch')

@bp.route('/edit_branch/<int:id>', methods=['POST'])
def edit_branch(id):
    if request.method == 'POST':
        branch = Branch.query.get_or_404(id)
        branch.BranchName = request.form['branch_name']
        branch.City = request.form['city']
        branch.Address = request.form['address']
        branch.PhoneNumber = request.form['phone']
        branch.OperatingHours = request.form['hours']
        db.session.commit()
        flash('Branch updated successfully!', 'success')
        return redirect(url_for('branch.view_branches'))
    else:
        branch = Branch.query.get_or_404(id)
        # render edit form if you want a separate page
        return render_template('dyn_dt/editBranch.html', branch=branch)


@bp.route('/delete_branch/<int:id>')
def delete_branch(id):
    branch = Branch.query.get_or_404(id)
    db.session.delete(branch)
    db.session.commit()
    flash('Branch deleted.', 'warning')
    return redirect(url_for('branch.view_branches'))
