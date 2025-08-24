from flask import Blueprint, render_template, request, redirect, url_for, flash, current_app
from .extensions import db
from .models import Critique, Transfer
from .stats import football_data_upcoming
from datetime import datetime

bp = Blueprint("main", __name__)

# ---- ANA SAYFA ----
@bp.route("/")
def index():
    critiques = Critique.query.order_by(Critique.created_at.desc()).limit(6).all()
    transfers = Transfer.query.order_by(Transfer.created_at.desc()).limit(6).all()

    # Boş thumbnail kontrolü
    for c in critiques:
        if not c.thumbnail_url:
            c.thumbnail_url = url_for('static', filename='img/default_video.png')
    for t in transfers:
        if not t.image_url:
            t.image_url = url_for('static', filename='img/default_player.png')

    matches = football_data_upcoming(
        current_app.config.get("FOOTBALL_COMPETITION_CODE"),
        current_app.config.get("FOOTBALL_API_KEY")
    )

    return render_template(
        "index.html",
        critiques=critiques,
        transfers=transfers,
        matches=matches
    )

# ---- ELEŞTİRİLER SAYFASI ----
@bp.route("/critics")
def critics():
    page = request.args.get("page", 1, type=int)
    pagination = Critique.query.order_by(Critique.created_at.desc()).paginate(page=page, per_page=9)

    # Boş thumbnail kontrolü
    for c in pagination.items:
        if not c.thumbnail_url:
            c.thumbnail_url = url_for('static', filename='img/default_video.png')

    return render_template("critiques.html", pagination=pagination, critiques=pagination.items)

# ---- TRANSFERLER SAYFASI ----
@bp.route("/transfers")
def transfers_page():
    page = request.args.get("page", 1, type=int)
    pagination = Transfer.query.order_by(Transfer.created_at.desc()).paginate(page=page, per_page=12)
    transfers = pagination.items

    # Her transfer için image_url yoksa default
    for t in transfers:
        if not t.image_url:
            t.image_url = url_for('static', filename='img/default_player.png')

    return render_template("transfers.html", pagination=pagination, transfers=transfers)

# ---- MAÇ İSTATİSTİKLERİ ----
@bp.route("/stats")
def stats_page():
    matches = football_data_upcoming(
        current_app.config.get("FOOTBALL_COMPETITION_CODE"),
        current_app.config.get("FOOTBALL_API_KEY")
    )
    return render_template("stats.html", matches=matches)

# ---- HAKKIMIZDA SAYFASI ----
@bp.route("/about")
def about():
    return render_template("about.html")

# ---- ADMIN PANEL ----
@bp.route("/admin", methods=["GET", "POST"])
def admin():
    token = request.args.get("token", "")
    if token != current_app.config.get("ADMIN_TOKEN"):
        return render_template("admin.html", authorized=False)

    if request.method == "POST":
        action = request.form.get("action")

        if action == "add_critique":
            thumbnail_url = request.form.get("thumbnail_url") or url_for('static', filename='img/default_video.png')
            c = Critique(
                title=request.form.get("title"),
                yt_url=request.form.get("yt_url"),
                thumbnail_url=thumbnail_url,
                summary=request.form.get("summary") or None
            )
            db.session.add(c)
            db.session.commit()
            flash("Eleştiri eklendi ✅")
            return redirect(url_for("main.admin", token=token))

        elif action == "add_transfer":
            image_url = request.form.get("image_url") or url_for('static', filename='img/default_player.png')
            t = Transfer(
                player=request.form.get("player"),
                club_from=request.form.get("club_from") or None,
                club_to=request.form.get("club_to") or None,
                image_url=image_url,
                note=request.form.get("note") or None
            )
            db.session.add(t)
            db.session.commit()
            flash("Transfer eklendi ✅")
            return redirect(url_for("main.admin", token=token))

    latest_critiques = Critique.query.order_by(Critique.created_at.desc()).limit(5).all()
    latest_transfers = Transfer.query.order_by(Transfer.created_at.desc()).limit(5).all()

    # Admin paneli default resim kontrolü
    for c in latest_critiques:
        if not c.thumbnail_url:
            c.thumbnail_url = url_for('static', filename='img/default_video.png')
    for t in latest_transfers:
        if not t.image_url:
            t.image_url = url_for('static', filename='img/default_player.png')

    return render_template(
        "admin.html",
        authorized=True,
        latest_critiques=latest_critiques,
        latest_transfers=latest_transfers,
        token=token
    )
