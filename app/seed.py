from app import create_app
from app.extensions import db
from app.models.item import Item # Import Item
from faker import Faker
import random

# Faker.seed(42) #generate same data everytime

fake=Faker()
app=create_app()



with app.app_context():
    db.session.query(Item).delete()
    items=[]

    for _ in range(20):
        """
        fake.name used for person name fake.word for productname
        fake.email
        fake.job title
        fake.sentence or paragraph (nb_words=10)-desc
        fake.ean(length=13)
        round(random.uniform(500,2000), 2) for float or fake.pydecimal()
        fake.phone_number().
        Location: fake.address(), fake.city(), fake.country(), 
        """
        
        item=Item(
            name=fake.word(),
            price=round(random.uniform(500, 2000), 2),
            barcode=fake.ean(length=8),
            description=fake.sentence(nb_words=3)

        )
        items.append(item)

    db.session.add_all(items)
    db.session.commit()
    