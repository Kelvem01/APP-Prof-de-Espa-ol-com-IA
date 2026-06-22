from flask import Blueprint, render_template, request, jsonify
from flask_login import login_required, current_user
from app.services.llm_service import LLMService
from app.models import Conversation
from app import db
import json

bp = Blueprint('chat', __name__, url_prefix='/chat')


@bp.route('/', methods=['GET', 'POST'])
@login_required
def chat():
    if request.method == 'POST':
        message = request.form.get('message', '').strip()
        if not message:
            return render_template('chat/chat.html', error='Digite uma mensagem.')

        history_json = request.form.get('history', '[]')
        try:
            history = json.loads(history_json)
        except json.JSONDecodeError:
            history = []

        level = request.form.get('level', current_user.level)

        try:
            reply = LLMService.chat(message, history, level)
            history.append({"role": "user", "content": message})
            history.append({"role": "assistant", "content": reply})
            return render_template('chat/chat.html', history=history, reply=reply, level=level)
        except Exception as e:
            return render_template('chat/chat.html', history=history, error=f'Erro: {e}', level=level)

    return render_template('chat/chat.html', level=current_user.level)
