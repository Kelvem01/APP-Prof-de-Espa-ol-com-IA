from flask import Blueprint, render_template, request
from flask_login import login_required, current_user
from app.services.llm_service import LLMService

bp = Blueprint('dictionary', __name__, url_prefix='/dictionary')


@bp.route('/', methods=['GET', 'POST'])
@login_required
def dictionary():
    result = None
    word = ''
    context = ''

    if request.method == 'POST':
        word = request.form.get('word', '').strip()
        context = request.form.get('context', '').strip()

        if not word:
            return render_template('dictionary/dictionary.html',
                error='Digite uma palavra para buscar.')

        try:
            result = LLMService.dictionary(word, context)
        except Exception as e:
            return render_template('dictionary/dictionary.html',
                word=word, context=context, error=f'Erro: {e}')

    return render_template('dictionary/dictionary.html',
        word=word, context=context, result=result)
