import os
import time
from flask import Blueprint, render_template, request, redirect, url_for, flash
from app.extensions import db
from app.models import Critique, Transfer
from werkzeug.utils import secure_filename

bp_admin = Blueprint("admin", __name__, url_prefix="/admin")

# Basit token ile yetkilendirme
ADMIN_TOKEN = "SahaRaporcusu1160"

# Upload klasörü
UPLOAD_FOLDER = "static/uploads"
ALLOWED_EXTENSIONS = {"png", "jpg", "jpeg", "gif"}
os.makedirs(UPLOAD_FOLDER, exist_ok=True)

def allowed_file(filename):
    return '.' in filename and filename.rsplit('.', 1)[1].lower() in ALLOWED_EXTENSIONS

@bp_admin.route("/", methods=["GET", "POST"])
def admin_panel():
    token = request.args.get("token")
    authorized = (token == ADMIN_TOKEN)
    if not authorized:
        return render_template("admin.html", authorized=False)

    if request.method == "POST":
        action = request.form.get("action")

        # Eleştiri ekleme
        if action == "add_critique":
            thumbnail_file = request.files.get("thumbnail_file")
            thumbnail_url = None
            if thumbnail_file and allowed_file(thumbnail_file.filename):
                filename = f"{int(time.time())}_{secure_filename(thumbnail_file.filename)}"
                filepath = os.path.join(UPLOAD_FOLDER, filename)
                os.makedirs(os.path.dirname(filepath), exist_ok=True)
                thumbnail_file.save(filepath)
                thumbnail_url = "/" + filepath.replace("\\", "/")  # Windows uyumlu
            else:
                thumbnail_url = request.form.get("thumbnail_url")

            c = Critique(
                title=request.form.get("title"),
                yt_url=request.form.get("yt_url"),
                thumbnail_url=thumbnail_url,
                summary=request.form.get("summary")
            )
            db.session.add(c)
            db.session.commit()
            flash("Eleştiri eklendi!", "success")

        # Transfer ekleme
        elif action == "add_transfer":
            image_file = request.files.get("image_file")
            image_url = None
            if image_file and allowed_file(image_file.filename):
                filename = f"{int(time.time())}_{secure_filename(image_file.filename)}"
                filepath = os.path.join(UPLOAD_FOLDER, filename)
                os.makedirs(os.path.dirname(filepath), exist_ok=True)
                image_file.save(filepath)
                image_url = "/" + filepath.replace("\\", "/")  # Windows uyumlu
            else:
                image_url = request.form.get("image_url")

            t = Transfer(
                player=request.form.get("player"),
                club_from=request.form.get("club_from"),
                club_to=request.form.get("club_to"),
                image_url=image_url,
                note=request.form.get("note")
            )
            db.session.add(t)
            db.session.commit()
            flash("Transfer eklendi!", "success")

        # Eleştiri silme
        elif action == "delete_critique":
            crit_id = request.form.get("id")
            c = Critique.query.get(crit_id)
            if c:
                db.session.delete(c)
                db.session.commit()
                flash("Eleştiri silindi!", "warning")

        # Transfer silme
        elif action == "delete_transfer":
            trans_id = request.form.get("id")
            t = Transfer.query.get(trans_id)
            if t:
                db.session.delete(t)
                db.session.commit()
                flash("Transfer silindi!", "warning")

        return redirect(url_for("admin.admin_panel", token=ADMIN_TOKEN))

    # GET: Son kayıtları çek
    latest_critiques = Critique.query.order_by(Critique.id.desc()).limit(5).all()
    latest_transfers = Transfer.query.order_by(Transfer.id.desc()).limit(5).all()

    return render_template(
        "admin.html",
        authorized=True,
        latest_critiques=latest_critiques,
        latest_transfers=latest_transfers
    )
