import os


class Config:
    SECRET_KEY = os.environ.get("SECRET_KEY") or "dev-secret-key"  # 플래시 메시지 등에 필요
    SQLALCHEMY_DATABASE_URI = (
        os.environ.get("DATABASE_URL")
        or "sqlite:///" + os.path.join(os.path.dirname(__file__), "..", "instance", "reviews.db")
    )
    SQLALCHEMY_TRACK_MODIFICATIONS = False

