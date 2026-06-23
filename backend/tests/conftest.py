import os
from datetime import timedelta
import pytest
from flask import Flask
from flask.testing import FlaskClient
from app import create_app, db as _db
from app.models.user import User
from app.config import Config as BaseConfig


class TestConfig(BaseConfig):
    TESTING = True
    WTF_CSRF_ENABLED = False
    RATELIMIT_ENABLED = False
    SQLALCHEMY_DATABASE_URI = 'sqlite:///C:\\Users\\kelve\\AppData\\Local\\Temp\\opencode\\pytest.db'
    SQLALCHEMY_TRACK_MODIFICATIONS = False
    GROQ_API_KEY = 'test-skip'
    JWT_ACCESS_TOKEN_EXPIRES = timedelta(days=7)


@pytest.fixture(scope='session')
def app() -> Flask:
    app = create_app(config_class=TestConfig)
    with app.app_context():
        _db.drop_all()
        _db.create_all()
    yield app


@pytest.fixture(scope='function')
def client(app: Flask) -> FlaskClient:
    with app.test_client() as c:
        yield c


@pytest.fixture(scope='function')
def db(app: Flask):
    with app.app_context():
        for table in reversed(_db.metadata.sorted_tables):
            _db.session.execute(table.delete())
        _db.session.commit()
        yield _db


@pytest.fixture(scope='function')
def user(db) -> User:
    from app.services.auth_service import AuthService
    return AuthService.register('testuser', 'test@example.com', 'Abc123')


@pytest.fixture(scope='function')
def auth_headers(client, user) -> dict:
    resp = client.post('/api/auth/login', json={
        'username': 'testuser', 'password': 'Abc123',
    })
    data = resp.get_json()
    token = data.get('token') if data else None
    return {'Authorization': f'Bearer {token}', 'Content-Type': 'application/json'}


@pytest.fixture(scope='function')
def mock_llm(monkeypatch):
    import app.services.llm_service as llm_mod

    def fake_chat(message, history, level):
        return f'Resposta simulada para: {message}'

    def fake_generate_exercise(topic, level):
        return f'Exerc\u00edcio sobre: {topic}'

    def fake_correct_exercise(exercise, answer, level):
        return f'Corre\u00e7\u00e3o para: {answer}'

    def fake_translate(text, direction, level):
        return {'translation': f'Tradu\u00e7\u00e3o de: {text}', 'direction': 'Portugu\u00eas \u2192 Espanhol'}

    def fake_dictionary(word, context):
        return {'entry': f'Defini\u00e7\u00e3o de: {word}', 'word': word}

    monkeypatch.setattr(llm_mod.LLMService, 'chat', staticmethod(fake_chat))
    monkeypatch.setattr(llm_mod.LLMService, 'generate_exercise', staticmethod(fake_generate_exercise))
    monkeypatch.setattr(llm_mod.LLMService, 'correct_exercise', staticmethod(fake_correct_exercise))
    monkeypatch.setattr(llm_mod.LLMService, 'translate', staticmethod(fake_translate))
    monkeypatch.setattr(llm_mod.LLMService, 'dictionary', staticmethod(fake_dictionary))
    yield
