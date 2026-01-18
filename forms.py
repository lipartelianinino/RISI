from flask_wtf import FlaskForm
from flask_wtf.file import FileAllowed, FileRequired
from wtforms import StringField, PasswordField, DateField, SubmitField, FileField
from wtforms.validators import DataRequired, Length, EqualTo, Optional

from ext import db


class SignInForm(FlaskForm):
    username = StringField("Enter Username", validators=[DataRequired()])
    password = PasswordField("Enter Password", validators=[DataRequired(), Length(min=8)])
    repeat_password = PasswordField("Repeat Password",validators=[DataRequired(), EqualTo("password")])


    submit = SubmitField("Sign In")

class LoginForm(FlaskForm):
    username = StringField("Enter Username")
    password = PasswordField("Enter Password")

    Login = SubmitField("Log In")

class RestaurantForm(FlaskForm):
    name = StringField("Enter Name", validators=[DataRequired()])
    address = StringField("Enter Address", validators=[DataRequired()])
    img = FileField(
        "Choose an Image",
        validators=[FileRequired(), FileAllowed(["jpg", "png", "jpeg"])]
    )
    submit = SubmitField("Submit")

class CommentForm(FlaskForm):
    comment = StringField("Enter Comment", validators=[Optional()])

    submit = SubmitField("Submit")

