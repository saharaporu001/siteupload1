import os
from dotenv import load_dotenv

# load .env if present
load_dotenv()

class Config:
    SECRET_KEY = os.getenv("FLASK_SECRET_KEY", "dev-secret")
    SQLALCHEMY_DATABASE_URI = os.getenv("DATABASE_URL", "sqlite:///saharaporcusu.db")
    SQLALCHEMY_TRACK_MODIFICATIONS = False
    ADMIN_TOKEN = os.getenv("SahaRaporcusu1160", "changeme")
    FOOTBALL_API_KEY = os.getenv("FOOTBALL_API_KEY")
    FOOTBALL_API_PROVIDER = os.getenv("FOOTBALL_API_PROVIDER", "none")
    FOOTBALL_COMPETITION_CODE = os.getenv("FOOTBALL_COMPETITION_CODE", "PL")
