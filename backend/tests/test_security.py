import pytest
from app.utils.jwt import create_jwt, decode_jwt
from app.utils.sanitize import sanitize_llm_output


class TestJWT:
    """Tests for JWT token creation and validation."""

    def test_create_and_decode(self, app):
        with app.app_context():
            token = create_jwt(42)
            user_id = decode_jwt(token)
            assert user_id == 42

    def test_decode_invalid_token(self, app):
        with app.app_context():
            assert decode_jwt('not.a.token') is None

    def test_decode_malformed(self, app):
        with app.app_context():
            assert decode_jwt('') is None
            assert decode_jwt('abc.def') is None


class TestSanitize:
    """Tests for LLM output sanitization."""

    def test_strips_script_tags(self):
        result = sanitize_llm_output('<script>alert("xss")</script>Hello')
        assert '<script>' not in result
        assert 'Hello' in result

    def test_strips_all_html(self):
        result = sanitize_llm_output('<b>bold</b><i>italic</i>')
        assert 'bold' in result
        assert 'italic' in result
        assert '<b>' not in result
        assert '<i>' not in result

    def test_removes_event_handlers(self):
        result = sanitize_llm_output('<img src=x onerror=alert(1)>texto')
        assert 'texto' in result

    def test_preserves_text(self):
        result = sanitize_llm_output('Texto normal sem HTML')
        assert result == 'Texto normal sem HTML'

    def test_empty_input(self):
        assert sanitize_llm_output('') == ''
        assert sanitize_llm_output(None) == ''

    def test_collapses_multiple_newlines(self):
        result = sanitize_llm_output('Line1\n\n\n\nLine2')
        assert 'Line1' in result
        assert 'Line2' in result
        assert '\n\n\n\n' not in result

    def test_anchor_tags_stripped(self):
        result = sanitize_llm_output('<a href="http://evil.com">click me</a>')
        assert 'click me' in result
        assert '<a' not in result


class TestSecurityHeaders:
    """Tests for security headers on responses."""

    def test_csp_header(self, client):
        resp = client.get('/api/health')
        assert 'Content-Security-Policy' in resp.headers

    def test_x_content_type_options(self, client):
        resp = client.get('/api/health')
        assert resp.headers.get('X-Content-Type-Options') == 'nosniff'

    def test_x_frame_options(self, client):
        resp = client.get('/api/health')
        assert resp.headers.get('X-Frame-Options') == 'DENY'

    def test_referrer_policy(self, client):
        resp = client.get('/api/health')
        assert 'Referrer-Policy' in resp.headers

    def test_permissions_policy(self, client):
        resp = client.get('/api/health')
        assert 'Permissions-Policy' in resp.headers

    def test_headers_on_web_page(self, client, db):
        resp = client.get('/dashboard')
        assert 'Content-Security-Policy' in resp.headers


class TestAuth:
    """Tests for authentication edge cases."""

    def test_weak_password_rejected(self, client, db):
        cases = [
            ('abcdef', 'no number'),
            ('123456', 'no letter'),
            ('ab', 'too short'),
        ]
        for pwd, label in cases:
            resp = client.post('/api/auth/register', json={
                'username': f'weak_{label}', 'email': f'{label}@test.com',
                'password': pwd, 'confirm_password': pwd,
            })
            assert resp.status_code in (400, 409), f'{label} should be rejected'

    def test_invalid_email_rejected(self, client, db):
        resp = client.post('/api/auth/register', json={
            'username': 'invalid_email', 'email': 'notanemail',
            'password': 'Abc123', 'confirm_password': 'Abc123',
        })
        assert resp.status_code == 409
