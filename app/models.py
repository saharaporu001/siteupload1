from datetime import datetime
from .extensions import db

class Critique(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    title = db.Column(db.String(200), nullable=False)
    yt_url = db.Column(db.String(300), nullable=False)
    thumbnail_url = db.Column(db.String(300), nullable=True)
    summary = db.Column(db.Text, nullable=True)
    created_at = db.Column(db.DateTime, default=datetime.utcnow)

class Transfer(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    player = db.Column(db.String(120), nullable=False)
    club_from = db.Column(db.String(120), nullable=True)
    club_to = db.Column(db.String(120), nullable=True)
    image_url = db.Column(db.String(300), nullable=True)
    note = db.Column(db.Text, nullable=True)
    created_at = db.Column(db.DateTime, default=datetime.utcnow)
