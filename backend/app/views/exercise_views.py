from flask import Blueprint, render_template, request
from flask_login import login_required, current_user
from app.services.llm_service import LLMService
from app.models import ExerciseHistory
from app import db

bp = Blueprint('exercise', __name__, url_prefix='/exercise')


TOPICS = [
    "Verbos no presente (ser/estar)",
    "Vocabulário de viagem",
    "Presente do subjuntivo",
    "Expressões idiomáticas",
    "Números e datas",
    "Comida e restaurante",
    "Passado (pretérito indefinido)",
    "Corpo humano e saúde",
]


@bp.route('/', methods=['GET', 'POST'])
@login_required
def exercise():
    exercise_content = None
    correction_content = None
    topic = TOPICS[0]
    answers = ''

    if request.method == 'POST':
        topic = request.form.get('topic', '').strip() or TOPICS[0]
        action = request.form.get('action', '')

        if action == 'generate':
            level = request.form.get('level', current_user.level)
            try:
                exercise_content = LLMService.generate_exercise(topic, level)
            except Exception as e:
                return render_template('exercise/exercise.html',
                    topics=TOPICS, topic=topic, error=f'Erro ao gerar: {e}')

        elif action == 'correct':
            exercise_content = request.form.get('exercise_content', '')
            answers = request.form.get('answers', '').strip()
            level = request.form.get('level', current_user.level)

            if not answers:
                return render_template('exercise/exercise.html',
                    topics=TOPICS, topic=topic, exercise_content=exercise_content,
                    error='Digite suas respostas antes de corrigir.')

            try:
                correction_content = LLMService.correct_exercise(exercise_content, answers, level)

                history = ExerciseHistory(
                    user_id=current_user.id,
                    topic=topic,
                    level=level,
                    exercise_content=exercise_content,
                    answer=answers,
                    correction=correction_content,
                )
                db.session.add(history)
                db.session.commit()
            except Exception as e:
                return render_template('exercise/exercise.html',
                    topics=TOPICS, topic=topic, exercise_content=exercise_content,
                    error=f'Erro ao corrigir: {e}')

    return render_template('exercise/exercise.html',
        topics=TOPICS, topic=topic,
        exercise_content=exercise_content,
        correction_content=correction_content,
        answers=answers)
