from flask import Blueprint, render_template, request
from flask_login import login_required, current_user
from app.services.llm_service import LLMService

bp = Blueprint('translate', __name__, url_prefix='/translate')


@bp.route('/', methods=['GET', 'POST'])
@login_required
def translate():
    result = None
    text = ''
    direction = 'pt_to_es'

    if request.method == 'POST':
        text = request.form.get('text', '').strip()
        direction = request.form.get('direction', 'pt_to_es')
        level = request.form.get('level', current_user.level)

        if not text:
            return render_template('translate/translate.html',
                error='Digite um texto para traduzir.', direction=direction)

        try:
            result = LLMService.translate(text, direction, level)
        except Exception as e:
            return render_template('translate/translate.html',
                text=text, direction=direction, error=f'Erro: {e}')

    return render_template('translate/translate.html',
        text=text, direction=direction, result=result)
