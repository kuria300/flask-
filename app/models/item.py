from app.extensions import db

class Item(db.Model):
    #   __tablename__ = 'Books' you can add a tablename
    id=db.Column(db.Integer, primary_key= True)
    name=db.Column(db.String(30), nullable= False, unique= True)
    price=db.Column(db.Numeric(), nullable=False)
    barcode=db.Column(db.String(length=12), nullable= False, unique= True)
    description=db.Column(db.String(length=1024), nullable=False, unique=True)

    def __repr__(self):
        return f'item={self.name}'



#marshmallow new-way
# If you ever switch your schema to use load_instance = True (the SQLAlchemyAutoSchema way), 
# schema.load() will return the Exercise object itself, not a dictionary. 
# In that case, you wouldn't need .get() at all—you’d just do db.session.add(validated_data).