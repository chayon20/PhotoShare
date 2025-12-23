from flask_sqlalchemy import SQLAlchemy
from flask_login import UserMixin

db = SQLAlchemy()

class User(UserMixin, db.Model):
    __tablename__ = 'users'
    id = db.Column(db.Integer, primary_key=True)
    username = db.Column(db.String(50), unique=True, nullable=False)
    email = db.Column(db.String(120), unique=True, nullable=False)
    password = db.Column(db.String(200), nullable=False)
    faces = db.relationship('Face', backref='owner', lazy=True)

class Face(db.Model):
    __tablename__ = 'faces'
    id = db.Column(db.Integer, primary_key=True)
    person_name = db.Column(db.String(50), nullable=False)
    image_path = db.Column(db.String(200), nullable=False)
    encoding = db.Column(db.PickleType, nullable=False)  # store face embeddings
    user_id = db.Column(db.Integer, db.ForeignKey('users.id'), nullable=False)
