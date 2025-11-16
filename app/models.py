from datetime import datetime
from . import db


class Review(db.Model):
    __tablename__ = "reviews"

    id = db.Column(db.Integer, primary_key=True)
    title = db.Column(db.String(200), nullable=False)           # 책/영화 이름
    content = db.Column(db.Text, nullable=False)                # 리뷰 내용
    rating = db.Column(db.Integer, nullable=False)              # 1~5
    category = db.Column(db.String(20), nullable=False)         # "book" or "movie"
    created_at = db.Column(db.DateTime, default=datetime.utcnow)
    updated_at = db.Column(
        db.DateTime, default=datetime.utcnow, onupdate=datetime.utcnow
    )

    def __repr__(self):
        return f"<Review {self.id} - {self.title}>"

