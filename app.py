# import re
# from flask import Flask, render_template, request, redirect, session, url_for, flash
# from flask_sqlalchemy import SQLAlchemy
# from dotenv import load_dotenv
# from flask_migrate import Migrate
# from werkzeug.security import generate_password_hash, check_password_hash

# load_dotenv()

# from config import Config


# app=Flask(__name__)

# """ will take all the configuration in class Config and pass to app.config/
#     Load all configuration settings from the Config class into my Flask app.
# """
# app.config.from_object(Config)

# db=SQLAlchemy(app)
# migrate=Migrate(app, db)

# class User(db.Model):
#     id=db.Column(db.Integer, primary_key= True)
#     name=db.Column(db.String(100), nullable= False)
#     email= db.Column(db.String(150), nullable= False, unique=True)
#     password=db.Column(db.String(200), nullable= False, server_default='default_password')

#     def set_password(self, value):
#         self.password=generate_password_hash(value)
#     def check_password(self, password):
#         return check_password_hash(self.password, password)

# class Item(db.Model):
#     id=db.Column(db.Integer, primary_key= True)
#     name=db.Column(db.String(30), nullable= False, unique= True)
#     price=db.Column(db.Numeric(), nullable=False)
#     barcode=db.Column(db.String(length=12), nullable= False, unique= True)
#     description=db.Column(db.String(length=1024), nullable=False, unique=True)

#     def __repr__(self):
#         return f'item={self.name}'



# @app.route('/')
# def start():
#     return render_template('home.html')

# @app.route('/login', methods=['GET', 'POST'])
# def login():
#     if request.method == 'POST':
#         password= request.form.get('password')
#         email= request.form.get('email')

#         if not email or not password:
#             flash('Fields cant be empty', 'error')
#             return redirect(url_for('login'))

#         if len(password) < 4:
#             flash('Password must be at least 5 characters long.', 'error')
#             return redirect(url_for('login'))

#         email_regex=r'^[a-zA-Z0-9._%+-]+@[a-zA-Z0-9.-]+\.[a-zA-Z]{2,}$'
#         if not re.match(email_regex, email):
#             flash('Invalid email', 'error')
#             return redirect(url_for('login'))

#         user= User.query.filter_by(email=email).first()

#         if user and user.check_password(password):
#             session['user_id']= user.id
#             flash('Login successful', 'success')
#             return redirect(url_for('dashboard'))
#         else:
#             flash('Invalid Credentials', 'error')
#             return redirect(url_for('login'))

        
#     return render_template('index.html', title='login')

# @app.route('/signup', methods=['GET', 'POST'])
# def register():
#     if request.method == 'POST':
#         name= request.form.get('name')
#         email= request.form.get('email')
#         password=request.form.get('password')

#         if not name or not email or not password:
#             flash('Fileds cant be empty', 'error')
#             return redirect(url_for('register'))

#         if len(password) < 4:
#             flash('Password must be at least 5 characters long.', 'error')
#             return redirect(url_for('register'))
#         if len(name) < 3:
#             flash('username must be at least 4 characters long.', 'error')
#             return redirect(url_for('register'))

#         email_regex=r'^[a-zA-Z0-9._%+-]+@[a-zA-Z0-9.-]+\.[a-zA-Z]{2,}$'
#         if not re.match(email_regex, email):
#             flash('Invalid email', 'error')
#             return redirect(url_for('register'))

        
#         user=User.query.filter_by(email=email).first()

#         if user:
#             flash("Email already registered.", 'error')
#             return redirect(url_for('register'))

#         user=User(name=name, email=email)
#         user.set_password(password)

#         db.session.add(user)
#         db.session.commit()

#         flash('Account created! Please log in.', 'success')
#         return redirect(url_for('login')) 

#     return render_template('signin.html')

# @app.route('/dashboard')
# def dashboard():
#     if 'user_id' not in session:
#         flash('Please Login First!', 'error')
#         return redirect(url_for('login'))
    
#     items=Item.query.all()
    
#     user_id=session.get('user_id')
#     user=User.query.get(user_id)
#     return render_template('dashboard.html', name=user.name, items=items)


# if __name__== '__main__':
#     # with app.app_context():
#     #     db.create_all()

#     #     if not User.query.first():
#     #         new_user=User(name="Eugene", email="eugenekuria44@gmail.com")
#     #         db.session.add(new_user)
#     #         db.session.commit()
#     app.run()

from app import create_app
from dotenv import load_dotenv

load_dotenv()

app=create_app()

if __name__ == '__main__':
    app.run()