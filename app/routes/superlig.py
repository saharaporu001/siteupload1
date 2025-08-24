from flask import Blueprint, render_template, jsonify, request
from app.services.superlig_scraper import get_superlig_matches

bp_superlig = Blueprint("superlig", __name__)

@bp_superlig.route("/superlig")
def superlig_page():
    matches = get_superlig_matches(force=request.args.get("force") == "1")
    return render_template("stats.html", matches=matches)

@bp_superlig.route("/superlig.json")
def superlig_json():
    matches = get_superlig_matches(force=request.args.get("force") == "1")
    return jsonify(matches)
