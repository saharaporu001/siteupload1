from flask import Blueprint, render_template, request, current_app
from app.extensions import db
from app.models import Critique, Transfer  # Critique ve Transfer modelleri

bp_main = Blueprint("main", __name__)

# Anasayfa
@bp_main.route("/")
def index():
    # Ana sayfada son eleştiriler ve transferler
    latest_critiques = Critique.query.order_by(Critique.created_at.desc()).limit(6).all()
    latest_transfers = Transfer.query.order_by(Transfer.created_at.desc()).limit(8).all()
    return render_template("index.html", critiques=latest_critiques, transfers=latest_transfers)# Eleştiriler
@bp_main.route("/critiques")
def critiques():
    page = request.args.get('page', 1, type=int)

    # paginate için app context kullanıyoruz
    with current_app.app_context():
        pagination = Critique.query.order_by(Critique.id.desc()).paginate(page=page, per_page=10)
        critiques = pagination.items

    return render_template(
        "critiques.html",
        critiques=critiques,
        pagination=pagination
    )

# Transferler
@bp_main.route("/transfers")
def transfers_page():
    page = request.args.get('page', 1, type=int)

    # Transfer modelinde paginate
    with current_app.app_context():
        pagination = Transfer.query.order_by(Transfer.id.desc()).paginate(page=page, per_page=10)
        transfers = pagination.items

    return render_template(
        "transfers.html",
        transfers=transfers,
        pagination=pagination
    )

# İstatistikler
@bp_main.route("/stats")
def stats_page():
    return render_template("stats.html")

# Hakkımızda
@bp_main.route("/about")
def about():
    return render_template("about.html")
