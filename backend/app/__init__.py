from flask import Flask
from flask_sqlalchemy import SQLAlchemy
from flask_migrate import Migrate
from flask_login import LoginManager
from flask_bcrypt import Bcrypt
from flask_wtf.csrf import CSRFProtect
from flask_limiter import Limiter
from flask_limiter.util import get_remote_address
from flask_cors import CORS

db = SQLAlchemy()
migrate = Migrate()
login_manager = LoginManager()
bcrypt = Bcrypt()
csrf = CSRFProtect()
limiter = Limiter(key_func=get_remote_address, default_limits=None)


def create_app(config_class=None):
    app = Flask(__name__)

    if config_class is None:
        from app.config import Config
        config_class = Config

    app.config.from_object(config_class)

    db.init_app(app)
    migrate.init_app(app, db)
    login_manager.init_app(app)
    bcrypt.init_app(app)
    csrf.init_app(app)

    limiter.init_app(app)
    CORS(app, origins=app.config.get('CORS_ORIGINS', ['*']),
         supports_credentials=True)

    from app.middleware import SecurityHeadersMiddleware
    SecurityHeadersMiddleware(app)

    login_manager.login_view = 'auth.login'
    login_manager.login_message_category = 'info'

    @login_manager.unauthorized_handler
    def unauthorized():
        from flask import request, jsonify, redirect, url_for
        if request.path.startswith('/api/') or request.is_json:
            return jsonify({'error': 'Autenticação necessária.'}), 401
        return redirect(url_for('auth.login'))

    from app.models.user import User

    @login_manager.user_loader
    def load_user(user_id):
        return User.query.get(int(user_id))

    from app.utils.sanitize import sanitize_llm_output

    @app.template_filter('sanitize')
    def jinja_sanitize(text):
        return sanitize_llm_output(text)

    from app.views import api_views, auth_views, chat_views, exercise_views, translate_views, dictionary_views, main_views, profile_views

    app.register_blueprint(api_views.bp)
    app.register_blueprint(auth_views.bp)
    app.register_blueprint(chat_views.bp)
    app.register_blueprint(exercise_views.bp)
    app.register_blueprint(translate_views.bp)
    app.register_blueprint(dictionary_views.bp)
    app.register_blueprint(main_views.bp)
    app.register_blueprint(profile_views.bp)

    @app.route('/health')
    def health():
        return {'status': 'ok', 'model': 'llama-3.3-70b-versatile'}

    return app
