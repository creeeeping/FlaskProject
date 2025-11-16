import os
from flask import Flask
from flask_sqlalchemy import SQLAlchemy
from .config import Config

db = SQLAlchemy()


def create_app():
    app = Flask(__name__, instance_relative_config=True)
    app.config.from_object(Config)

    # instance 폴더 생성 (SQLite 파일 저장 경로)
    try:
        os.makedirs(app.instance_path, exist_ok=True)
    except OSError:
        pass

    db.init_app(app)

    # 모델 import 후 DB 생성
    from .models import Review  # noqa

    with app.app_context():
        db.create_all()

    # 블루프린트 등록
    from .routes.review_routes import review_bp
    app.register_blueprint(review_bp)

    return app
