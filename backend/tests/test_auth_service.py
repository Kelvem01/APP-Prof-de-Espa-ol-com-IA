import pytest
from app.services.auth_service import AuthService


class TestAuthService:
    """Unit tests for AuthService methods."""

    def test_validate_username_valid(self):
        AuthService._validate_username('valid_user')
        AuthService._validate_username('abc')
        AuthService._validate_username('user123')

    def test_validate_username_too_short(self):
        with pytest.raises(ValueError, match='pelo menos 3 caracteres'):
            AuthService._validate_username('ab')

    def test_validate_username_invalid_chars(self):
        with pytest.raises(ValueError, match='apenas letras'):
            AuthService._validate_username('user name')
        with pytest.raises(ValueError, match='apenas letras'):
            AuthService._validate_username('user@name')
        with pytest.raises(ValueError, match='apenas letras'):
            AuthService._validate_username('usuário')

    def test_validate_password_valid(self):
        AuthService._validate_password('Abc123')
        AuthService._validate_password('Password1')
        AuthService._validate_password('a1b2c3d4')

    def test_validate_password_too_short(self):
        with pytest.raises(ValueError, match='pelo menos 6 caracteres'):
            AuthService._validate_password('Ab1')

    def test_validate_password_no_letter(self):
        with pytest.raises(ValueError, match='pelo menos uma letra'):
            AuthService._validate_password('123456')

    def test_validate_password_no_number(self):
        with pytest.raises(ValueError, match='pelo menos um n\u00famero'):
            AuthService._validate_password('abcdef')

    def test_register_success(self, db):
        user = AuthService.register('newuser', 'new@test.com', 'Pass123')
        assert user.username == 'newuser'
        assert user.email == 'new@test.com'
        assert user.level == 'iniciante'
        assert user.id is not None
        assert user.check_password('Pass123')

    def test_register_duplicate_username(self, db):
        AuthService.register('dupuser', 'a@test.com', 'Pass123')
        with pytest.raises(ValueError, match='j\u00e1 est\u00e1 em uso'):
            AuthService.register('dupuser', 'b@test.com', 'Pass123')

    def test_register_duplicate_email(self, db):
        AuthService.register('user1', 'dup@test.com', 'Pass123')
        with pytest.raises(ValueError, match='j\u00e1 est\u00e1 cadastrado'):
            AuthService.register('user2', 'dup@test.com', 'Pass123')

    def test_register_invalid_email(self, db):
        with pytest.raises(ValueError, match='Email inv\u00e1lido'):
            AuthService.register('user3', 'notanemail', 'Pass123')

    def test_login_success_by_username(self, db):
        AuthService.register('loginuser', 'login@test.com', 'Pass123')
        user = AuthService.login('loginuser', 'Pass123')
        assert user.username == 'loginuser'

    def test_login_success_by_email(self, db):
        AuthService.register('loginuser2', 'login2@test.com', 'Pass123')
        user = AuthService.login('login2@test.com', 'Pass123')
        assert user.username == 'loginuser2'

    def test_login_wrong_password(self, db):
        AuthService.register('loginuser3', 'login3@test.com', 'Pass123')
        with pytest.raises(ValueError, match='inv\u00e1lidos'):
            AuthService.login('loginuser3', 'WrongPass1')

    def test_login_nonexistent_user(self, db):
        with pytest.raises(ValueError, match='inv\u00e1lidos'):
            AuthService.login('ghost', 'Pass123')

    def test_login_token(self, db):
        user = AuthService.register('tokenuser', 'token@test.com', 'Pass123')
        token = AuthService.login_token(user)
        assert isinstance(token, str)
        assert len(token) > 20

    def test_login_token_from_login(self, db):
        AuthService.register('tokenuser2', 'token2@test.com', 'Pass123')
        user = AuthService.login('tokenuser2', 'Pass123')
        token = AuthService.login_token(user)
        assert isinstance(token, str)
        assert len(token) > 20
