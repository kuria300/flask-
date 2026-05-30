from flask import Blueprint, session, url_for, flash, redirect


logout_bp=Blueprint('logout', __name__)

@logout_bp.route('/logout')
def logout():
    session.clear()
    flash('Logout successful', 'success')
    return redirect(url_for('authenticate.login'))