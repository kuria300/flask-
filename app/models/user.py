from app.extensions import db
from werkzeug.security import generate_password_hash, check_password_hash

class User(db.Model):
    id=db.Column(db.Integer, primary_key= True)
    name=db.Column(db.String(100), nullable= False)
    email= db.Column(db.String(150), nullable= False, unique=True)
    password=db.Column(db.String(200), nullable= False, server_default='default_password')

    def set_password(self, value):
        self.password=generate_password_hash(value)
    def check_password(self, password):
        return check_password_hash(self.password, password)

    def __repr__(self):
        return f'item={self.name}'
