from datetime import datetime
from flask_sqlalchemy import SQLAlchemy
db = SQLAlchemy()

class Generation(db.Model):
    __tablename__ = 'generations'
    id = db.Column(db.Integer, primary_key=True)
    session_id = db.Column(db.String(64), index=True, nullable=False)
    topic = db.Column(db.String(255), index=True, nullable=False)
    modality = db.Column(db.String(50), index=True, nullable=False)
    length = db.Column(db.String(50), default='Detailed')
    content = db.Column(db.Text, nullable=True)
    code_content = db.Column(db.Text, nullable=True)
    audio_script = db.Column(db.Text, nullable=True)
    image_prompts_json = db.Column(db.Text, nullable=True)
    file_path = db.Column(db.String(255), nullable=True)
    cache_hit = db.Column(db.Boolean, default=False)
    created_at = db.Column(db.DateTime, default=datetime.utcnow, index=True)
    followups = db.relationship('FollowUpMessage', backref='generation', lazy=True, cascade='all, delete-orphan')
    quizzes = db.relationship('Quiz', backref='generation', lazy=True, cascade='all, delete-orphan')

    def to_dict(self):
        return {'id': self.id, 'session_id': self.session_id, 'topic': self.topic, 'modality': self.modality, 'length': self.length, 'content': self.content, 'code_content': self.code_content, 'audio_script': self.audio_script, 'file_path': self.file_path, 'cache_hit': self.cache_hit, 'created_at': self.created_at.strftime('%Y-%m-%d %H:%M:%S')}

class FollowUpMessage(db.Model):
    __tablename__ = 'followup_messages'
    id = db.Column(db.Integer, primary_key=True)
    generation_id = db.Column(db.Integer, db.ForeignKey('generations.id'), nullable=False)
    role = db.Column(db.String(20), nullable=False)
    message = db.Column(db.Text, nullable=False)
    created_at = db.Column(db.DateTime, default=datetime.utcnow)

    def to_dict(self):
        return {'id': self.id, 'generation_id': self.generation_id, 'role': self.role, 'message': self.message, 'created_at': self.created_at.strftime('%Y-%m-%d %H:%M:%S')}

class Quiz(db.Model):
    __tablename__ = 'quizzes'
    id = db.Column(db.Integer, primary_key=True)
    generation_id = db.Column(db.Integer, db.ForeignKey('generations.id'), nullable=False)
    questions_json = db.Column(db.Text, nullable=False)
    score = db.Column(db.Integer, nullable=True)
    created_at = db.Column(db.DateTime, default=datetime.utcnow)

    def to_dict(self):
        return {'id': self.id, 'generation_id': self.generation_id, 'questions_json': self.questions_json, 'score': self.score, 'created_at': self.created_at.strftime('%Y-%m-%d %H:%M:%S')}