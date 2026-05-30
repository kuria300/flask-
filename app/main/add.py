from flask import Blueprint, session, url_for, flash, redirect, render_template


addform_bp=Blueprint('add', __name__)

@addform_bp.route('/add-form', methods=['GET', 'POST'])
def add_form():

    return render_template('add.html')
