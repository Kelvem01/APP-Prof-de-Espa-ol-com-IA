import re
from app import db
from app.models.user import User
from app.utils.jwt import create_jwt


class AuthService:

    @staticmethod
    def _validate_username(username: str) -> None:
        if len(username) < 3:
            raise ValueError('Nome de usuário deve ter pelo menos 3 caracteres.')
        if not re.match(r'^[a-zA-Z0-9_]+$', username):
            raise ValueError('Nome de usuário deve conter apenas letras, números e underscore.')

    @staticmethod
    def _validate_password(password: str) -> None:
        if len(password) < 6:
            raise ValueError('A senha deve ter pelo menos 6 caracteres.')
        if not re.search(r'[A-Za-z]', password):
            raise ValueError('A senha deve conter pelo menos uma letra.')
        if not re.search(r'[0-9]', password):
            raise ValueError('A senha deve conter pelo menos um número.')

    @staticmethod
    def register(username: str, email: str, password: str) -> User:
        if not re.match(r'^[^@]+@[^@]+\.[^@]+$', email):
            raise ValueError('Email inválido.')

        AuthService._validate_username(username)
        AuthService._validate_password(password)

        if User.query.filter_by(username=username).first():
            raise ValueError('Nome de usuário já está em uso.')
        if User.query.filter_by(email=email).first():
            raise ValueError('Email já está cadastrado.')

        user = User(username=username, email=email)
        user.set_password(password)
        db.session.add(user)
        db.session.commit()
        return user

    @staticmethod
    def login(identifier: str, password: str) -> User:
        user = User.query.filter(
            (User.username == identifier) | (User.email == identifier)
        ).first()

        if not user or not user.check_password(password):
            raise ValueError('Usuário ou senha inválidos.')

        return user

    @staticmethod
    def login_token(user: User) -> str:
        return create_jwt(user.id)
