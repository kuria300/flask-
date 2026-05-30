from flask import render_template, Blueprint, flash, session, redirect, url_for
from app.models.user import User
from app.models.item import Item

dashboard_bp=Blueprint('dashboard', __name__, url_prefix='/home')

@dashboard_bp.route('/dashboard')
def dashboard():
    user_id = session.get('user_id')
    if not user_id:
        flash('Please Login First!', 'error')
        return redirect(url_for('authenticate.login'))
    
    items=Item.query.all()
    
    user_id=session.get('user_id')
    user=User.query.get(user_id)
    print(user)
    return render_template('dashboard.html', items=items)