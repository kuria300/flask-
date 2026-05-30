from flask import render_template, Blueprint

home_bp=Blueprint('home',__name__, url_prefix='/')

@home_bp.route('/')
def start():
    return render_template('home.html')