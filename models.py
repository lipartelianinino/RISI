from ext import db, login_manager
from werkzeug.security import generate_password_hash, check_password_hash

from flask_login import UserMixin

class User(db.Model, UserMixin):
   __tablename__ = 'users'
   id = db.Column(db.Integer, primary_key=True)
   username = db.Column(db.String, nullable=False)
   password = db.Column(db.String, nullable=False)
   role = db.Column(db.String)

   def __init__(self, username, password, role="Guest"):
       self.username = username
       self.password = generate_password_hash(password)
       self.role = role

   def check_password(self, password):
       return check_password_hash(self.password, password)


class Restaurant(db.Model):

    __tablename__ = 'restaurant'

    id = db.Column(db.Integer, primary_key=True)
    name = db.Column(db.String, nullable=False)
    address = db.Column(db.String, nullable=False)
    img = db.Column(db.String, nullable=False, default='default.jpg')


class Comment(db.Model):
    __tablename__ = "comments"

    id = db.Column(db.Integer, primary_key=True)
    text = db.Column(db.String(500), nullable=False)
    restaurant_id = db.Column(db.Integer, db.ForeignKey("restaurant.id"),nullable=False)

@login_manager.user_loader
def load_user(user_id):
    return User.query.get(int(user_id))
