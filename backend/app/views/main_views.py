from flask import Blueprint, render_template
from flask_login import login_required, current_user
from app.models import ExerciseHistory

bp = Blueprint('main', __name__)


@bp.route('/')
@bp.route('/dashboard')
@login_required
def dashboard():
    exercises = ExerciseHistory.query.filter_by(user_id=current_user.id).count()
    corrections = ExerciseHistory.query.filter(
        ExerciseHistory.user_id == current_user.id,
        ExerciseHistory.correction.isnot(None),
    ).count()

    stats = {
        'exercises': exercises,
        'corrections': corrections,
    }

    return render_template('dashboard.html', stats=stats)


@bp.app_errorhandler(404)
def not_found(e):
    return render_template('404.html'), 404
