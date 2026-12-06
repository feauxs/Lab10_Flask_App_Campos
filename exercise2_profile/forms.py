from flask_wtf import FlaskForm
from wtforms import StringField, PasswordField, SubmitField
from wtforms.validators import InputRequired, Email, Length
from flask_wtf.file import FileField, FileAllowed

class RegisterForm(FlaskForm):
    email = StringField('Email', validators=[InputRequired(), Email()])
    password = PasswordField('Password', validators=[InputRequired(), Length(min=4)])
    submit = SubmitField('Register')

class LoginForm(FlaskForm):
    email = StringField('Email', validators=[InputRequired(), Email()])
    password = PasswordField('Password', validators=[InputRequired()])
    submit = SubmitField('Login')

class ProfileForm(FlaskForm):
    display_name = StringField('Display Name', validators=[InputRequired(), Length(max=100)])
    image = FileField('Profile Picture', validators=[FileAllowed(['jpg', 'jpeg', 'png'], 'Only .jpg, .jpeg, .png allowed!')])
    submit = SubmitField('Save Profile')