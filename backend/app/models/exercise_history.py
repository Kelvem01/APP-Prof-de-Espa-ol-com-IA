from app import db


class ExerciseHistory(db.Model):
    __tablename__ = 'exercise_history'

    id = db.Column(db.Integer, primary_key=True)
    user_id = db.Column(db.Integer, db.ForeignKey('users.id'), nullable=False)
    topic = db.Column(db.String(200), nullable=False)
    level = db.Column(db.String(20), nullable=False)
    exercise_content = db.Column(db.Text, nullable=False)
    answer = db.Column(db.Text, nullable=True)
    correction = db.Column(db.Text, nullable=True)
    created_at = db.Column(db.DateTime, server_default=db.func.now())

    def __repr__(self):
        return f'<ExerciseHistory {self.topic} - User {self.user_id}>'
