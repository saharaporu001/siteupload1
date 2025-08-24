from app import create_app, db
from flask_migrate import upgrade as alembic_upgrade  # Not used but kept for structure

app = create_app()

if __name__ == "__main__":
    # Ensure DB tables exist on local run
    with app.app_context():
        db.create_all()
    app.run(host="0.0.0.0", port=5000, debug=True)
