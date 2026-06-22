import pytest


@pytest.mark.usefixtures('mock_llm')
class TestAPIEndpoints:
    """Integration tests for API endpoints with mocked LLM."""

    def test_health(self, client, db):
        resp = client.get('/api/health')
        assert resp.status_code == 200
        assert resp.get_json()['status'] == 'ok'

    def test_chat_success(self, client, auth_headers, db):
        resp = client.post('/api/chat', json={'message': 'Hola'}, headers=auth_headers)
        assert resp.status_code == 200
        assert 'Resposta simulada' in resp.get_json()['reply']

    def test_chat_missing_message(self, client, auth_headers, db):
        resp = client.post('/api/chat', json={}, headers=auth_headers)
        assert resp.status_code == 400

    def test_chat_long_message(self, client, auth_headers, db):
        resp = client.post('/api/chat', json={'message': 'A' * 3000}, headers=auth_headers)
        assert resp.status_code == 400

    def test_chat_with_history(self, client, auth_headers, db):
        resp = client.post('/api/chat', json={
            'message': 'Hola',
            'history': [{'role': 'user', 'content': 'Hello'}, {'role': 'assistant', 'content': 'Hi'}],
        }, headers=auth_headers)
        assert resp.status_code == 200

    def test_chat_with_level_override(self, client, auth_headers, db):
        resp = client.post('/api/chat', json={
            'message': 'Hola', 'level': 'avancado',
        }, headers=auth_headers)
        assert resp.status_code == 200

    def test_exercise_success(self, client, auth_headers, db):
        resp = client.post('/api/exercise', json={'topic': 'presente'},
                           headers=auth_headers)
        assert resp.status_code == 200
        assert 'Exerc' in resp.get_json()['exercise']

    def test_exercise_missing_topic(self, client, auth_headers, db):
        resp = client.post('/api/exercise', json={}, headers=auth_headers)
        assert resp.status_code == 400

    def test_exercise_long_topic(self, client, auth_headers, db):
        resp = client.post('/api/exercise', json={'topic': 'T' * 300},
                           headers=auth_headers)
        assert resp.status_code == 400

    def test_correct_success(self, client, auth_headers, db):
        resp = client.post('/api/correct', json={
            'exercise': 'Conjugue hablar', 'answers': 'yo hablo',
        }, headers=auth_headers)
        assert resp.status_code == 200
        assert 'Corre' in resp.get_json()['correction']

    def test_correct_missing_fields(self, client, auth_headers, db):
        resp = client.post('/api/correct', json={}, headers=auth_headers)
        assert resp.status_code == 400

    def test_correct_long_content(self, client, auth_headers, db):
        resp = client.post('/api/correct', json={
            'exercise': 'X', 'answers': 'Y' * 6000,
        }, headers=auth_headers)
        assert resp.status_code == 400

    def test_translate_pt_to_es(self, client, auth_headers, db):
        resp = client.post('/api/translate', json={
            'text': 'Obrigado', 'direction': 'pt_to_es',
        }, headers=auth_headers)
        assert resp.status_code == 200
        assert resp.get_json()['translation']

    def test_translate_es_to_pt(self, client, auth_headers, db):
        resp = client.post('/api/translate', json={
            'text': 'Gracias', 'direction': 'es_to_pt',
        }, headers=auth_headers)
        assert resp.status_code == 200

    def test_translate_missing_text(self, client, auth_headers, db):
        resp = client.post('/api/translate', json={}, headers=auth_headers)
        assert resp.status_code == 400

    def test_translate_invalid_direction(self, client, auth_headers, db):
        resp = client.post('/api/translate', json={
            'text': 'Hola', 'direction': 'invalid',
        }, headers=auth_headers)
        assert resp.status_code == 400

    def test_dictionary_success(self, client, auth_headers, db):
        resp = client.post('/api/dictionary', json={'word': 'gracias'},
                           headers=auth_headers)
        assert resp.status_code == 200
        assert resp.get_json()['entry']

    def test_dictionary_missing_word(self, client, auth_headers, db):
        resp = client.post('/api/dictionary', json={}, headers=auth_headers)
        assert resp.status_code == 400

    def test_dictionary_long_word(self, client, auth_headers, db):
        resp = client.post('/api/dictionary', json={'word': 'W' * 200},
                           headers=auth_headers)
        assert resp.status_code == 400

    def test_update_level_success(self, client, auth_headers, db):
        resp = client.put('/api/user/level', json={'level': 'intermediario'},
                          headers=auth_headers)
        assert resp.status_code == 200
        assert resp.get_json()['user']['level'] == 'intermediario'

    def test_update_level_invalid(self, client, auth_headers, db):
        resp = client.put('/api/user/level', json={'level': 'invalid'},
                          headers=auth_headers)
        assert resp.status_code == 400

    def test_endpoint_without_auth(self, client, db):
        resp = client.post('/api/chat', json={'message': 'Hola'},
                           headers={'Accept': 'application/json'})
        assert resp.status_code == 401
