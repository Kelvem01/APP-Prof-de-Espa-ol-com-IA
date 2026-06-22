import pytest


class TestAuthAPI:
    """Integration tests for authentication API endpoints."""

    def test_register_success(self, client, db):
        resp = client.post('/api/auth/register', json={
            'username': 'newapi', 'email': 'newapi@test.com',
            'password': 'Abc123', 'confirm_password': 'Abc123',
        })
        assert resp.status_code == 201
        data = resp.get_json()
        assert data['user']['username'] == 'newapi'
        assert 'token' in data

    def test_register_missing_fields(self, client, db):
        resp = client.post('/api/auth/register', json={})
        assert resp.status_code == 400

    def test_register_password_mismatch(self, client, db):
        resp = client.post('/api/auth/register', json={
            'username': 'a', 'email': 'a@b.com',
            'password': 'Abc123', 'confirm_password': 'Xyz789',
        })
        assert resp.status_code == 400

    def test_register_duplicate(self, client, db):
        client.post('/api/auth/register', json={
            'username': 'dupapi', 'email': 'dupapi@test.com',
            'password': 'Abc123', 'confirm_password': 'Abc123',
        })
        resp = client.post('/api/auth/register', json={
            'username': 'dupapi', 'email': 'other@test.com',
            'password': 'Abc123', 'confirm_password': 'Abc123',
        })
        assert resp.status_code == 409

    def test_login_success(self, client, db):
        client.post('/api/auth/register', json={
            'username': 'logintest', 'email': 'login@test.com',
            'password': 'Abc123', 'confirm_password': 'Abc123',
        })
        resp = client.post('/api/auth/login', json={
            'username': 'logintest', 'password': 'Abc123',
        })
        assert resp.status_code == 200
        data = resp.get_json()
        assert data['user']['username'] == 'logintest'
        assert 'token' in data

    def test_login_wrong_password(self, client, db):
        client.post('/api/auth/register', json={
            'username': 'loginfail', 'email': 'loginfail@test.com',
            'password': 'Abc123', 'confirm_password': 'Abc123',
        })
        resp = client.post('/api/auth/login', json={
            'username': 'loginfail', 'password': 'WrongPass1',
        })
        assert resp.status_code == 401

    def test_login_missing_fields(self, client, db):
        resp = client.post('/api/auth/login', json={})
        assert resp.status_code == 400

    def test_me_authenticated(self, client, db):
        client.post('/api/auth/register', json={
            'username': 'metest', 'email': 'me@test.com',
            'password': 'Abc123', 'confirm_password': 'Abc123',
        })
        login_resp = client.post('/api/auth/login', json={
            'username': 'metest', 'password': 'Abc123',
        })
        token = login_resp.get_json()['token']
        resp = client.get('/api/auth/me', headers={
            'Authorization': f'Bearer {token}',
            'Accept': 'application/json',
        })
        assert resp.status_code == 200
        assert resp.get_json()['user']['username'] == 'metest'

    def test_me_unauthenticated(self, client, db):
        resp = client.get('/api/auth/me', headers={'Accept': 'application/json'})
        assert resp.status_code == 401

    def test_logout(self, client, db):
        client.post('/api/auth/register', json={
            'username': 'logouttest', 'email': 'logout@test.com',
            'password': 'Abc123', 'confirm_password': 'Abc123',
        })
        client.post('/api/auth/login', json={
            'username': 'logouttest', 'password': 'Abc123',
        })
        resp = client.post('/api/auth/logout', headers={'Accept': 'application/json'})
        assert resp.status_code == 200

    def test_session_auth_flow(self, client, db):
        """Register → login → access protected route (all via session cookies)."""
        client.post('/api/auth/register', json={
            'username': 'sessiontest', 'email': 'session@test.com',
            'password': 'Abc123', 'confirm_password': 'Abc123',
        })
        client.post('/api/auth/login', json={
            'username': 'sessiontest', 'password': 'Abc123',
        })
        resp = client.get('/api/auth/me', headers={'Accept': 'application/json'})
        assert resp.status_code == 200

    def test_login_returns_token(self, client, db):
        client.post('/api/auth/register', json={
            'username': 'tokencheck', 'email': 'tokencheck@test.com',
            'password': 'Abc123', 'confirm_password': 'Abc123',
        })
        resp = client.post('/api/auth/login', json={
            'username': 'tokencheck', 'password': 'Abc123',
        })
        data = resp.get_json()
        assert 'token' in data
        assert len(data['token']) > 20
