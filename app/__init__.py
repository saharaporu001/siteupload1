# app/__init__.py
import os
from flask import Flask
from dotenv import load_dotenv
from .extensions import db

# .env dosyasını yükle
load_dotenv()

def create_app():
    app = Flask(__name__, instance_relative_config=True)

    # --- Config ---
    app.config.setdefault(
        "SQLALCHEMY_DATABASE_URI",
        "sqlite:///" + app.instance_path + "/app.db"
    )
    app.config.setdefault("SQLALCHEMY_TRACK_MODIFICATIONS", False)
    
    # --- SECRET_KEY ---
    # .env dosyasından al, yoksa dev için default kullan
    app.config["SECRET_KEY"] = os.getenv("FLASK_SECRET_KEY", "saharaporcusu_1160"
    
    )

    # --- Admin blueprint ---
    from app.routes.admin import bp_admin
    app.register_blueprint(bp_admin)

    # --- DB init ---
    db.init_app(app)

    # --- Diğer blueprint kayıtları ---
    from app.routes.superlig import bp_superlig
    app.register_blueprint(bp_superlig)

    from app.routes.main import bp_main
    app.register_blueprint(bp_main)

    return app
