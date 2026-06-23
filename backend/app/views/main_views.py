from flask import Blueprint, render_template
from flask_login import login_required, current_user
from app.models import ExerciseHistory, Conversation
from app import db
from datetime import datetime, timedelta, date
import json
from collections import defaultdict

bp = Blueprint('main', __name__)

LEVEL_XP = {
    'iniciante': (0, 100),
    'intermediario': (100, 300),
    'avancado': (300, 600),
}

LEVEL_ORDER = ['iniciante', 'intermediario', 'avancado']


def _calc_xp(user_id):
    exercises = ExerciseHistory.query.filter_by(user_id=user_id).count() * 10
    corrections = ExerciseHistory.query.filter(
        ExerciseHistory.user_id == user_id,
        ExerciseHistory.correction.isnot(None),
    ).count() * 15
    conversations = Conversation.query.filter_by(user_id=user_id).count() * 5
    return exercises + corrections + conversations


def _calc_level_progress(user_id, current_level):
    xp = _calc_xp(user_id)
    min_xp, max_xp = LEVEL_XP.get(current_level, (0, 100))
    progress = min(100, int((xp - min_xp) / (max_xp - min_xp) * 100)) if max_xp > min_xp else 100
    return xp, progress


def _activity_last_days(user_id, days=7):
    today = date.today()
    start = today - timedelta(days=days - 1)
    by_day = defaultdict(int)
    dates = [(start + timedelta(days=i)) for i in range(days)]
    for d in dates:
        by_day[d.isoformat()] = 0

    for row in ExerciseHistory.query.with_entities(ExerciseHistory.created_at).filter(
        ExerciseHistory.user_id == user_id,
        ExerciseHistory.created_at >= start,
    ).all():
        k = row.created_at.date().isoformat()
        by_day[k] = by_day.get(k, 0) + 1

    for row in Conversation.query.with_entities(Conversation.created_at).filter(
        Conversation.user_id == user_id,
        Conversation.created_at >= start,
    ).all():
        k = row.created_at.date().isoformat()
        by_day[k] = by_day.get(k, 0) + 1

    max_val = max(by_day.values()) or 1
    return [{'day': d.strftime('%a'), 'date': d.isoformat(), 'count': by_day[d.isoformat()], 'pct': int(by_day[d.isoformat()] / max_val * 100)} for d in dates]


def _recent_activities(user_id, limit=5):
    exercises = ExerciseHistory.query.with_entities(
        ExerciseHistory.id,
        ExerciseHistory.topic,
        ExerciseHistory.correction,
        ExerciseHistory.created_at,
    ).filter_by(user_id=user_id).all()

    conversations = Conversation.query.with_entities(
        Conversation.id,
        Conversation.title,
        Conversation.created_at,
    ).filter_by(user_id=user_id).all()

    items = []
    for ex in exercises:
        items.append({
            'type': 'exercise',
            'id': ex.id,
            'title': ex.topic,
            'corrected': ex.correction is not None,
            'created_at': ex.created_at,
        })
    for conv in conversations:
        items.append({
            'type': 'conversation',
            'id': conv.id,
            'title': conv.title,
            'corrected': None,
            'created_at': conv.created_at,
        })

    items.sort(key=lambda x: x['created_at'], reverse=True)
    return items[:limit]


def _message_count(user_id):
    total = 0
    for row in Conversation.query.with_entities(Conversation.messages).filter_by(user_id=user_id).all():
        try:
            msgs = json.loads(row.messages) if isinstance(row.messages, str) else row.messages
            total += len(msgs)
        except (json.JSONDecodeError, TypeError):
            pass
    return total


def _streak_days(user_id):
    day = date.today()
    streak = 0
    dates_set = set()
    for row in ExerciseHistory.query.with_entities(ExerciseHistory.created_at).filter_by(user_id=user_id).all():
        dates_set.add(row.created_at.date())
    for row in Conversation.query.with_entities(Conversation.created_at).filter_by(user_id=user_id).all():
        dates_set.add(row.created_at.date())
    while day in dates_set:
        streak += 1
        day -= timedelta(days=1)
    return streak


def _top_topics(user_id, limit=5):
    rows = ExerciseHistory.query.with_entities(
        ExerciseHistory.topic,
        db.func.count(ExerciseHistory.id).label('total'),
    ).filter_by(user_id=user_id).group_by(ExerciseHistory.topic).order_by(db.desc('total')).limit(limit).all()
    return [{'topic': r.topic, 'count': r.total} for r in rows]


@bp.route('/')
@bp.route('/dashboard')
@login_required
def dashboard():
    user_id = current_user.id

    exercises = ExerciseHistory.query.filter_by(user_id=user_id).count()
    corrections = ExerciseHistory.query.filter(
        ExerciseHistory.user_id == user_id,
        ExerciseHistory.correction.isnot(None),
    ).count()
    conversations = Conversation.query.filter_by(user_id=user_id).count()
    messages = _message_count(user_id)
    xp, level_progress = _calc_level_progress(user_id, current_user.level)
    streak = _streak_days(user_id)
    activity = _activity_last_days(user_id)
    recent = _recent_activities(user_id)
    topics = _top_topics(user_id)

    stats = {
        'exercises': exercises,
        'corrections': corrections,
        'conversations': conversations,
        'messages': messages,
        'xp': xp,
        'level_progress': level_progress,
        'streak': streak,
        'activity': activity,
        'recent': recent,
        'topics': topics,
    }

    return render_template('dashboard.html', stats=stats)


@bp.app_errorhandler(404)
def not_found(e):
    return render_template('404.html'), 404
