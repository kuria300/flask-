import os

class Config:
    DEBUG=True
    """ sensitive database information"""
    SQLALCHEMY_DATABASE_URI= os.getenv('DATABASE_URI')

    SQLALCHEMY_TRACK_MODIFICATIONS = False
    SECRET_KEY = os.getenv('SECRET_KEY')

class TestingConfig(Config):
    TESTING= True

class DevConfig(Config):
    DEBUG= True
