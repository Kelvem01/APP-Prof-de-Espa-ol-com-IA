from flask import Blueprint, jsonify, request
from flask_login import login_user, logout_user, current_user
from app import db, limiter
from app.services.auth_service import AuthService
from app.services.llm_service import LLMService
from app.models.user import User
from app.models.exercise_history import ExerciseHistory
from app.utils.jwt import decode_jwt
from app.utils.sanitize import sanitize_llm_output

bp = Blueprint('api', __name__, url_prefix='/api')


def _user_to_dict(user):
    return {
        'id': user.id,
        'username': user.username,
        'email': user.email,
        'level': user.level,
        'created_at': user.created_at.isoformat() if user.created_at else None,
    }


def _login_required(f):
    """Support JWT Bearer token or session auth."""
    from functools import wraps
    @wraps(f)
    def decorated(*args, **kwargs):
        if current_user.is_authenticated:
            return f(*args, **kwargs)
        auth = request.headers.get('Authorization', '')
        if auth.startswith('Bearer '):
            user_id = decode_jwt(auth[7:])
            if user_id is not None:
                user = User.query.get(user_id)
                if user:
                    login_user(user, remember=False)
                    return f(*args, **kwargs)
        return jsonify({'error': 'Autenticação necessária.'}), 401
    return decorated


# ─────────────────────────────────────────
# Rate limiting
# ─────────────────────────────────────────
_auth_limits = limiter.shared_limit('10/minute', scope='api_auth')
_llm_limits = limiter.shared_limit('15/minute', scope='api_llm')


# ─────────────────────────────────────────
# Health
# ─────────────────────────────────────────
@bp.route('/health')
def api_health():
    return jsonify({'status': 'ok', 'model': 'llama-3.3-70b-versatile'})


# ─────────────────────────────────────────
# Auth
# ─────────────────────────────────────────
@bp.route('/auth/register', methods=['POST'])
@_auth_limits
def api_register():
    data = request.get_json(silent=True) or request.form
    username = data.get('username', '').strip()
    email = data.get('email', '').strip()
    password = data.get('password', '')
    confirm = data.get('confirm_password') or data.get('confirm', '')

    if not username or not email or not password:
        return jsonify({'error': 'Campos obrigatórios: username, email, password.'}), 400
    if password != confirm:
        return jsonify({'error': 'As senhas não conferem.'}), 400

    try:
        user = AuthService.register(username, email, password)
        token = AuthService.login_token(user)
        login_user(user, remember=True)
        return jsonify({
            'message': 'Conta criada com sucesso.',
            'user': _user_to_dict(user),
            'token': token,
        }), 201
    except ValueError as e:
        return jsonify({'error': str(e)}), 409


@bp.route('/auth/login', methods=['POST'])
@_auth_limits
def api_login():
    data = request.get_json(silent=True) or request.form
    identifier = data.get('username', '').strip()
    password = data.get('password', '')

    if not identifier or not password:
        return jsonify({'error': 'Campos obrigatórios: username, password.'}), 400

    try:
        user = AuthService.login(identifier, password)
        token = AuthService.login_token(user)
        login_user(user, remember=True)
        return jsonify({
            'message': 'Login realizado.',
            'user': _user_to_dict(user),
            'token': token,
        })
    except ValueError as e:
        return jsonify({'error': str(e)}), 401


@bp.route('/auth/me')
@_login_required
def api_me():
    return jsonify({'user': _user_to_dict(current_user)})


@bp.route('/auth/logout', methods=['POST'])
@_login_required
def api_logout():
    logout_user()
    return jsonify({'message': 'Logout realizado.'})


# ─────────────────────────────────────────
# Chat
# ─────────────────────────────────────────
@bp.route('/chat', methods=['POST'])
@_login_required
@_llm_limits
def api_chat():
    data = request.get_json(silent=True) or request.form
    message = data.get('message', '').strip()
    history = data.get('history', [])
    level = data.get('level', current_user.level)

    if not message:
        return jsonify({'error': 'Campo obrigatório: message.'}), 400
    if len(message) > 2000:
        return jsonify({'error': 'Mensagem muito longa (máximo 2000 caracteres).'}), 400

    if isinstance(history, str):
        import json
        try:
            history = json.loads(history)
        except json.JSONDecodeError:
            history = []

    try:
        reply = LLMService.chat(message, history, level)
        return jsonify({'reply': sanitize_llm_output(reply)})
    except Exception as e:
        return jsonify({'error': str(e)}), 500


# ─────────────────────────────────────────
# Exercise
# ─────────────────────────────────────────
@bp.route('/exercise', methods=['POST'])
@_login_required
@_llm_limits
def api_exercise():
    data = request.get_json(silent=True) or request.form
    topic = data.get('topic', '').strip()
    level = data.get('level', current_user.level)

    if not topic:
        return jsonify({'error': 'Campo obrigatório: topic.'}), 400
    if len(topic) > 200:
        return jsonify({'error': 'Tópico muito longo (máximo 200 caracteres).'}), 400

    try:
        exercise = LLMService.generate_exercise(topic, level)
        return jsonify({
            'exercise': sanitize_llm_output(exercise),
            'topic': topic,
            'level': level,
        })
    except Exception as e:
        return jsonify({'error': str(e)}), 500


# ─────────────────────────────────────────
# Correct
# ─────────────────────────────────────────
@bp.route('/correct', methods=['POST'])
@_login_required
@_llm_limits
def api_correct():
    data = request.get_json(silent=True) or request.form
    exercise = data.get('exercise', '').strip()
    answers = data.get('answers', data.get('answer', '')).strip()
    level = data.get('level', current_user.level)

    if not exercise or not answers:
        return jsonify({'error': 'Campos obrigatórios: exercise, answers.'}), 400
    if len(exercise) > 5000 or len(answers) > 5000:
        return jsonify({'error': 'Conteúdo muito longo.'}), 400

    try:
        correction = LLMService.correct_exercise(exercise, answers, level)

        history = ExerciseHistory(
            user_id=current_user.id,
            topic=data.get('topic', 'Correção rápida'),
            level=level,
            exercise_content=exercise,
            answer=answers,
            correction=correction,
        )
        db.session.add(history)
        db.session.commit()

        return jsonify({'correction': sanitize_llm_output(correction)})
    except Exception as e:
        return jsonify({'error': str(e)}), 500


# ─────────────────────────────────────────
# Translate
# ─────────────────────────────────────────
@bp.route('/translate', methods=['POST'])
@_login_required
@_llm_limits
def api_translate():
    data = request.get_json(silent=True) or request.form
    text = data.get('text', '').strip()
    direction = data.get('direction', 'pt_to_es')
    level = data.get('level', current_user.level)

    if not text:
        return jsonify({'error': 'Campo obrigatório: text.'}), 400
    if len(text) > 2000:
        return jsonify({'error': 'Texto muito longo (máximo 2000 caracteres).'}), 400
    if direction not in ('pt_to_es', 'es_to_pt'):
        return jsonify({'error': 'direction deve ser pt_to_es ou es_to_pt.'}), 400

    try:
        result = LLMService.translate(text, direction, level)
        result['translation'] = sanitize_llm_output(result.get('translation', ''))
        return jsonify(result)
    except Exception as e:
        return jsonify({'error': str(e)}), 500


# ─────────────────────────────────────────
# Dictionary
# ─────────────────────────────────────────
@bp.route('/dictionary', methods=['POST'])
@_login_required
@_llm_limits
def api_dictionary():
    data = request.get_json(silent=True) or request.form
    word = data.get('word', '').strip()
    context = data.get('context', '').strip()

    if not word:
        return jsonify({'error': 'Campo obrigatório: word.'}), 400
    if len(word) > 100:
        return jsonify({'error': 'Palavra muito longa.'}), 400
    if len(context) > 500:
        return jsonify({'error': 'Contexto muito longo.'}), 400

    try:
        result = LLMService.dictionary(word, context)
        return jsonify({
            'word': result.get('word', word),
            'entry': sanitize_llm_output(result.get('entry', '')),
        })
    except Exception as e:
        return jsonify({'error': str(e)}), 500


# ─────────────────────────────────────────
# User Level
# ─────────────────────────────────────────
@bp.route('/user/level', methods=['PUT'])
@_login_required
def api_update_level():
    data = request.get_json(silent=True) or request.form
    level = data.get('level', '').strip()

    if level not in ('iniciante', 'intermediario', 'avancado'):
        return jsonify({'error': 'Nível inválido. Use: iniciante, intermediario, avancado.'}), 400

    current_user.level = level
    db.session.commit()
    return jsonify({'message': 'Nível atualizado.', 'user': _user_to_dict(current_user)})
