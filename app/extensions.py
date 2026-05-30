from flask_sqlalchemy import SQLAlchemy
from flask_migrate import Migrate


# """ keep track of database data tables, constraints(old way)"""
# metadata=Metadata()
# db = SQLAlchemy(metadata=metadata)

db = SQLAlchemy()
migrate = Migrate()