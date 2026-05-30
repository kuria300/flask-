import re
from flask import Blueprint, flash, request, redirect, url_for, render_template, session
from app.models.user import User
from werkzeug.security import generate_password_hash, check_password_hash
from app.extensions import db

authenticate_bp=Blueprint('authenticate', __name__, url_prefix='/auth')


@authenticate_bp.route('/login', methods=['GET', 'POST'])
def login():
    if request.method == 'POST':
        password= request.form.get('password')
        email= request.form.get('email')

        if not email or not password:
            flash('Fields cant be empty', 'error')
            return redirect(url_for('authenticate.login'))

        if len(password) < 4:
            flash('Password must be at least 5 characters long.', 'error')
            return redirect(url_for('authenticate.login'))

        email_regex=r'^[a-zA-Z0-9._%+-]+@[a-zA-Z0-9.-]+\.[a-zA-Z]{2,}$'
        if not re.match(email_regex, email):
            flash('Invalid email', 'error')
            return redirect(url_for('authenticate.login'))

        user= User.query.filter_by(email=email).first()

        if user and user.check_password(password):
            session['user_id']= user.id
            flash('Login successful', 'success')
            return redirect(url_for('dashboard.dashboard'))
        else:
            flash('Invalid Credentials', 'error')
            return redirect(url_for('authenticate.login'))

        
    return render_template('index.html', title='login')

@authenticate_bp.route('/signup', methods=['GET', 'POST'])
def register():
    if request.method == 'POST':
        name= request.form.get('name')
        email= request.form.get('email')
        password=request.form.get('password')

        if not name or not email or not password:
            flash('Fields cant be empty', 'error')
            return redirect(url_for('authenticate.register'))

        if len(password) < 4:
            flash('Password must be at least 5 characters long.', 'error')
            return redirect(url_for('authenticate.register'))
        if len(name) < 3:
            flash('username must be at least 3 characters long.', 'error')
            return redirect(url_for('authenticate.register'))

        email_regex=r'^[a-zA-Z0-9._%+-]+@[a-zA-Z0-9.-]+\.[a-zA-Z]{2,}$'
        if not re.match(email_regex, email):
            flash('Invalid email', 'error')
            return redirect(url_for('authenticate.register'))

        
        user=User.query.filter_by(email=email).first()

        if user:
            flash("Email already registered.", 'error')
            return redirect(url_for('authenticate.register'))

        user=User(name=name, email=email)
        user.set_password(password)

        db.session.add(user)
        db.session.commit()

        flash('Account created! Please log in.', 'success')
        return redirect(url_for('authenticate.login')) 

    return render_template('signin.html')