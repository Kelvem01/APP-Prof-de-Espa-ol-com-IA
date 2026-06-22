from flask_wtf import FlaskForm
from wtforms import StringField, PasswordField, BooleanField, SubmitField
from wtforms.validators import DataRequired, Length, Email, EqualTo, ValidationError
from app.models.user import User


class LoginForm(FlaskForm):
    username = StringField('Usuário ou Email', validators=[DataRequired()])
    password = PasswordField('Senha', validators=[DataRequired()])
    remember = BooleanField('Lembrar de mim')
    submit = SubmitField('Entrar')


class RegisterForm(FlaskForm):
    username = StringField('Nome de usuário', validators=[
        DataRequired(), Length(min=3, max=80)
    ])
    email = StringField('Email', validators=[DataRequired(), Email()])
    password = PasswordField('Senha', validators=[
        DataRequired(), Length(min=6, message='A senha deve ter pelo menos 6 caracteres.')
    ])
    confirm_password = PasswordField('Confirmar senha', validators=[
        DataRequired(), EqualTo('password', message='As senhas não conferem.')
    ])
    submit = SubmitField('Criar conta')

    def validate_username(self, username):
        if User.query.filter_by(username=username.data).first():
            raise ValidationError('Nome de usuário já está em uso.')

    def validate_email(self, email):
        if User.query.filter_by(email=email.data).first():
            raise ValidationError('Email já está cadastrado.')
