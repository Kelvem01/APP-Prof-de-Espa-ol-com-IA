import pytest


class TestWebRoutes:
    """Tests for HTML web route rendering."""

    def test_dashboard_redirect_when_logged_out(self, client, db):
        resp = client.get('/dashboard')
        assert resp.status_code in (200, 302)
        if resp.status_code == 302:
            assert '/auth/login' in resp.location

    def test_login_page(self, client, db):
        resp = client.get('/auth/login')
        assert resp.status_code == 200
        html = resp.data.decode()
        assert 'Profesora Luna' in html
        assert 'Entrar' in html

    def test_register_page(self, client, db):
        resp = client.get('/auth/register')
        assert resp.status_code == 200
        html = resp.data.decode()
        assert 'Profesora Luna' in html
        assert 'Criar Conta' in html

    def test_404_page(self, client, db):
        resp = client.get('/pagina-inexistente')
        assert resp.status_code == 404
        html = resp.data.decode()
        assert 'P\u00e1gina n\u00e3o encontrada' in html

    def test_authenticated_pages_render(self, client, db):
        """Login via web form then access protected pages."""
        client.post('/auth/register', data={
            'username': 'webuser', 'email': 'web@test.com',
            'password': 'Abc123', 'confirm_password': 'Abc123',
        }, follow_redirects=True)
        client.post('/auth/login', data={
            'username': 'webuser', 'password': 'Abc123',
        }, follow_redirects=True)

        pages = ['/dashboard', '/chat/', '/exercise/', '/translate/', '/dictionary/', '/profile/']
        for url in pages:
            resp = client.get(url, follow_redirects=True)
            assert resp.status_code == 200, f'{url} returned {resp.status_code}'
            assert 'Profesora Luna' in resp.data.decode()
            assert 'main-content' in resp.data.decode()

    def test_health_page(self, client, db):
        resp = client.get('/health')
        assert resp.status_code == 200

    def test_static_css(self, client, db):
        resp = client.get('/static/css/style.css')
        assert resp.status_code == 200
        assert b'@keyframes' in resp.data
